# Strategy — The Penguin on the Night Shift

## Concept
One glance, one joke, one warm feeling: a very sleepy penguin is the
lighthouse keeper. Heavy eyelids and raised brows say he is fighting
sleep on purpose; the raised lantern and the lighthouse beam both point
at one small boat whose sail has a closed eye and a blush — the boat is
sleepier than he is, and he is keeping the light on for it anyway.

## Composition (thumbnail-first)
- Hero penguin fills the centre at large scale: dark body and cream
  belly/face read instantly against the deep navy sky, even at favicon
  size. Orange beak/feet and the red scarf are the only warm accents on
  him, so the eye lands on his face first.
- Lighthouse on the left third: tapered red/cream stripes, glowing lamp
  room, and a translucent beam raking diagonally across the frame to
  the boat — the beam is the story's arrow (keeper → light → boat).
- Sleepy boat bottom-right, small against the penguin: the size
  contrast is the humour (tiny boat, huge responsibility).
- Keeper storytelling props: navy cap with yellow band and lamp badge,
  red striped scarf with wind-blown fringed tail, lit window and arched
  door in the tower, crescent moon with a closed eye echoing the theme.

## Style
Bold flat vector-style illustration, drawn procedurally with PIL at 2x
and downscaled with LANCZOS for clean edges. Limited palette (navy,
teal, cream, red, lamp yellow, orange), thick ink outlines, no
gradients except the sky, no text or letters anywhere (sleep is shown
with closed-eye arcs, never "Zzz").

## Technical
- `main.py` writes exactly one 1024x1024 PNG to
  `(MAKEFUN_OUTPUT_DIR or /output)/entry.png`, creating the directory
  if needed. Deterministic output (seeded starfield), no external
  assets, fonts, or network. Flat shapes compress well under 1 MiB.

Validated locally before submission.
