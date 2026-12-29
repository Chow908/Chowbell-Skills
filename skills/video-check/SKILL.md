---
name: video-check
description: Check a finished video before posting it, including size, length, loudness, black or silent gaps and safe areas. Use before a trailer or clip goes out.
---

# Video check

1. Size, frame rate, codecs and length: `ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of default=nw=1 in.mp4`
2. Loudness: `ffmpeg -i in.mp4 -af ebur128=peak=true -f null -` (aim near -14 LUFS, true peak under -1 dB).
3. Black or silent stretches: `ffmpeg -i in.mp4 -vf blackdetect=d=0.5 -af silencedetect=d=1 -f null -`
4. Pull a still every few seconds and look: `ffmpeg -i in.mp4 -vf fps=1/3 still_%03d.png`. Check text is readable, spelled right and clear of the edges (keep vertical video text out of the top and bottom fifth).
5. Report pass or fail per item with the number. Say that sound quality needs a person to listen.

## Don't
- Don't call it checked if you only read the file details.
- Don't re-encode or upload without asking.

v1.0 - first draft, with Don't section and trigger check.
