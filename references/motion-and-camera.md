# Motion and camera: 2D puppets and a slow zoom

## What was observed
- Characters move as **rigid layers**: the head tilts and nods a few degrees, the eyes blink to arcs, the mouth swaps
  drawings every 2-4 frames while speaking, hands and arms change by swapping pose drawings, not by tweening limbs.
  (The user describes it as joint-based head and limb movement with discrete mouth and expression changes.)
- Backgrounds are static images. The whole composite (backdrop + characters) zooms slowly, with no parallax.
- Changes of place are hard cuts; a few reveals use a glow or a flash (about 0.3-0.4 s) and one used a fade through
  near black into a dark silhouette (Short 3 at about 33 s).

## Puppet rig (templates/src/gp/Puppet.tsx)
- Layers: body (a pose), head, eyes, brows, mouth. The head pivots at the neck about +-6 degrees; the mouth sits on
  the head and rotates with it.
- **Mouth**: 4-5 drawings (closed, dash, small o, open, wide/teeth). While a word is spoken, cycle them every 3
  frames starting from a shape chosen by a hash of the word (deterministic), closed between words if the pause is
  longer than 0.15 s. Never animate the mouth while the narrator speaks over a character who is not the speaker.
- **Blink**: a seeded schedule per character, about one blink every 3-4 s, 3 frames long (eyes -> closed arc), none
  in the first 0.5 s of a shot, never during a mouth-wide moment.
- **Head**: a slow sway (+-1.5 degrees, period 4-6 s) so a held pose does not look dead; a nod of 3-4 degrees on a
  stressed word; a turn toward the other speaker is a pose change, not a rotation.
- **Pose changes**: swap on a sentence start or a clause break, 1.5-3 s apart for the active speaker. A change is
  instant (no cross-fade); the zoom covers the join.
- **Reaction**: the listener swaps to a reaction expression (worried, surprised, thinking) about 0.3 s after the
  speaker's key word, and stays for the clause.
- Gestures: no faster than a pose swap every 0.5 s; avoid flicker between two similar poses (they should differ in
  at least one arm or the head angle by a clear amount).

## Camera (templates/src/gp/Zoom.tsx)
- A slow, eased scale of the whole shot about a focus point (usually the face): `scale(t) = s0 + (s1 - s0) * ease(t/T)`.
- Defaults: 2 %/s (so 6% over a 3 s shot), range 1-3 %/s, push in on about 2 of 3 shots, pull out on 1 of 3; lock
  0-1 shot in 8 (cards, titles, transitions). A deliberate emphasis push (up to +18% over 5-6 s) is allowed once or
  twice per Short on a face before the lesson.
- Ease: ease-in-out (a smoothstep). No bounce, no overshoot, no handheld shake, no rotation, no parallax.
- The backdrop and the characters share one transform. Prepare 8-10% extra picture around the frame so a push in
  never shows an edge, and a pull out starts already zoomed.
- Pivot: the zoom origin sits at the speaker's face (about 35-45% of the frame height) so the face stays framed and
  the captions area (if any) stays clear.
- The zoom must be a pure function of the frame number.

## Transitions
- **Hard cut** (default): change of place, speaker or card. Keep the same eye line across a cut inside a dialogue.
- **Flash / glow** (0.3-0.4 s): a divine reveal (Ardhanarishvara, Shiva appearing). A white-gold radial glow that
  peaks at the cut frame and fades out; no sound unless the story needs a chime.
- **Fade through dark** (about 0.5-0.8 s): time passes or a vision begins.
- No wipes, spins, page turns, zoom-blur or whip pans. The channel does not use them.

## Do not
- Do not tween limbs or bend arms; swap drawings.
- Do not animate the backdrop (no moving clouds, no flowing water) unless the story needs it (smoke from a diya is a
  small, looped, deterministic layer and fine).
- Do not move text. The title chip appears and disappears, nothing slides.
