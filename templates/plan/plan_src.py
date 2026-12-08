"""Plan source for a vertical Gods POV Short: shots, camera zoom, poses, chip and cards anchored to WORDS of the
voice-over, never to seconds. Re-run after every voice change; the times move with the words.

    python plan/plan_src.py vo/timings.json [src/plan.gen.ts]

timings.json: {"turns": [{"turn": 1, "speaker": "boy", "words": [{"w": "Hello", "t": 0.12, "end": 0.48}, ...]}, ...]}
`speaker` is the character id whose mouth moves ("narrator" or missing = nobody's mouth moves).
FIRST edit CHIP, LOGO and SHOTS below: every `at` must be a word of YOUR voice-over, as (turn, "word", occurrence);
the first shot always starts at 0. It writes src/plan.gen.ts (imported by the composition) and PLAN.md next to it,
and prints the stats to compare with references/editing-and-pacing.md.

Shot fields: id, at, kind ("char" | "card" | "cutout"), bg (file stem in public/bg), cast [(who, pose, x, scale)],
zoom (from, to, focus_x, focus_y) as scale factors and 0-1 focus, transition ("cut" | "flash" | "dark"), note.
A card is locked (zoom from == to). `x` is the figure's centre as a fraction of the frame width, `scale` its size
relative to the frame width (about 1.0 for a waist-up close-up).
"""
import json
import re
import sys
from pathlib import Path

FPS = 30
LEAD = 0.0  # seconds a shot starts before its anchor word (0 = on the word's onset; try 0.1-0.2 for a pose a hair early)

CHIP = {"text": "Vrat ka Sach", "emoji": "yum", "t0": 0.0, "t1": 4.5}  # emoji = file stem in public/emoji, or ""
LOGO = False  # the corner logo bug (seen in 1 of 4 sampled Shorts; confirm with the user)

# SAMPLE shots for the sample timings. Replace with your story.
SHOTS = [
    dict(id="S01", at=None, kind="char", bg="food-court", cast=[("boy", "palm-open", 0.5, 1.0)],
         zoom=(1.00, 1.07, 0.5, 0.40), transition="cut", note="the everyman asks, chip on screen"),
    dict(id="S02", at=(2, "Mushkil?", 1), kind="char", bg="food-court", cast=[("krishna", "lounge", 0.5, 1.0)],
         zoom=(1.06, 1.00, 0.5, 0.40), transition="cut", note="Krishna's dry reframe"),
    dict(id="S03", at=(2, "poora", 1), kind="card", bg="card-vrat-logic", cast=[],
         zoom=(1.00, 1.00, 0.5, 0.5), transition="cut", note="the visual joke (a locked card)"),
    dict(id="S04", at=(3, "Bhakti", 1), kind="char", bg="kailash-day", cast=[("krishna", "arms-crossed", 0.5, 1.0)],
         zoom=(1.00, 1.08, 0.5, 0.38), transition="flash", note="the lesson, slow push on the face"),
]

LIMITS = dict(length=(58.0, 62.0), min_story_shot=1.2, longest=10.0, mean=(2.6, 4.2), shots=(15, 21))


def norm(w):
    """lowercase, keep letters, digits, ' and -"""
    return re.sub(r"[^a-z0-9'-]", "", w.lower())


def load(p):
    words, speakers = [], {}
    for tr in json.loads(Path(p).read_text(encoding="utf8"))["turns"]:
        speakers[int(tr["turn"])] = tr.get("speaker") or "narrator"
        for w in tr["words"]:
            words.append({"turn": int(tr["turn"]), "w": w["w"], "t": float(w["t"]), "end": float(w["end"])})
    if not words:
        raise SystemExit(f"no words in {p}")
    return words, speakers


def find(words, turn, word, nth=1):
    k = 0
    for w in words:
        if w["turn"] == turn and norm(w["w"]) == norm(word):
            k += 1
            if k == nth:
                return w
    turns = sorted({w["turn"] for w in words})
    raise SystemExit(f"anchor not found: turn {turn} word {word!r} #{nth} (turns in this file: {turns}); "
                     "edit SHOTS to words of your voice-over")


