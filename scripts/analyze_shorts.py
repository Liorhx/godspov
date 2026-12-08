#!/usr/bin/env python3
"""Pacing, camera, light and loudness metrics of a 2D cutout Short, checked against the Gods POV targets.

usage: python analyze_shorts.py VIDEO [--audio] [--no-zoom] [--json out.json] [--ffmpeg ffmpeg] [--fps 30]

What it measures (the same definitions the targets in the skill were measured with):
- SHOTS: frames are decoded at 135x240 gray; a picture change is a mean absolute luma jump above 12 between
  consecutive frames; changes closer than 8 frames are merged. Shots shorter than 0.5 s are counted as transition
  flashes, not story shots.
- HARD CUTS: ffmpeg scene score > 0.3 (the same as select='gt(scene,0.3)').
- ZOOM: for each shot of at least 1.5 s, an ECC affine fit between the shot's 8th frame and its 8th frame from the
  end; push-in percent = (scale - 1) * 100 (a synthetic 8% push-in is recovered as +8). Needs OpenCV (optional;
  skipped with a note when missing or with --no-zoom).
- LIGHT: CIE L* of every pixel (sRGB, D65), averaged per frame and over the video.
- STILL / FAST / BEATS: the 3D skill's change10 metric, printed only so the two skills can be compared.
- AUDIO (--audio): ffmpeg ebur128 integrated loudness, loudness range and true peak, and the number of silences
  of 0.4 s or more at -40 dB.
Needs numpy and ffmpeg. Exit code 0 always; read the WARN lines.
"""
import argparse
import json
import re
import subprocess

import numpy as np

CUT_JUMP, MERGE, FLASH_S, CUT_T = 12.0, 8, 0.5, 0.3
TARGETS = {
    "duration_s": (58.0, 62.0),
    "shots_story": (14, 21),
    "mean_shot_s": (2.6, 4.2),
    "hard_cuts": (8, 17),
    "median_zoom_pct_per_s": (1.2, 2.6),
    "push_share": (0.5, 0.85),
    "mean_L": (46.0, 58.0),
    "lufs": (-14.5, -13.5),
    "true_peak_dbtp": (-99.0, -1.0),
}


