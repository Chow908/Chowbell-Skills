#!/usr/bin/env python3
"""captions.py in.mp4 lines.srt out.mp4 [--vertical]. Needs ffmpeg."""
import os, re, subprocess, sys, tempfile

src, srt, out = sys.argv[1:4]
vert = "--vertical" in sys.argv
w, h = [int(x) for x in subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height", "-of", "csv=p=0", src]).decode().strip().split(",")[:2]]


def stamp(t):
    hh, mm, rest = t.strip().replace(",", ".").split(":")
    return "%d:%s:%05.2f" % (int(hh), mm, float(rest))


events = []
for block in re.split(r"\n\s*\n", open(srt, encoding="utf-8-sig").read().strip()):
    lines = block.splitlines()
    i = next(n for n, l in enumerate(lines) if "-->" in l)
    a, b = lines[i].split("-->")
    text = r"\N".join(lines[i + 1:]).replace("{", "(").replace("}", ")")
    text = re.sub(r"\*([^*]+)\*", lambda m: r"{\c&H00D7FF&}" + m.group(1) + r"{\c&HFFFFFF&}", text)
    events.append("Dialogue: 0,%s,%s,D,,0,0,0,,%s" % (stamp(a), stamp(b), text))
size = int(h * (0.036 if vert else 0.058))
margin = int(h * (0.24 if vert else 0.07))
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: %d
PlayResY: %d
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: D,Arial,%d,&H00FFFFFF,&H00101010,&H80000000,-1,1,%d,1,2,%d,%d,%d,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
%s
""" % (w, h, size, max(2, size // 12), w // 14, w // 14, margin, "\n".join(events))
src, out = os.path.abspath(src), os.path.abspath(out)
with tempfile.TemporaryDirectory() as d:
    open(os.path.join(d, "c.ass"), "w", encoding="utf-8").write(ass)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "ass=c.ass", "-c:v", "libx264", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "copy", out], cwd=d, check=True)
print(out)
