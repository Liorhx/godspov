# Audio and voice

## Measured on the published Shorts
- Integrated loudness -14.7 to -15.7 LUFS, LRA 5.0-8.9 LU, **true peak +0.5 to +0.9 dBFS** (above full scale: a
  little distortion risk after re-encode). **Our target is -14 LUFS integrated, -1 dBTP**, LRA <= 7.
- Speech is nearly continuous: at most one pause of 0.4 s or longer per Short at -40 dB.
- Voice pitch in the 100-165 Hz range (male range); the boy's segments ran a little higher than Krishna's, which may
  mean a second voice **(unverified)**.
- Music and SFX could not be separated from the voice, so their levels are unknown. Do not copy a guess; set
  them with the rules below.

## Voice-over (any TTS or a recorded voice)
- **One narrator or a small cast of distinct voices**: Krishna's voice calm and warm, the everyman lighter and
  quicker. In a two-voice scene the voices must be clearly different. Never clone a real person's voice.
- **Script file**: `SPEAKER: text`, one per line (script-and-story.md). Ask before changing text.
- **Pronunciation**: Hindi and Sanskrit names are misread by general TTS. Keep the script spelling, add a per-turn
  respelling (for example "Krishn" vs "Krishna" as your engine prefers), check with a local speech-to-text pass and by
  ear, and map the timings back to the script spelling. Check numbers and acronyms the same way.
- **Pace**: aim for the 58-61 s target; set the speed so the script fits, not the other way round.
- **Cost control and secrets**: samples only (about 60 characters per role) until the user approves; keep API keys in
  an env file outside the Remotion project (Remotion loads `.env` into the render browser); never print or ask for a key.
- **Build once, cache per turn**: one file per line; a retake rebuilds only that turn.
- **Timings**: forced alignment (any provider) gives word onsets and ends; re-align if onsets look late. The planner
  anchors to these words.

## Music
- One bed per Short, a calm devotional-contemporary mix (flute, tanpura, soft percussion) chosen to match the
  mood; no lyrics that compete with the voice.
- About 14 dB under the voice RMS, ducked another -3 dB under speech, fade out 0.6 s at the end.
- **Licences**: use only music you hold a licence for. A library track can still trigger a content claim; if one
  does, drop that library. Devotional songs and bhajans are usually someone's copyright: do not use them unlicensed.

## SFX
- Story SFX only, on the exact word: a gentle chime on a divine reveal, a coin drop on a "price", a bell, a
  door, a sigh. 4-8 per 60 s. No whoosh on every cut.
- Level each cue against the voice: one-shots about 8 dB under the voice peak, beds about 20 dB under the speech RMS.
- Synthesised SFX are fine (deterministic, 48 kHz, short fades).

## Master
Two-pass `loudnorm` to -14 LUFS, -1 dBTP, then mux with the video (render-and-qa.md). The picture ends 0.5-0.7 s after
the last word; never overlap-crossfade cut segments (the audio shortens and the plan drifts).
