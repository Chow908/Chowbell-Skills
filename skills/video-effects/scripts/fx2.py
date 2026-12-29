#!/usr/bin/env python3
"""fx2.py EFFECT in.mp4 out.mp4 [--text T] [--matte matte.png] [--at s]. Needs ffmpeg and Pillow. Picture only is changed; audio is copied."""
import argparse, math, os, random, shutil, subprocess, tempfile
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

NAMES = ["clone", "cube-spin", "depth-cards", "frame-break", "grid-dive", "pop-out", "infinite-zoom", "glass", "magnifier",
         "phone-fan", "portal", "pull-back", "ribbon", "screen-in-screen", "shatter", "tunnel", "title-orbit", "vertigo"]
p = argparse.ArgumentParser()
p.add_argument("effect", choices=NAMES)
p.add_argument("src")
p.add_argument("out")
p.add_argument("--text", default="YOUR TITLE")
p.add_argument("--matte", help="white where the subject is, same shape as the video (needed by clone and pop-out)")
p.add_argument("--at", type=float, default=1.0)
a = p.parse_args()
if a.effect in ("clone", "pop-out") and not a.matte:
    p.error(a.effect + " needs --matte")

tmp = tempfile.mkdtemp()
subprocess.run(["ffmpeg", "-v", "error", "-i", a.src, "-vf", "fps=30,scale=960:-2", os.path.join(tmp, "i%05d.png")], check=True)
files = sorted(f for f in os.listdir(tmp) if f.startswith("i"))
W, H = Image.open(os.path.join(tmp, files[0])).size
matte = Image.open(a.matte).convert("L").resize((W, H)) if a.matte else None


def font(size):
    for n in ("arialbd.ttf", "Arial Bold.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def zoom(im, z, cx=0.5, cy=0.5):
    w, h = W / z, H / z
    x, y = (W - w) * cx, (H - h) * cy
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))


def paste(base, im, scale, cx, cy, angle=0.0, border=0):
    s = im.resize((max(2, int(W * scale)), max(2, int(H * scale))), Image.BICUBIC).convert("RGBA")
    if border:
        ImageDraw.Draw(s).rectangle((0, 0, s.width - 1, s.height - 1), outline=(255, 255, 255, 255), width=border)
    if angle:
        s = s.rotate(angle, expand=True, resample=Image.BICUBIC)
    base.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)


def dim(im, k=0.35, blur=12):
    return ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(blur))).enhance(k)


