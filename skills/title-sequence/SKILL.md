---
name: title-sequence
description: "Render a short 3D title reveal with Blender: extruded lettering, a glow and a slow camera push. Use for a trailer opening or end card."
---

# Title sequence

1. Ask for the title, two colours and the mood. Needs Blender 4.2 or newer (free).
2. `blender -b -P scripts/title.py -- "TITLE" out_frames "#ff3355" 90`
3. `ffmpeg -framerate 30 -i out_frames/%04d.png -c:v libx264 -crf 18 -pix_fmt yuv420p title.mp4`
4. Show stills from the start, middle and end.

## Don't
- Don't use a font you may not use commercially.

v1.0
