#!/usr/bin/env python3
"""fx.py EFFECT in.mp4 out.mp4 [--at s] [--with b.mp4]. Needs ffmpeg."""
import argparse, os, subprocess, tempfile

p = argparse.ArgumentParser()
p.add_argument("effect", choices=["punch-in", "spotlight", "glitch", "shake", "framed", "tiles", "creep", "zoom-through"])
p.add_argument("src")
p.add_argument("out")
p.add_argument("--at", type=float, default=1.0)
p.add_argument("--with", dest="other")
a = p.parse_args()


def probe(path):
    v = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                 "stream=width,height,r_frame_rate:format=duration", "-of", "default=nw=1", path]).decode()
    d = dict(l.split("=", 1) for l in v.split())
    n, m = d["r_frame_rate"].split("/")
    return int(d["width"]), int(d["height"]), float(n) / float(m), float(d["duration"])


w, h, fps, dur = probe(a.src)
t = a.at
win = "between(t,%f,%f)" % (t, t + 0.5)
inputs = ["-i", a.src]
chains = {
    "punch-in": "[0:v]split[a][b];[b]crop=iw/1.35:ih/1.35,scale=%d:%d[z];[a][z]overlay=enable='gte(t,%f)'[v]" % (w, h, t),
    "spotlight": "[0:v]vignette=angle=PI/3.2[v]",
    "glitch": "[0:v]rgbashift=rh=-14:bh=14:enable='%s',noise=alls=35:allf=t:enable='%s'[v]" % (win, win),
    "shake": "[0:v]split[a][b];[b]crop=iw-48:ih-48:24+22*sin(t*83):24+22*cos(t*97),scale=%d:%d[s];[a][s]overlay=enable='%s'[v]" % (w, h, win),
    "framed": "[0:v]split[a][b];[a]scale=%d:%d,boxblur=24,eq=brightness=-0.15[bg];[b]scale=%d:%d[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2[v]"
              % (w, h, int(w * 0.8) // 2 * 2, int(h * 0.8) // 2 * 2),
    "tiles": "[0:v]scale=%d:%d,split=4[a][b][c][d];[a][b]hstack[t];[c][d]hstack[u];[t][u]vstack[v]" % (w // 2, h // 2),
    "creep": "[0:v]scale=%d:%d,zoompan=z='1+0.25*on/%d':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=%dx%d:fps=%f[v]"
             % (w * 2, h * 2, max(1, int(dur * fps)), w, h, fps),
}
if a.effect == "zoom-through":
    if not a.other:
        p.error("zoom-through needs --with second.mp4")
    inputs += ["-i", a.other]
    norm = "scale=%d:%d,fps=%f,setsar=1,format=yuv420p,settb=AVTB" % (w, h, fps)
    first = int(max(0, dur - 0.6) * fps)
    push = "scale=%d:%d,zoompan=z='1+2.2*pow(max(0,on-%d)/%f,2)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=%dx%d:fps=%f" % (
        w * 2, h * 2, first, 0.6 * fps, w, h, fps)
    tmp = os.path.join(tempfile.mkdtemp(), "push.mp4")  # a first pass keeps memory use low
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.src, "-vf", push, "-an", "-c:v", "libx264", "-crf", "14",
                    "-pix_fmt", "yuv420p", tmp], check=True)
    inputs = ["-i", tmp, "-i", a.other]
    graph = "[0:v]%s[x];[1:v]%s[y];[x][y]xfade=transition=fade:duration=0.35:offset=%f[v]" % (norm, norm, max(0, dur - 0.35))
    audio = []  # the transition is picture only; add sound afterwards
else:
    graph = chains[a.effect]
    audio = ["-map", "0:a?", "-c:a", "copy"]
subprocess.run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", graph, "-map", "[v]"] + audio +
               ["-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", a.out], check=True)
print(a.out)
