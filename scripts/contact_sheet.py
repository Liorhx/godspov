#!/usr/bin/env python3
"""A labelled contact sheet of a video: one frame every N seconds with its time stamp.

usage: python contact_sheet.py VIDEO [--every 2.0] [--cols 6] [--cell 216] [--out sheet.jpg] [--ffmpeg ffmpeg]

Use it for the muted read and the eye check in render-and-qa.md (empty frames, missing layers, text cut by the
edge, faces under the app UI). For a vertical video each cell keeps the 9:16 ratio. Needs ffmpeg and Pillow.
Large videos give long sheets: raise --every or split with --start/--end (seconds).
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("video")
    ap.add_argument("--every", type=float, default=2.0)
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--cell", type=int, default=216, help="cell width in px; height follows 9:16")
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=0.0, help="0 = to the end")
    ap.add_argument("--out", default="sheet.jpg")
    ap.add_argument("--ffmpeg", default="ffmpeg")
    a = ap.parse_args()
    h = int(a.cell * 16 / 9)
    with tempfile.TemporaryDirectory() as td:
        cmd = [a.ffmpeg, "-v", "error", "-ss", str(a.start), "-i", a.video]
        if a.end:
            cmd += ["-t", str(a.end - a.start)]
        cmd += ["-vf", f"fps=1/{a.every},scale={a.cell}:{h}", str(Path(td) / "f_%04d.jpg")]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"ffmpeg failed: {r.stderr.strip()[-300:]}")
        files = sorted(Path(td).glob("f_*.jpg"))
        if not files:
            sys.exit("no frames extracted")
        rows = (len(files) + a.cols - 1) // a.cols
        pad = 6
        sheet = Image.new("RGB", (a.cols * (a.cell + pad) + pad, rows * (h + pad) + pad), "white")
        d = ImageDraw.Draw(sheet)
        for i, f in enumerate(files):
            x, y = pad + (i % a.cols) * (a.cell + pad), pad + (i // a.cols) * (h + pad)
            sheet.paste(Image.open(f), (x, y))
            t = a.start + i * a.every
            d.rectangle([x, y, x + 46, y + 14], fill="black")
            d.text((x + 3, y + 1), f"{t:5.1f}s", fill="white")
        sheet.save(a.out, quality=88)
        print(f"wrote {a.out}: {len(files)} frames, {a.cols}x{rows}")


if __name__ == "__main__":
    main()
