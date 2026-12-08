# Production

## Structure
- A **contract file** at the root of each Short's folder: topic, script, sources, cast and poses used, backdrops,
  cards, voice, music, the plan stats and the binding decisions made so far.
- One entry per Short (`index.ts` + `Root.tsx` composition id letters, digits and `-` only) and its own bundle dir;
  never edit the shared Root of another Short.
- A **typecheck gate** (`npm run typecheck`) before every bundle: one syntax error breaks everyone's bundle.
- Shared pieces (puppet rig, zoom, chip, card) change only additively: a new prop that defaults to the old behaviour.

## Workflow (gates)
1. Brief, script, sources. STOP.
2. Voice-over, timings, the plan with stats. STOP.
3. Asset sheets (cast poses, backdrops, cards) as a contact sheet. STOP.
4. A 15 s pilot with voice, music, chip and two cuts. STOP.
5. Full build, render, QA, deliver with paths and an honest list of what remains.
At every stop: file paths and what does not yet work.
If asked to work autonomously, do not stop; decide and report.

## Self-critique loop
After each version, name the 2-3 biggest weaknesses (a pose that does not match the line, a card word too small,
a dead stretch with no new picture for 5 s), fix them biggest first, re-measure, and keep a change only if the numbers
and the eye check both improve.

## Budget and agents
Default to no sub-agents; use 2-3 at most when a job truly needs them. Use contact sheets, at most 3 images per step,
and never re-render unchanged frames.

## Privacy and housekeeping
- Nothing from the maker's computer or identity in the published picture, voice or description: no folder paths,
  user names, emails, other project names, dates, or private files.
- Reference Shorts and frames stay outside the project and its git repo; never ship or publish them.
- No extra installs and no git commits unless asked; the starter's own `npm install` is the exception.
- Keep API keys outside the project.
