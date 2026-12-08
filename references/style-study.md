# Style study: the evidence behind the rules

Four published Gods POV Shorts were analysed (private analysis only; the files are not part of this skill and must
never be shipped or published). A fifth upload held all 1,780 frames of the Shiv/gender Short, which is the same
video as the third file, so it added nothing new. Method: `scripts/analyze_shorts.py` (decode at 135x240, a shot
change when the mean luma jump between frames is above 12, shots at least 8 frames apart; zoom by ECC affine
alignment of the first and last frame of each shot; L* of every pixel; ffmpeg `ebur128` for loudness), plus contact
sheets at one frame per 3 s and a few 100% crops. The numbers are estimates: expect +-1 shot per Short.

## Per video
| | 1. 7 Janmo ka Rishta | 2. Bhakti ka Weekly Schedule | 3. Jab Shiv ne bhi... gender equality | 4. Sawan Special: Vrat ka Sach |
|---|---|---|---|---|
| Length | 58.4 s | 58.4 s | 59.4 s | 61.5 s |
| Picture changes / story shots (mean, median s) | 18 / 16 (3.6, 3.55) | 21 / 20 (2.9, 2.85) | 17 / 15 (3.9, 3.3) | 19 / 17 (3.6, 3.6) |
| ffmpeg hard cuts | 13 | 15 | 9 | 16 |
| % still / % fast (3D-skill metric) | 73 / 11 | 69 / 15 | 51 / 16 | 55 / 12 |
| Mean L* (p5 to p95) | 48.7 (44-54) | 32.6 (14-61) | 51.4 (22-62) | 55.7 (45-73) |
| Loudness / LRA / true peak | -15.0 / 5.7 / +0.5 | -15.7 / 8.9 / +0.7 | -14.8 / 5.0 / +0.9 | -14.7 / 8.5 / +0.7 |
| Title chip | "Agni Pariksha 2.0" + sad emoji | "Bhakti Schedule" + anxious emoji | "The Patriarchy Complex" | "Bhakti wala buffet" + yum emoji |
| Corner logo | no | no | yes (top right) | no |
| Card (full white) | "HONOUR OVERDOZE" at about 15 s | "WEEKLY GOD PLAN" at about 48 s | none | "VRAT LOGIC 101" at about 39 s |
| Painterly cutouts | none | temple queue (about 18 s), coin wishing machine (about 39 s) | Ardhanarishvara (21 s, 45-48 s), Shiva with devotee (30 s) | none |
| Cast | boy, Krishna, wife in orange saree, family in the card | boy, Krishna, Shani | boy (blazer, ID lanyard), Krishna, Shiva / Ardhanarishvara | boy, Krishna, Shiva, a food-court attendant |
| Backdrops | living room at night with a moon, blurred | beige living room, dark Shani temple | open office blurred, Kailash, a dark reveal | food court blurred, thali, Kailash |

## What stays the same in all four
- Frame 1 shows the **everyman boy** (in Short 1 the woman at a door, then the boy) with the **title chip** on screen.
- **Krishna enters within the first 3-6 s** and is the main voice of the Short.
- A topical, slightly cheeky Hinglish title with one emoji; the topic is a modern habit, not a verse.
- Soft changes dominate: the same backdrop with a new pose or expression every 1.5-3 s; hard cuts change place or
  bring in a card or a cutout.
- The camera never stands still on a character shot: a slow zoom on the whole picture.
- Backdrops blur in interiors and are crisp painted mountains for the Kailash scenes.
- The voice almost never stops: at most one pause of 0.4 s or longer per Short at -40 dB.

## Where the 3D skill's targets must NOT be used
The 3D skill targets 56 beats per minute and about 5% still frames. The same analyzer reads 17-26 beats per minute,
51-73% still and 9-16 hard cuts per Short here. Copying the 3D cadence would make these Shorts frantic. Use the
targets in editing-and-pacing.md.

## Shot lists (seconds at which a new picture starts)
1. 0, 2.7, 5.7, 8.5, 13.3, 14.9, 15.2, 17.6, 17.8, 21.4, 24.9, 29.1, 33.8, 38.3, 40.5, 45.3, 48.5, 53.6
2. 0, 2.0, 5.1, 6.8, 11.2, 12.9, 13.9, 14.2, 17.4, 18.7, 20.1, 22.3, 26.1, 27.1, 33.9, 38.6, 41.6, 43.9, 46.6, 50.1, 54.4
3. 0, 4.4, 7.7, 13.1, 19.6, 20.0, 22.8, 26.0, 29.0, 31.4, 34.6, 34.8, 37.2, 40.0, 45.1, 50.0, 53.5
4. 0, 2.0, 3.1, 4.8, 9.7, 14.7, 18.9, 19.3, 20.4, 21.4, 27.4, 28.4, 34.2, 38.0, 39.0, 39.3, 41.5, 48.3, 57.9
Pairs 0.2-0.4 s apart (for example 19.6/20.0, 34.6/34.8, 18.9/19.3, 39.0/39.3, 14.9/15.2) are transition flashes or
glows, not story shots.

## Slow zoom (60 reliable shots)
Median 1.8-2.2 %/s per Short, typically 4-8 % over the shot, outliers up to +18 % over 6 s (a deliberate push toward a face), and
none at all on 0-14% of shots. 64-69% push in per Short (68% pooled), the rest pull out; 0-14% of shots are locked. One uniform scale about the picture centre fit
nearly every shot with correlation above 0.9, so there is no parallax between layers.

## Palette samples (k-means on single frames; starting values, check against your art)
- Krishna skin #939DE9 (lit) / #A6AAF1 (light), shawl #1F2760 / #14255A, dhoti #EBB443 / #EFA53F, sash #D55E37 / #C34C26,
  outline and hair #171319 / #191A1D (a near-black with a slight violet cast, not #000000).
- Shiva skin #89ACD6, leopard skin #DD993F, Shani skin grey #888C9D.
- Boy skin #FBB996, hair and outline #0D0D0E-#1A1F23. The woman's saree is about #C34C26, her skin about #CD9F82.

## Mouth and blink evidence
A face crop every 0.1 s (Short 3, 9.2-10.1 s) shows the everyman's mouth changing almost every 0.1 s between a flat
line, a short dash, a small "o" and an open mouth with teeth and tongue; eyes are black dots that become closed arcs
in a blink. So the mouth is a small set of swapped drawings, changed every 2-4 frames while speaking.
