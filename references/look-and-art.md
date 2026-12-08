# Look and art

## The picture in one sentence
Flat, thickly outlined 2D characters placed over a blurred painted or photographic backdrop, lit by the backdrop's
mood, with a slow zoom over everything.

## Characters over backdrops
- **Characters are flat**: one fill colour per part, at most one soft cel shade (a darker tone under the chin, along
  the shawl, under the hair). No gradients, no glossy highlights beyond a small eye highlight and the necklace line.
- **Outline**: near-black (#171319 family), about 8-10 px at 1080 wide in close-ups and about 5-6 px in wide shots; it
  is drawn into the artwork, not added in post, so it scales with the zoom. Same weight on every character in a shot.
- **Blush**: round soft blush discs on the cheeks of the chibi everyman and the woman; Krishna's face has none (a
  small contrast under the eyes instead).
- **Backdrops**: blurred depth-of-field interiors (the blur is baked into the image, not applied live) so the flat
  character reads at once. Kailash scenes use a crisp painted mountain under a bright sky. Do not blur a backdrop that
  carries a story fact (a sign, a queue): keep that crisp and use it as a cutout instead.
- **Dark scenes** (a Shani temple at night): backdrop near black with faint architecture, a sign in Devanagari
  readable at 100%, the character still fully lit and outlined. The dark scene is a story beat, not the default.
- **Lit-scene light**: mean L* 49-56. Warm interiors (lamp and window), cool daylight snow. Check mean L* of every
  shot with `analyze_shorts.py`; if a lit scene falls below 45, brighten the backdrop, not the character.

## Cutouts and cards
- **Painterly cutouts** (a queue at a temple, a coin wishing machine, Ardhanarishvara, Shiva blessing a devotee) are
  fully illustrated, detailed and richer than the flat cast, shown full-frame for 2-6 s while the voice describes the
  scene. They are the channel's "wide shots" and "inserts".
- **Infographic cards**: a white or paper full-frame card in a hand-lettered comic style: a headline with a red
  underline and little burst marks, a two-column table or a list with small drawings and arrows, a wooden sign for a
  schedule. One per Short. Letters are big enough to read on a phone: headline >= 90 px, body text >= 38 px at 1080.
- A character never overlaps a card; cut to the card, then cut back.

## Colour discipline
- Fixed identity colours per character (see characters.md); do not re-grade a character per scene. If a scene is
  dark, darken the backdrop, keep the character's colours.
- Warm against cool in every frame: a warm skin or dhoti against a cool backdrop, or Krishna's cool blue against a
  warm interior. No monochrome frame.
- One accent at a time: gold for divine ornaments, red-orange for sashes and the underline of a card headline.

## What to avoid
- Photoreal skin or faces on cast characters, 3D shading, rim lights, film grain, bloom or heavy vignettes.
- A pure white or flat-colour backdrop behind a character (white is for cards only).
- Text baked into backdrops that is not in the language of the video or not meant to be read (blur it).
- Real brands or logos on food, phones, shops or cars. Blur or redraw them as neutral products.
