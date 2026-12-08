---
name: godspov-shorts
description: 2D cutout/puppet "motion-comic" mythology Shorts for the Gods POV channel (@Gods_pov): a chibi everyman talks to a lavender-blue Krishna (or Shiva, Hanuman, Shani) about a modern problem, in vertical 1080x1920 videos of about 60 s. Covers the measured pacing (a new picture every ~3 s, slow whole-frame zoom, almost no word captions), the flat-ink-on-blurred-backdrop look, the cast bible, layered puppets with mouth and blink swaps, title chip + logo + watermark, infographic cards, Hinglish voice-over and loudness, content-respect rules for deities and scripture, and a Remotion 2D starter. Use it whenever the user wants to plan, script, build, render or QA a Gods POV Short, an animated Krishna/Shiva/Mahabharata/Gita life-lesson Short in this style, or a new channel skill based on this one, even if they never say "Gods POV".
---

# godspov-shorts: 2D cutout mythology Shorts in Remotion

A field guide for the Gods POV channel, written from four of its published Shorts (58-62 s, 1080x1920, 30 fps),
measured frame by frame. Where something was measured, the number is given. Where it was only inferred from pictures
or titles, it says **(inferred)**. Where nothing was available, it says **(unverified)** and lists it in section 12.
The voice-over was never transcribed here, so story and language rules are inferred from titles and pictures.

The channel's own description: animated stories inspired by Lord Krishna, the Bhagavad Gita, the Mahabharata, the
Ramayana and Hindu mythology; life lessons, karma, dharma, faith. A new story every week.

Deeper notes live in `references/`. Read the one you need, not all:
- [style-study.md](references/style-study.md): the raw numbers per video and what each one contains (the evidence)
- [look-and-art.md](references/look-and-art.md): flat ink characters on blurred painted backdrops, palette, outline
- [characters.md](references/characters.md): the cast bible (everyman, Krishna, Shiva, Shani, women) and drawing rules
- [asset-prep.md](references/asset-prep.md): the layer sheets a puppet needs, naming, cutout rules, image-tool prompts
- [motion-and-camera.md](references/motion-and-camera.md): puppet rig, mouth and blink swaps, the slow zoom, transitions
- [editing-and-pacing.md](references/editing-and-pacing.md): shot grammar and the measured targets
- [script-and-story.md](references/script-and-story.md): the story formula, Hinglish, length, hooks, endings
- [text-and-branding.md](references/text-and-branding.md): title chip, logo, watermark, infographic cards, safe areas
- [audio-and-voice.md](references/audio-and-voice.md): voice, music, SFX, loudness (measured -15 LUFS, to be -14)
- [content-and-respect.md](references/content-and-respect.md): rules for depicting deities and handling scripture
- [production.md](references/production.md): plan-first workflow, gates, privacy
- [render-and-qa.md](references/render-and-qa.md): render recipe and the QA routine

`scripts/` (Python 3 + numpy + ffmpeg; OpenCV optional): `analyze_shorts.py` (shots, zoom, light, loudness),
`contact_sheet.py` (a labelled contact sheet), `flicker.py` (one-frame spikes). `templates/` is a Remotion 2D starter
(layered puppets, mouth and blink swaps, slow zoom, title chip, logo, card, transitions, word-anchored planner).

## 0. This is NOT the 3D skill
The channel is **2D cutout animation (motion comic)**: flat, thickly outlined characters made of a few layers, pasted
over mostly static backdrops, with discrete mouth and expression swaps and a slow zoom on the whole picture. Do not
use three.js, toon shaders, post-process ink, beat-driven orbits or motion blur. Those rules (56 beats/min, 35% fast
frames, GPU locks, shadow-crawl fixes) do not apply and would make the videos look wrong. What carries over from the
3D skill: plan-first workflow, anchoring everything to voice-over words, QA habits, loudness and privacy discipline.

