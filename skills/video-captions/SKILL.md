---
name: video-captions
description: "Burn readable captions into a video, with an optional highlight colour on key words. Use when a clip needs on-screen text for sound-off viewers."
---

# Video captions

1. Get an .srt file, or write one from the transcript with real timings. Wrap a key word in *stars* to highlight it.
2. `python scripts/captions.py in.mp4 lines.srt out.mp4` (add `--vertical` for 9:16 safe placement).
3. Pull a still from three captions and check spelling, size and that nothing covers the interface.

## Don't
- Don't guess words you could not hear.
- Don't place text in the top or bottom fifth of vertical video.

v1.0
