#!/usr/bin/env python3
"""chart.py "Title" "a=1,b=2" out.mp4|out.gif"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

title, data, out = sys.argv[1:4]
rows = [(k.strip(), float(v)) for k, v in (x.split("=") for x in data.split(","))]
W, H, FPS = 1280, 720, 30


def font(size):
    for name in ("arialbd.ttf", "Arial Bold.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


top = max(v for _, v in rows) or 1
slot = (W - 160) / len(rows)
with tempfile.TemporaryDirectory() as d:
    for f in range(FPS * 4):
        p = min(1.0, f / (FPS * 1.6))
        p = 1 - (1 - p) ** 3
        im = Image.new("RGB", (W, H), (16, 19, 26))
        g = ImageDraw.Draw(im)
        g.text((80, 50), title, font=font(52), fill=(232, 235, 242))
        g.line((80, 620, W - 80, 620), fill=(80, 90, 110), width=3)
        for i, (k, v) in enumerate(rows):
            x = 80 + i * slot + slot * 0.18
            y = min(618, 620 - 420 * v / top * p)
            g.rectangle((x, y, x + slot * 0.64, 618), fill=(143, 199, 255))
            g.text((x + slot * 0.32, y - 12), "%g" % round(v * p, 0 if v == int(v) else 1), font=font(30), fill=(232, 235, 242), anchor="ms")
            g.text((x + slot * 0.32, 660), k, font=font(28), fill=(154, 163, 181), anchor="ms")
        im.save(os.path.join(d, "%04d.png" % f))
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(d, "%04d.png")]
    if out.endswith(".gif"):
        cmd += ["-vf", "fps=15,scale=800:-1,split[a][b];[a]palettegen[p];[b][p]paletteuse", "-loop", "0", out]
    else:
        cmd += ["-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", out]
    subprocess.run(cmd, check=True)
print(out)