def decode(path, ff, w, h, pix):
    raw = subprocess.run([ff, "-v", "error", "-i", path, "-vf", f"scale={w}:{h}", "-pix_fmt", pix, "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    ch = 1 if pix == "gray" else 3
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, ch) if ch == 3 else np.frombuffer(raw, np.uint8).reshape(-1, h, w)


def scene_scores(path, ff, n):
    err = subprocess.run([ff, "-hide_banner", "-i", path, "-vf", "select='gte(scene,0)',metadata=print", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    sc = [float(m) for m in re.findall(r"lavfi[.]scene_score=([0-9.]+)", err)]
    out = np.zeros(n)
    out[: min(n, len(sc))] = sc[:n]
    return out


def lstar(rgb):
    c = rgb.astype(np.float32) / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    y = lin @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    f = np.where(y > 216 / 24389, np.cbrt(y), (24389 / 27 * y + 16) / 116)
    return 116 * f - 16


def shot_starts(gray):
    g = gray.astype(np.float32)
    d = np.abs(g[1:] - g[:-1]).mean((1, 2))
    starts = [0]
    for k in np.where(d > CUT_JUMP)[0]:
        if k + 1 - starts[-1] >= MERGE:
            starts.append(int(k + 1))
    return starts


def zoom_per_shot(path, ff, starts, n, fps):
    try:
        import cv2
    except ImportError:
        return None
    g = decode(path, ff, 180, 320, "gray").astype(np.float32)[:, ::2, ::2]
    bounds = starts + [n]
    out = []
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5)
    for a, b in zip(bounds[:-1], bounds[1:]):
        if b - a < int(1.5 * fps):
            continue
        f0, f1 = g[a + 8], g[b - 8]
        w = np.eye(2, 3, dtype=np.float32)
        try:
            cc, w = cv2.findTransformECC(f0, f1, w, cv2.MOTION_AFFINE, crit, None, 5)
        except cv2.error:
            continue
        if cc < 0.8:
            continue
        s = float(np.sqrt(abs(np.linalg.det(w[:, :2]))))
        secs = (b - 8 - (a + 8)) / fps
        out.append({"start_s": round(a / fps, 2), "secs": round(secs, 2), "push_pct": round((s - 1) * 100, 2),
                    "pct_per_s": round((s - 1) * 100 / secs, 2)})
    return out


def audio_stats(path, ff):
    err = subprocess.run([ff, "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    tail = err[err.rfind("Summary:"):] if "Summary:" in err else err
    num = lambda pat: (float(m.group(1)) if (m := re.search(pat, tail)) else None)
    sil = subprocess.run([ff, "-hide_banner", "-nostats", "-i", path, "-af", "silencedetect=n=-40dB:d=0.4", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return {"lufs": num(r"I:\s+(-?[0-9.]+) LUFS"), "lra": num(r"LRA:\s+([0-9.]+) LU"),
            "true_peak_dbtp": num(r"Peak:\s+(-?[0-9.]+) dBFS"), "silences_0_4s": sil.count("silence_start")}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("video")
    ap.add_argument("--audio", action="store_true", help="also measure loudness and silences")
    ap.add_argument("--no-zoom", action="store_true")
    ap.add_argument("--ffmpeg", default="ffmpeg")
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--json")
    a = ap.parse_args()
    gray = decode(a.video, a.ffmpeg, 135, 240, "gray")
    n = len(gray)
    dur = n / a.fps
    starts = shot_starts(gray)
    bounds = starts + [n]
    lens = np.diff(bounds) / a.fps
    story = [l for l in lens if l >= FLASH_S]
    sc = scene_scores(a.video, a.ffmpeg, n)
    cuts = [i for i in range(1, n) if sc[i] > CUT_T]
    rgb = decode(a.video, a.ffmpeg, 90, 160, "rgb24")
    L = np.array([lstar(f).mean() for f in rgb])
    g = gray.astype(np.float32)
    d10 = np.zeros(n)
    d10[10:] = np.abs(g[10:] - g[:-10]).mean((1, 2))
    ds = np.convolve(d10, np.ones(5) / 5, "same")
    m = {"duration_s": round(dur, 2), "frames": n, "shots_total": len(lens), "flashes": int((lens < FLASH_S).sum()),
         "shots_story": len(story), "mean_shot_s": round(float(np.mean(story)), 2), "median_shot_s": round(float(np.median(story)), 2),
         "longest_shot_s": round(float(lens.max()), 2), "shot_starts_s": [round(s / a.fps, 2) for s in starts],
         "hard_cuts": len(cuts), "mean_L": round(float(L.mean()), 1), "L_p5": round(float(np.percentile(L, 5)), 1),
         "L_p95": round(float(np.percentile(L, 95)), 1),
         "frac_still_3d_metric": round(float((ds[10:] < 8).mean()), 3), "frac_fast_3d_metric": round(float((ds[10:] > 35).mean()), 3)}
    if not a.no_zoom:
        z = zoom_per_shot(a.video, a.ffmpeg, starts, n, a.fps)
        if z is None:
            print("note: OpenCV not installed, zoom skipped (pip install opencv-python-headless)")
        elif z:
            rates = np.array([r["pct_per_s"] for r in z])
            m["zoom_shots"] = z
            m["median_zoom_pct_per_s"] = round(float(np.median(np.abs(rates))), 2)
            m["push_share"] = round(float((rates > 0).mean()), 2)
            m["locked_share"] = round(float((np.abs(rates) < 0.15).mean()), 2)
    if a.audio:
        m.update(audio_stats(a.video, a.ffmpeg))
    for k, (lo, hi) in TARGETS.items():
        if k in m and m[k] is not None and not lo <= m[k] <= hi:
            m.setdefault("warnings", []).append(f"WARN {k} = {m[k]} outside {lo}..{hi}")
    show = {k: v for k, v in m.items() if k not in ("shot_starts_s", "zoom_shots")}
    print(json.dumps(show, indent=1))
    print("shot starts (s):", " ".join(str(s) for s in m["shot_starts_s"]))
    for w in m.get("warnings", []):
        print(w)
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(m, fh, indent=1)


if __name__ == "__main__":
    main()
