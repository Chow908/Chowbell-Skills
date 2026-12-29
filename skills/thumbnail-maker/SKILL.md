---
name: thumbnail-maker
description: "Make a thumbnail or capsule image from key art with a short readable title. Use for videos, store pages and devlogs."
---

# Thumbnail maker

1. Pick art you own, or paint new art with a local tool such as ComfyUI. Check that model's licence allows commercial use.
2. One focal subject, strong light against dark, at most four words.
3. Crop to size: `ffmpeg -i art.png -vf "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,drawtext=fontfile=FONT.ttf:textfile=title.txt:fontsize=110:fontcolor=white:borderw=6:x=60:y=h-th-60" -frames:v 1 thumb.png`
4. Shrink to 320x180 and check it still reads. Offer two versions.

## Don't
- Don't show scenes the game does not have as if they were gameplay.

v1.0
