# Text and branding

## What the four Shorts show
| Element | Observed | Rule |
|---|---|---|
| Title chip | White rounded rectangle, bold black sans, text sized to a single line, one emoji at the end, at the top left (about 14-20% of the height), on screen in frame 1, kept 3-6 s | Always on in frame 1; 3-6 s; one line, <= 26 characters; one emoji; no animation except an instant on/off |
| Corner logo | Feather-G "GODs POV" top right in 1 of 4 | Optional small bug at about 81-94% of the width, 5-8% of the height; same position every Short once adopted |
| Watermark | Vertical "gods_pov" on the character's clothing (torso or shirt side) in the artwork; a smaller "godspov_" at the lower side in other shots | Part of the character art, rotating and scaling with the character; low contrast |
| Cards | Full white frames, hand-lettered headlines, tables, wooden schedule sign | One per Short (see look-and-art.md) |
| Captions | No word-by-word burned-in captions seen in the sampled frames | Confirm with the user; if you add them, use the old 3D skill's caption rules |
| Signs in scene | Devanagari temple signs, "COIN OPERATED WISHING MACHINE", store signs | Only where the story needs them; readable at 100% |

## Safe areas (typical Shorts UI; confirm with the current app)
Keep text and faces out of the top 12%, the bottom 20% and the right-hand 14%. Faces at 30-45% of the height.
The title chip sits just under the top safe edge. A logo bug inside the top right is fine but must not touch the
right-hand icons.

## Fonts
- Title chip: a heavy, clean sans in black on white (any licensed font; the Poppins files in the 3D skill's
  `templates/public/fonts/` are under the SIL OFL and work). Put your chosen font in `public/fonts/` with its licence.
- Cards: a hand-lettered or marker font you have the right to use; check the licence for commercial video.

## Text rules
- Text appears with its moment and goes away with it; nothing is left on a prop afterwards.
- No text over a face, nothing cut by the frame edge, nothing smaller than 38 px at 1080 wide.
- The language of the text matches the voice. Do not label a translation as a translation.
- No dates, paths, user names or other identifiers of the maker anywhere (production.md).
- Emoji: one per chip, supplied as an image (Twemoji / Noto, both open licences) so renders look the same on every
  machine; never rely on the system emoji font in a render.