def render(im, t, n, i):
    u = ease((t - a.at) / 1.5)
    e = a.effect
    if e == "clone":
        o = im.copy()
        cut = im.copy().convert("RGBA")
        cut.putalpha(matte)
        for k, dx in enumerate((-0.3, 0.3)):
            if t > a.at + k * 0.4:
                o.paste(cut, (int(W * dx), 0), cut)
        o.paste(cut, (0, 0), cut)
        return o
    if e == "pop-out":
        o = dim(im, 0.4, 4)
        paste(o, im, 0.78, W / 2, H / 2, border=4)
        cut = im.copy().convert("RGBA")
        cut.putalpha(matte)
        big = cut.resize((int(W * (1 + 0.08 * u)), int(H * (1 + 0.08 * u))))
        o.paste(big, ((W - big.width) // 2, H - big.height), big)
        return o
    if e == "cube-spin":
        o = Image.new("RGB", (W, H), (8, 8, 12))
        ang = u * math.pi / 2
        for face, wid, left in ((im, math.cos(ang), True), (ImageEnhance.Color(im).enhance(0.2), math.sin(ang), False)):
            w = int(W * wid)
            if w > 1:
                s = ImageEnhance.Brightness(face.resize((w, H))).enhance(0.45 + 0.55 * wid)
                o.paste(s, (0 if left else W - w, 0))
        return o
    if e == "depth-cards":
        o = dim(im)
        for k, (sc, off) in enumerate(((0.55, -0.2), (0.65, 0.0), (0.75, 0.2))):
            paste(o, im, sc, W / 2 + off * W * u, H / 2 + (k - 1) * 40 * u, border=3)
        return o
    if e == "frame-break":
        o = Image.new("RGB", (W, H), (10, 10, 14))
        paste(o, im, 0.7, W / 2, H / 2, border=6)
        return Image.blend(o, zoom(im, 1.0), ease((t - a.at - 0.5) / 0.6))
    if e == "grid-dive":
        tile = im.resize((W // 3, H // 3))
        g = Image.new("RGB", (W // 3 * 3, H // 3 * 3))
        for x in range(3):
            for y in range(3):
                g.paste(tile, (x * tile.width, y * tile.height))
        return zoom(g.resize((W, H)), 1 + 2 * u)
    if e == "infinite-zoom":
        cyc = (t / 2.0) % 1.0
        o = zoom(im, 3 ** cyc)
        s = 3 ** cyc / 3
        for k in range(3):
            if s * 3 ** -k > 0.02:
                paste(o, im, s * 3 ** -k, W / 2, H / 2, border=2)
        return o
    if e in ("glass", "magnifier"):
        cx, cy, r = W * (0.3 + 0.4 * ease(t / max(1, n / 30))), H * 0.5, H // 4
        box = (int(cx - r), int(cy - r), int(cx + r), int(cy + r))
        part = im.crop(box)
        if e == "magnifier":
            part = part.resize((r * 4, r * 4), Image.BICUBIC).crop((r, r, 3 * r, 3 * r))
        else:
            part = ImageEnhance.Brightness(part.filter(ImageFilter.GaussianBlur(9))).enhance(1.25)
        m = Image.new("L", part.size, 0)
        ImageDraw.Draw(m).ellipse((0, 0, part.width - 1, part.height - 1), fill=255)
        o = im.copy()
        o.paste(part, box[:2], m)
        ImageDraw.Draw(o).ellipse(box, outline=(255, 255, 255), width=5)
        return o
    if e == "phone-fan":
        o = dim(im)
        pw, ph = int(H * 0.42), int(H * 0.8)
        crop = im.crop(((W - H * 9 // 16) // 2, 0, (W + H * 9 // 16) // 2, H)).resize((pw, ph)).convert("RGBA")
        ImageDraw.Draw(crop).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=24, outline=(20, 20, 24, 255), width=10)
        for k in (-1, 1, 0):
            s = crop.rotate(-14 * k * u, expand=True, resample=Image.BICUBIC)
            o.paste(s, (int(W / 2 + k * pw * 0.95 * u - s.width / 2), int(H / 2 + abs(k) * 20 * u - s.height / 2)), s)
        return o
    if e == "portal":
        o = dim(im, 0.25)
        r = int(u * math.hypot(W, H) / 2)
        m = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(m)
        d.ellipse((W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r), fill=255)
        o.paste(zoom(im, 1.3 - 0.3 * u), (0, 0), m)
        ImageDraw.Draw(o).ellipse((W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r), outline=(150, 110, 255), width=8)
        return o
    if e == "pull-back":
        o = dim(im)
        paste(o, im, 1.0 - 0.65 * u, W / 2, H / 2, border=int(8 * u))
        return o
    if e == "ribbon":
        o = im.copy()
        band = Image.new("RGBA", (W * 3, H // 8), (150, 90, 255, 235))
        d = ImageDraw.Draw(band)
        step = int(d.textlength(a.text + "   ", font=font(H // 14))) or 100
        for x in range(-int(t * 160) % step - step, W * 3, step):
            d.text((x, H // 16), a.text, font=font(H // 14), fill=(255, 255, 255, 255), anchor="lm")
        r = band.rotate(9, expand=True, resample=Image.BICUBIC)
        o.paste(r, ((W - r.width) // 2, int(H * 0.78 - r.height / 2)), r)
        return o
    if e == "screen-in-screen":
        o = im.copy()
        paste(o, zoom(im, 2.0), 0.32, W * (1.2 - 0.38 * u), H * 0.76, border=4)
        return o
    if e == "shatter":
        k = max(0.0, t - a.at)
        if k == 0:
            return im
        o = Image.new("RGB", (W, H), (0, 0, 0))
        rnd = random.Random(7)
        cw, ch = W // 8, H // 6
        for x in range(9):
            for y in range(7):
                vx, vy, spin = rnd.uniform(-220, 220), rnd.uniform(-200, 80), rnd.uniform(-160, 160)
                piece = im.crop((x * cw, y * ch, (x + 1) * cw, (y + 1) * ch)).convert("RGBA").rotate(spin * k, expand=True)
                o.paste(piece, (int(x * cw + vx * k), int(y * ch + vy * k + 420 * k * k)), piece)
        return o
    if e == "tunnel":
        o = dim(im)
        phase = (t * 0.8) % 1.0
        for k in range(8):  # largest first, so smaller frames sit inside
            s = 1.6 * 0.72 ** (k - phase)
            paste(o, im, s, W / 2, H / 2, angle=(k - phase) * 4, border=3)
        return o
    if e == "title-orbit":
        o = ImageEnhance.Brightness(im).enhance(0.65)
        d = ImageDraw.Draw(o)
        for j, c in enumerate(a.text):
            th = math.pi / 2 + (len(a.text) / 2 - j) * 0.13 + (t - 1.2) * 1.2
            depth = math.sin(th)
            d.text((W / 2 + math.cos(th) * W * 0.34, H / 2 + depth * H * 0.12), c, font=font(int(H / 10 * (1 + 0.35 * depth))),
                   fill=(255, 255, 255) if depth > 0 else (150, 150, 170), anchor="mm")
        return o
    if e == "vertigo":
        z = 1 + 0.5 * ease(t / max(1, n / 30))
        mid = zoom(im, z)
        m = Image.new("L", (W, H), 0)
        ImageDraw.Draw(m).ellipse((W * 0.3, H * 0.2, W * 0.7, H * 0.8), fill=255)
        o = zoom(im, 1.5 / z)
        o.paste(mid, (0, 0), m.filter(ImageFilter.GaussianBlur(60)))
        return o
    raise SystemExit("unknown effect")


n = len(files)
for i, f in enumerate(files):
    render(Image.open(os.path.join(tmp, f)).convert("RGB"), i / 30, n, i).convert("RGB").save(os.path.join(tmp, "o%05d.png" % (i + 1)))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(tmp, "o%05d.png"), "-i", a.src, "-map", "0:v",
                "-map", "1:a?", "-shortest", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", a.out], check=True)
shutil.rmtree(tmp, ignore_errors=True)
print(a.out)
