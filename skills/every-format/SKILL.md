---
name: every-format
description: "Render one finished video in the common posting shapes: 16:9, 9:16, 1:1 and 4:5. Use when a clip goes to several platforms."
---

# Every format

1. For each shape use fit-over-blur so nothing is cut off: `ffmpeg -i in.mp4 -filter_complex "[0:v]split[a][b];[a]scale=W:H:force_original_aspect_ratio=increase,crop=W:H,boxblur=20[bg];[b]scale=W:H:force_original_aspect_ratio=decrease:force_divisible_by=2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy out_WxH.mp4`
2. Sizes: 1920x1080, 1080x1920, 1080x1080, 1080x1350.
3. Check one still of each for readable text.

## Don't
- Don't crop away the interface without asking.

v1.0
