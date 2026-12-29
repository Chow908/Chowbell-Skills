---
name: clip-finder
description: "Pick the best short clips out of a long recording or stream. Use when there is hours of footage and a few shorts are needed."
---

# Clip finder

1. Find loud and busy moments: `ffmpeg -i long.mp4 -af ebur128 -f null -` (look for peaks) and `ffmpeg -i long.mp4 -vf "select='gt(scene,0.35)',showinfo" -an -f null -`
2. Pull a still at each candidate and look. Add any times the person remembers.
3. Propose three to five clips of 15 to 45 seconds with a reason each, then cut the approved ones.

## Don't
- Don't include chat messages or names of viewers without permission.

v1.0
