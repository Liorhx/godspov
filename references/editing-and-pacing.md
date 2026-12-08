# Editing and pacing (measured on four Shorts)

## Targets
| Metric | Target | Measured range |
|---|---|---|
| Length | 58-61 s | 58.4-61.5 s |
| Picture changes | 17-21 (15-20 story shots + 1-2 flashes) | 17-21 |
| Mean story-shot length (flashes under 0.5 s left out) | 2.9-3.9 s | 2.9-3.9 s; median 2.8-3.6 s |
| Shortest story shot | >= 1.2 s | transition flashes are 0.2-0.4 s only |
| Longest hold | 5-8 s, once or twice | 5-10 s |
| Hard cuts (ffmpeg scene > 0.3) | 9-16 | 9-16 |
| Zoom | about 2 %/s median, about 2:1 push:pull, 0-14% locked | 1.8-2.2 %/s, 64-69% push |
| Beats/min (3D analyzer) | 17-26 | 17.5-25.7 |
| Still / fast | 50-75% / 10-16% | 51-73% / 11-16% |
| Mean L* (lit scenes) | 49-56 | 49-56 (one dark Short 33) |
Run `scripts/analyze_shorts.py` on the render and on the plan.

## Shape of a 60 s Short (inferred from the picture; confirm with the voice)
| Time | Content |
|---|---|
| 0-5 s | Title chip in frame 1. The everyman (or the situation) fills the frame. First line states the problem. |
| 3-6 s | Krishna's first shot, relaxed, with his first dry line. Backdrop changes to his place or stays. |
| 6-25 s | Shot-reverse-shot: boy (reaction, objection) and Krishna (explanation), 1.5-3.5 s each. One cutout or card here or just after. |
| 25-45 s | Authority beat: a guest (Shiva, Shani) or a painterly cutout, and the principle in one or two sentences. |
| 45-58 s | Krishna closes: the longest, calmest holds. A slow push on his face for the last line. |
| last 0.5-0.7 s | Silence, the last pose held, no new text. |

## Shot grammar
- **Dialogue**: alternate speakers; the listener's reaction shot can be 0.8-1.5 s, but never shorter than 1.2 s if it
  carries a line of text or a word the audience must read.
- **Same speaker, new pose** is a soft change inside the same backdrop; use it every 1.5-3 s in a long speech so the
  picture keeps changing without a new place.
- **New place** only at a story turn; a backdrop returns later in the Short (reuse them).
- **Card or cutout** replaces a character shot for 2-6 s while the voice describes it. Pull a card in on the word
  that names it; cut back on the next sentence.
- **Sentence starts land on a cut or a pose change** (about 2/3 of them); do not cut mid-word.
- **Ending**: the last shot is Krishna (or the boy's tearful smile) held 2.5-4 s with the voice finishing early in it.

## Planning rules
- Anchor every shot to a word of the voice-over: `(turn, word, occurrence)`. Never type a time.
- Print the plan stats each run: shot count, mean and longest shot, push:pull, locked shots, zoom per shot, cards,
  cutouts, title chip time, total length. Compare with the table.
- Plan about 10% more soft changes (new poses) than the target; cuts that do not read in a muted look (see QA)
  are the first to drop.
- Do not copy the 3D skill's rule of a camera move every ~0.9 s. Here the motion is the continuous slow zoom plus a
  new picture every ~3 s.