## 1. The format at a glance (measured on 4 Shorts)
| Thing | Value |
|---|---|
| Frame | 1080x1920, 30 fps, H.264 about 1.9-2.0 Mbps, AAC about 128 kbps |
| Length | 58.4-61.5 s (always just under 62 s). Aim 58-61 s |
| Picture changes | 17-21 per Short (15-20 story shots + 1-2 flashes), about 17-22 per minute; story shots average 2.9-3.9 s (median 2.8-3.6 s) |
| Very short shots | 0.27-0.4 s only as transition flashes or glows, never as story shots |
| Longest hold | 5-10 s on a talking character |
| Hard cuts (ffmpeg scene > 0.3) | 9-16 per Short; the rest are soft changes (same backdrop, new pose) |
| Camera | slow zoom on almost every shot: median 1.8-2.2 %/s per Short, typically 4-8 % over the shot; 64-69% push in, the rest pull out; 0-14% of shots locked |
| Parallax | none: backdrop and character scale together (edge and centre motion match) |
| Light | mean L* 49-56 for lit scenes; a deliberately dark temple scene drops one Short to 33 |
| Audio | about -15 LUFS integrated (-14.7 to -15.7), LRA 5-9 LU, true peak +0.5 to +0.9 dBFS (over), speech almost continuous |
| On-screen text | a title chip in the first frame (kept 3-6 s); no word-by-word captions in the sampled frames **(verify)** |
| Cast per Short | an everyman boy in every Short + Krishna in every Short + 0-2 guests (Shiva, Shani, Hanuman, a woman) |
| Cards | 3 of 4 Shorts have one full-frame infographic card at 15-48 s; 2 of 4 have painterly cutouts |

## 2. The idea of the show (inferred)
A relatable modern situation (a bride leaving home, a weekly "bhakti schedule", a fast with a feast, sexism at the
office) is put to Krishna, who answers like a witty, unbothered friend leaning on a sofa, often with Shiva or another
deity as the authority who settles it. A card or a painterly cutout shows the "joke" (a table, a schedule, a queue).
The last lines turn it into one life lesson. Details and the structure in script-and-story.md.

## 3. Workflow (plan first, never type a time)
1. **Brief and script** (script-and-story.md): topic, source for any scriptural claim, ~150-175 words of Hinglish.
2. **Voice-over** and **word timings** (audio-and-voice.md). Every shot, pose, chip and card is anchored to a word.
3. **Plan** with `templates/plan/plan_src.py`: shots, camera zoom, poses, speakers, cards, transitions; print the stats
   and check them against section 1. STOP and show the plan.
4. **Assets** (asset-prep.md): pose sheets for each speaker, backdrops, cards. Check every pose at 100% before
   building. STOP and show a contact sheet of the assets.
5. **Build** the composition in `templates/` (Remotion 2D). Render a 15 s pilot with audio. STOP.
6. **Final render**, then QA (render-and-qa.md): `analyze_shorts.py`, `contact_sheet.py`, muted read, loudness, content
   checklist. Report paths and an honest list of what is left.
If the user says to work without stopping, skip the STOPs and report your decisions at the end.

## 4. Look in five rules (look-and-art.md)
1. Characters are **flat vector-style cartoons with a thick near-black outline** (about 8-10 px at 1080 wide in
   close-ups), flat fills with at most one soft shade, round blush on the cheeks.
2. They sit on **backdrops that are painted or photographic and blurred** (living room at night, office, food court,
   temple, a crisp snowy Kailash). Never a flat colour, never the same backdrop as the previous scene without a reason.
3. Characters are **cropped at the waist or chest**, centred, filling 70-95% of the frame width in close-ups.
4. **Colours carry identity**: Krishna lavender-blue #939DE9 with a navy shawl and gold-yellow dhoti; Shiva a cooler
   blue-grey #89ACD6; the everyman boy peach skin #FBB996 with black hair and a mustard tee. Keep them fixed.
5. Bright and clean: mean L* about 50-56 for lit scenes. Dark is a story choice (a night temple), not a default.

## 5. Cast in five rules (characters.md)
1. Two drawing registers share every frame: a **chibi everyman** (huge round head, dot eyes, tiny mouth) and
   **semi-realistic, slightly manga divine figures** (long face, half-lidded eyes, wavy hair). Keep each in its register.
2. Krishna always: peacock feather, gold headband, white "U" tilak, thin glowing yellow necklace, gold armbands,
   navy shawl, yellow dhoti, red-orange sash. Calm, amused, three-quarter pose.
