---
name: video-sound
description: "Mix voice or game sound with a music bed and set loudness for posting. Use when audio levels are uneven or music drowns speech."
---

# Video sound

1. Duck music under the main sound: `ffmpeg -i video.mp4 -i music.mp3 -filter_complex "[1:a]volume=0.5[m];[0:a]asplit[v1][v2];[m][v1]sidechaincompress=threshold=0.03:ratio=8:release=400[d];[v2][d]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -c:v copy -c:a aac out.mp4`
2. Measure: `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -`
3. Report the numbers and ask the person to listen; numbers do not tell whether it sounds good.

## Don't
- Don't use music you cannot license.
- Don't say it sounds right without a person listening.

v1.0
