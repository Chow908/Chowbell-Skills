---
name: loop-cover
description: "Turn a piece of key art into a seamless looping cover with a slow breathing zoom. Use for store capsules, devlog headers or social covers."
---

# Loop cover

1. Use art you own. Ask for the size (896x640 for a header, 1080x1080 for social).
2. 6 second seamless loop: `ffmpeg -loop 1 -i art.png -vf "scale=iw*2:ih*2,zoompan=z='1.04+0.04*sin(2*PI*on/180)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=180:s=896x640:fps=30" -frames:v 180 -pix_fmt yuv420p cover.mp4`
3. GIF if needed: `ffmpeg -i cover.mp4 -vf "fps=15,split[a][b];[a]palettegen[p];[b][p]paletteuse" cover.gif`
4. Check the first and last frames match.

## Don't
- Don't distort the art to fit; crop and ask.

v1.0
