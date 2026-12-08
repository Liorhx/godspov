# Asset prep: what a puppet needs

This skill does not draw. The art can come from any source, including AI-assisted illustration; this file says what
the build needs from it. Keep the working files outside the published project.

## Layers per character pose
Every pose is exported as PNGs at the same canvas size (for example 1600x2000), same scale for every pose of that
character, transparent background, outline included, character cropped at the intended crop:
- `body.png`: torso, arms, hands and everything below the neck, no head
- `head.png`: head and hair with NO eyes and NO mouth drawn, face area clean skin
- `eyes/<name>.png`: open, half, closed arc, wide, squint, angry, worried (each a small transparent layer)
- `brows/<name>.png`: neutral, raised, worried, angry
- `mouths/<name>.png`: closed line, dash, small o, open with teeth and tongue, smile, frown
- `meta.json`: neck pivot (x, y) on the body, head attach (x, y) on the head, eye anchor, mouth anchor, brow anchor,
  default head tilt limits (about +-6 degrees)
Naming: `public/chars/<character>/<pose>/body.png` and so on; shared parts in `public/chars/<character>/parts/`.

## Pose library size
Everyman 6-8 poses; Krishna 8-10; each guest 2-4. A Short uses 3-5 poses per character, reused. Plan poses by the
meaning of the line (pointing, palm up, thinking), not by the beat count.

## Backdrops
`public/bg/<name>.jpg` at 1080x1920 or taller (for the slow zoom keep 8-10% extra on each side, so 1200x2133). Blur
is baked in for interiors. Keep a short list of 4-6 backdrops per Short and name them by place and time of day
(`living-night`, `office-day`, `kailash-day`, `temple-dark`). Painterly cutouts and cards go in `public/bg/` too.

## Cards
Draw in a paper-white 1080x1920 canvas with a safe area (top 12%, bottom 20%). Text in a handwritten or marker
font that you have the right to use. Check every word at 100% against the script (spelling, units, numbers) before the
build. Never reuse a real brand's name or logo.

## Cutout rules (when you cut a character from a generated or drawn picture)
- Cut along the outer edge of the outline, keep the outline whole; feather 0 px, no halo of the old background.
- Separate the head from the body at the neck with a hidden overlap (the head's neck stub tucks into the shawl).
- Remove baked-in eyes and mouths from the head layer; paint clean skin where they were.
- Keep the hair as part of the head; keep long hair behind the shoulders as part of the body if it falls behind.
- Name each pose after its meaning (`arms-crossed`, `finger-up`, `palm-open`).
- Check every layer on a mid-grey and on the backdrop at 200% for fringes.

## Image-tool prompt skeleton (if you use an image generator)
"2D flat cartoon, thick near-black outline, flat fills with one soft shade, <character spec>, three-quarter view,
cropped at the waist, plain light background, no text, no watermark, same face and proportions as the reference."
Always give the previous accepted image as the reference so the face and clothes stay identical. Reject any image
with a different face, extra fingers, garbled text or real brands. For deities, ask for the standard iconography in
words (see characters.md); do not ask for a living person's likeness.
