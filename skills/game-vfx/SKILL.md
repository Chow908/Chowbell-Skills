---
name: game-vfx
description: Use before building, tuning or reviewing any real-time visual effect in a game.
---
# Game VFX
## Every effect
1. **Brief** in five lines: what it tells the player, when it fires, where it attaches, the three key frames, and what it must not look like.
2. **Three variants** that differ in at least three of: shape, motion, rhythm, material, secondary motion. A recolour is not a variant. Try: readable and cheap; painted; heavy and cinematic.
3. **Block out** timing and size with flat shapes before any texture work.
4. **Build**, capture frames at fixed times, fix one kind of problem per round, three to five rounds.
5. **Score** with someone other than the author where possible. "Builds and renders" is the honest status until then.

## Timing at 60 fps
Anticipation 2-14 frames, contact flash 2-5, body 8-20 (pop the scale, then dissolve or sweep), secondary 10-40, dissipation 20-60. Heals and shields have no contact frame. Frequent small hits get short tails.

## Value layering (judge in greyscale first)
Small white-hot core, saturated body, a dark backing 1.1-1.4x the body (alpha blended, since black is invisible when added), then smoke or dust, then a 5-10% accent. If it blows to white, turn glow off and add layers back one at a time.

## Review (0-3 each; anything under 2, go again)
Read at a glance, timing, layering, shape change, motion, placement, tail, identity, fit with the game. End with one concrete fix.

## Traps
Give painted plates a real alpha channel before importing. Keep smoke barely self-lit. Don't hide a wrong shape by lowering opacity. Change one thing per round.

## Recipes (seconds)
| Effect | Length | Beats (frames) |
|---|---|---|
| Heavy hit | 0.5 | contact 2-7; burst 2-12; sparks to 28; dust to 30 |
| Slash with fire | 0.6 | blade 1; crescent 2-10; flames to 35; smoke to 34 |
| Charge | 1.5 | gather 0-64; the only flash 64-70; bloom to 86 |
| Shield | 1.8 | glint 0-5; shell to 84; fragments 80-104 |
| Heal | 1.7 | seal 0-88; column 8-82; motes to 98 |
| Explosion | 1.3 | flash 9-12; fireball 6-40; smoke 14-76 |
| Projectile | flight 0.35-0.6 | always pair it with an impact on arrival |

Method adapted in part from the MIT-licensed `effekseer-vfx-skill` by kanaworksai-hue (paraphrased; no code copied).
