---
name: word-highlight
description: "Draw a highlight box over one word or area in a screenshot, animated. Use to point at something in a still."
---

# Word highlight

1. Find the box position and size in pixels.
2. `ffmpeg -loop 1 -t 3 -i shot.png -vf "drawbox=x=X:y=Y:w=W:h=H:color=yellow@0.35:t=fill:enable='gte(t,0.6)',format=yuv420p" out.mp4`
3. Check the word is still readable.

## Don't
- Don't highlight more than one thing at a time.

v1.0
