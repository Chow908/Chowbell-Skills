---
name: reel-export
description: Convert a landscape game clip to a vertical 1080x1920 video for Reels, Shorts or TikTok. Use when a clip is needed in vertical form.
---

# Reel export

1. Look at stills first and decide where the action is.
2. Action in the middle, crop: `ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac out.mp4`
3. Wide action or UI at the edges, fit over a blurred fill: `ffmpeg -i in.mp4 -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20[bg];[0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac out.mp4`
4. Run `video-check` on the result and show a still.

## Don't
- Don't overwrite the original.
- Don't post it.

v1.0 - first draft, with Don't section and trigger check.
