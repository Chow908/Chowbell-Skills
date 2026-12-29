---
name: video-effects
description: "Apply a named effect to a clip: punch in, spotlight, glitch, shake, framed on blur, tile grid, vertigo-style push or a zoom transition. Use when a trailer shot needs a lift."
---

# Video effects

Run `python scripts/fx.py EFFECT in.mp4 out.mp4 [--at SECONDS]`. For the transition: `python scripts/fx.py zoom-through a.mp4 out.mp4 --with b.mp4`.

| Effect | What it does | Good for |
|---|---|---|
| punch-in | sudden closer framing from `--at` | a hit or a reveal |
| spotlight | darkens the edges | pointing at the centre |
| glitch | colour split and noise for half a second at `--at` | damage, horror beats |
| shake | camera shake for half a second at `--at` | impacts |
| framed | clip floating over its own blurred copy | showing UI whole |
| tiles | 2x2 repeat | a beat-drop moment |
| creep | slow push toward the centre | dread, tension |
| zoom-through | zooms from one clip into the next | scene changes |

**More effects** (needs Pillow): `python scripts/fx2.py EFFECT in.mp4 out.mp4 [--at SECONDS] [--text "TITLE"]`

cube-spin, depth-cards, frame-break, grid-dive, infinite-zoom, glass, magnifier, phone-fan, portal, pull-back, ribbon, screen-in-screen, shatter, tunnel, title-orbit, vertigo. `clone` and `pop-out` also need `--matte matte.png` (white where the subject is). Output is 960 wide at 30 fps; it suits social clips more than a 4K trailer.

1. Ask what the moment should feel like and suggest one effect, not five.
2. Run it, pull stills at the effect time and show them.

## Don't
- Don't stack effects until asked.
- Don't use fast flashing; it can harm some viewers.
- Don't overwrite the source.

v1.0
