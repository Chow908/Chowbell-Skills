---
name: video-intake
description: "Turn a raw recording into a tight cut by removing dead air. Use when gameplay or a talking clip needs trimming before editing."
---

# Video intake

1. Look at it: `ffprobe -v error -show_entries format=duration -of csv=p=0 in.mp4`
2. Find silence: `ffmpeg -i in.mp4 -af silencedetect=noise=-35dB:d=0.8 -f null -`
3. List the stretches to keep, show them with times, and get a yes. Quiet gameplay is not always dead air.
4. Cut each: `ffmpeg -ss START -to END -i in.mp4 -c:v libx264 -crf 18 -c:a aac part01.mp4`
5. Join: write `file 'part01.mp4'` lines to list.txt, then `ffmpeg -f concat -safe 0 -i list.txt -c copy cut.mp4`
6. For a transcript use a local speech tool if one is installed; otherwise ask for one.

## Don't
- Don't overwrite the recording.
- Don't cut on silence alone without a look.

v1.0