def build(words):
    total = round(words[-1]["end"] + 0.6, 3)  # the picture ends about 0.6 s after the last word
    starts = []
    for i, s in enumerate(SHOTS):
        t0 = 0.0 if i == 0 else max(0.0, find(words, *s["at"])["t"] - LEAD)
        starts.append(round(t0, 3))
    for a, b in zip(starts, starts[1:]):
        if b <= a:
            raise SystemExit("shots must be in time order: check the `at` anchors")
    shots = []
    for s, t0, t1 in zip(SHOTS, starts, starts[1:] + [total]):
        z = s["zoom"]
        shots.append({"id": s["id"], "t": t0, "end": round(t1, 3), "kind": s["kind"], "bg": s["bg"],
                      "cast": [{"who": w, "pose": p, "x": x, "scale": sc} for (w, p, x, sc) in s["cast"]],
                      "zoom": {"from": z[0], "to": z[1], "fx": z[2], "fy": z[3]},
                      "transition": s.get("transition", "cut"), "note": s.get("note", "")})
    return shots, total


def stats(shots, total):
    lens = [s["end"] - s["t"] for s in shots]
    story = [l for l in lens if l >= 0.5]
    push = sum(1 for s in shots if s["zoom"]["to"] > s["zoom"]["from"])
    pull = sum(1 for s in shots if s["zoom"]["to"] < s["zoom"]["from"])
    locked = len(shots) - push - pull
    rows = [f"length {total:.1f} s, {len(shots)} shots ({len(shots) / total * 60:.1f}/min), mean {sum(story) / len(story):.2f} s, "
            f"longest {max(lens):.1f} s, push {push} / pull {pull} / locked {locked}, "
            f"cards {sum(s['kind'] == 'card' for s in shots)}, cutouts {sum(s['kind'] == 'cutout' for s in shots)}, "
            f"flashes {sum(s['transition'] == 'flash' for s in shots)}"]
    lo, hi = LIMITS["length"]
    if not lo <= total <= hi:
        rows.append(f"WARN length {total:.1f} s outside {lo}-{hi} s (expected for the sample file)")
    for s, l in zip(shots, lens):
        if s["kind"] != "card" and l < LIMITS["min_story_shot"]:
            rows.append(f"WARN {s['id']} is only {l:.2f} s (story shots >= {LIMITS['min_story_shot']} s)")
        if l > LIMITS["longest"]:
            rows.append(f"WARN {s['id']} holds {l:.1f} s (longest hold in the study: about 10 s)")
        if s["kind"] == "card" and s["zoom"]["from"] != s["zoom"]["to"]:
            rows.append(f"WARN {s['id']} is a card but zooms: cards are locked")
    if not (LIMITS["shots"][0] <= len(shots) <= LIMITS["shots"][1]):
        rows.append(f"WARN {len(shots)} shots outside {LIMITS['shots'][0]}-{LIMITS['shots'][1]} (expected for the sample file)")
    if CHIP["t1"] > 6.5 or CHIP["t1"] < 2.5:
        rows.append("WARN title chip should stay 3-6 s")
    return rows


def main(p, out):
    out = Path(out)
    if not out.parent.is_dir():
        raise SystemExit(f"{out.parent} does not exist: run this from the project folder or pass the output path")
    words, speakers = load(p)
    shots, total = build(words)
    rows = stats(shots, total)
    print("\n".join(rows))
    w = [[x["w"], round(x["t"], 3), round(x["end"], 3), x["turn"]] for x in words]
    out.write_text(
        "// generated by plan/plan_src.py; do not edit\n"
        'import type { Shot, Word } from "./gp/types";\n'
        f"export const FPS = {FPS};\nexport const DURATION = {round(total * FPS)};\n"
        f"export const SHOTS: Shot[] = {json.dumps(shots, indent=1)};\n"
        "/** [text, onset s, end s, turn] */\n"
        f"export const WORDS: Word[] = {json.dumps(w)};\n"
        f"export const TURN_SPEAKER: Record<number, string> = {json.dumps(speakers)};\n"
        f"export const CHIP = {json.dumps(CHIP)};\n"
        f"export const LOGO = {json.dumps(LOGO)};\n", encoding="utf8")
    md = ["# PLAN", "", "```", *rows, "```", "", "| id | t | end | kind | bg | cast | zoom | transition | note |", "|---|---|---|---|---|---|---|---|---|"]
    for s in shots:
        z = s["zoom"]
        md.append(f"| {s['id']} | {s['t']:.2f} | {s['end']:.2f} | {s['kind']} | {s['bg']} | "
                  f"{', '.join(c['who'] + ':' + c['pose'] for c in s['cast'])} | {z['from']:.2f}->{z['to']:.2f} | {s['transition']} | {s['note']} |")
    plan_md = out.parent.parent / "PLAN.md" if out.parent.name == "src" else out.with_suffix(".md")
    plan_md.write_text("\n".join(md) + "\n", encoding="utf8")
    print("wrote", out, "and", plan_md)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "vo/timings.json", sys.argv[2] if len(sys.argv) > 2 else "src/plan.gen.ts")
