# godspov-shorts: a Claude skill for 2D cutout mythology Shorts in Remotion

A skill that teaches Claude how to plan, script, build, render and QA the vertical Shorts of the **Gods POV**
channel (@Gods_pov): a chibi everyman asks, a lavender-blue Krishna answers, Shiva or Shani settles it, and a card
shows the joke. It is built from the same layout as the `inkbeat-shorts` skill, but the production method is
**2D cutout / puppet animation (a motion comic)**, not 3D: flat outlined characters made of layers, over blurred
painted backdrops, with discrete mouth and expression swaps and a slow whole-picture zoom.

## Where the rules come from
Four published Shorts (58-62 s, 1080x1920) were measured frame by frame: 17-21 picture changes each, a story shot of
about 3-4 s, a slow zoom of about 2 %/s on almost every shot (about two thirds push in), 9-16 hard cuts, loudness
about -15 LUFS, one full-frame infographic card in three of the four, a title chip in frame 1 and no word-by-word
captions in the sampled frames. The numbers, the shot lists and the palette are in `references/style-study.md`.
`scripts/analyze_shorts.py` reproduces them on any Short.

## Install
Copy the `godspov-shorts` folder into your project's `.claude/skills/` folder (or upload it as a skill in Claude):
```
your-project/.claude/skills/godspov-shorts/
  SKILL.md  references/  scripts/  templates/
```

## What's inside
- `SKILL.md`: the format at a glance, the workflow, five rules each for look, cast, motion, text and audio, and the
  list of what is unverified.
- `references/` (12 files): style-study, look-and-art, characters, asset-prep, motion-and-camera,
  editing-and-pacing, script-and-story, text-and-branding, audio-and-voice, content-and-respect, production,
  render-and-qa.
- `scripts/` (Python 3 + numpy + ffmpeg): `analyze_shorts.py` (shots, hard cuts, zoom per shot, light, loudness),
  `contact_sheet.py` (a labelled sheet for the muted read), `flicker.py` (one-frame spikes).
- `templates/`: a Remotion 2D starter: layered puppets with mouth and blink swaps, the slow zoom, title chip, logo,
  flash and dark transitions, placeholder drawing so it renders before art exists, and the word-anchored planner
  `plan/plan_src.py`.

## What you need
Node.js (`npm install` in the copied `templates/`), ffmpeg on PATH, Python 3 with numpy (and Pillow for the contact
sheet, OpenCV optional for the zoom measurement), a TTS or recorded voice with word timings, the layer art (see
`references/asset-prep.md`), and music you hold a licence for.

## A first prompt
```
Using the godspov-shorts skill, start a new Short from templates/, render the DemoShort still, then plan a 60 s Short
on <topic> from my script in script.txt. Show me the plan and its stats, then the asset checklist. Stop after each step.
```

## Honest notes
- The voice-over of the reference Shorts was not transcribed, so script structure and language are inferred from the
  titles and pictures; music and SFX levels are unknown. SKILL.md section 12 lists every open question.
- The Remotion starter was written without network access. Its TypeScript was checked in strict mode against hand
  written stubs of `react` and `remotion`, and its animation helpers and planner were run on a sample file, but it was
  **never installed or rendered with the real packages**. The first `npm install` and `npm run typecheck` is its real
  test: fix what they report.
- Deities are depicted with standard iconography and dignity; read `references/content-and-respect.md` before the
  first script.

## License
MIT, see [LICENSE](LICENSE). Remotion is not MIT; see THIRD_PARTY_NOTICES.md.