3. Every character carries the small vertical **gods_pov watermark** on the clothing as part of the art.
4. Guests keep standard iconography (Shiva: crescent, cobra, trident with damru, leopard skin; Shani: dark skin,
   black turban, moustache). Never invent iconography; check it (content-and-respect.md).
5. No real person's likeness and no real brand logos on anything.

## 6. Motion in five rules (motion-and-camera.md)
1. Each character is a **puppet of layers**: body pose (one of 6-10 per character), head, eyes, brows, mouth.
2. **Mouth**: 4-5 shapes swapped every 2-4 frames while the voice speaks, closed between phrases. Blinks swap the eyes
   to arcs for about 3 frames at deterministic times. Head tilts and small shoulder moves between pose changes.
3. **Zoom every shot** about 2 %/s (push in about 2:1 over pull out), eased, on the whole composite together. Lock
   about 1 shot in 10 (a card or a title).
4. **Cut on the beat of the sentence**, not on every word: a new picture about every 3-3.5 s, with a soft change (new pose
   on the same backdrop) preferred to a hard cut for the same speaker.
5. **Every frame is a pure function of the frame number**: no `Math.random`, no `Date`, seeded blinks only.

## 7. Text and branding in five rules (text-and-branding.md)
1. **Title chip** in the first frame: a white rounded box, bold black sans, one emoji, at the top left, kept 3-6 s.
2. **Logo** (feather + "GODs POV") top right, small; present in 1 of 4 sampled Shorts **(confirm whether now standard)**.
3. **Watermark** "gods_pov" painted on the clothing, vertical, small; never as an overlay layer.
4. **One infographic card** per Short, hand-lettered look, the picture of the punchline.
5. Everything stays inside a safe area (top 12%, bottom 20% and the right 14% edge are covered by the app UI).

## 8. Audio in five rules (audio-and-voice.md)
1. One continuous narration with almost no gaps; voices clearly distinct if a second voice is used **(unverified)**.
2. Master to **-14 LUFS, -1 dBTP** (the published files run -15 LUFS with true peaks over 0 dBFS: do not copy that).
3. Music bed far under the voice, ducked; licensed tracks only.
4. SFX only on story words; no whoosh on every cut.
5. The picture ends about 0.5-0.7 s after the last word.

## 9. Content and respect: non-negotiable (content-and-respect.md)
Deities are shown warmly and recognisably; the humour is aimed at human habits (transactional bhakti, social
pressure), never at a deity or a community. Scripture and mythology claims need a named source and an honest label
when a story is a folk telling. No real person's likeness, no political or community targeting, no medical or legal
advice. If a script needs a claim you cannot source, rewrite it or flag it before building.

## 10. Start every new Short from `templates/`
1. Copy `templates/` into a project folder, `npm install`, put your layers in `public/chars/` and `public/bg/`.
2. Run `npm run typecheck` then render the `DemoShort` still to see the baseline (placeholders draw without art).
3. Write the script and timings, edit `SHOTS` in `plan/plan_src.py`, run it, build on `src/gp/`.
The starter was written without network access, so **it has not been installed or rendered**; the first
`npm install` + `typecheck` is the first test. Fix what it reports and keep the fixes.

## 11. Habits that save the most time
- Fix the cast and the poses first; scripts change, the cast must not.
- Reuse backdrops and poses: a Short is 17-21 pictures built from about 4-6 backdrops and 3-4 characters.
- Check a muted contact sheet: the title chip, the cards and the faces should tell the story.
- Name any claim's source in the plan notes, not in the video.
- One owner per area, contract file, and a typecheck before every bundle (production.md).

## 12. What is unverified (ask the user)
- Language and exact script structure: titles suggest Hinglish, the audio was not transcribed.
- Whether there is a second voice for the boy (pitch of the boy segments ran a little higher, 122-165 Hz vs 100-148 Hz).
- Music and SFX: not separated from the voice, so levels are unknown.
- Whether word captions exist in any Short (none seen in about 80 sampled frames).
- Whether the corner logo is the new standard (seen in 1 of 4).
- How the layers are made and animated today (the user's note: joint-based head and limb moves, discrete mouth and
  expression changes; the art itself may be AI-assisted).
