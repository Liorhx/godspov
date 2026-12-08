# Render and QA

## Render recipe (Remotion 4, 2D: no WebGL needed)
- Composition `Short`, 1080x1920, 30 fps, duration from `plan.gen.ts` (`DURATION` frames).
- Still check first: `npx remotion still src/index.ts DemoShort out/demo.jpg --scale=0.5`.
- Render: `npx remotion render src/index.ts Short out/short-silent.mp4 --codec=h264 --crf=16 --concurrency=4`
  (raise concurrency until the machine is busy but not swapping; 2D renders are light). Use `--image-format=png` if the
  outline shows jpeg ringing.
- One bundle per project; clean up old bundles you created (they copy `public/`).
- Mux and master in ffmpeg (the mastered audio from audio-and-voice.md):
  `ffmpeg -i out/short-silent.mp4 -i audio/master.wav -c:v copy -c:a aac -b:a 192k -shortest out/short.mp4`
- Published Shorts run about 1.9-2.0 Mbps; render richer (crf 16) and let the platform re-encode.

## Determinism
Every frame is a pure function of the frame number: seeded blinks, hashed mouth shapes, closed-form zoom. No
`Math.random`, `Date`, `performance.now`, no state kept between frames. If two renders of the same frame differ,
look here first.

## QA on every render
1. `python scripts/analyze_shorts.py out/short.mp4 --audio`: compare with editing-and-pacing.md (picture changes 17-21, mean
   story shot 2.9-3.9 s, zoom about 2 %/s, L* 49-56 for lit scenes, loudness -14 LUFS, true peak <= -1 dBTP).
2. `python scripts/contact_sheet.py out/short.mp4 --every 2`: eye-check for empty frames, a missing layer, a
   mouth stuck open, text cut by the edge, a face under the UI zone.
3. `python scripts/flicker.py out/short.mp4`: one-frame spikes (a missing image for a frame). Trace any that are not
   a planned flash.
4. **Muted read** of the contact sheet: does the title chip + faces + the card tell the story without sound?
5. **Safe areas**: nothing important in the top 12%, bottom 20%, right 14%.
6. **Audio**: loudness, no clipping, the music under the voice, the picture ends 0.5-0.7 s after the last word.
7. **Content checklist** (content-and-respect.md) and privacy audit (a contact sheet plus 100% crops of any text).
8. Report the numbers and the honest remaining issues.
