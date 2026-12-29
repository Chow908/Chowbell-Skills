"""Tests for retro_sprite.py. Run: python test_retro_sprite.py [folder_of_real_concept_images]"""
import os, sys, time
from PIL import Image, ImageDraw
import retro_sprite as R

fails = []


def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + ("  " + extra if extra else ""))
    if not cond:
        fails.append(name)


# a synthetic subject on a plain dark background: a gradient blob with an eye
def synth(w=400, h=500, bg=(18, 14, 30)):
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    for i in range(60):
        c = (60 + i * 3, 120 + i, 200 - i * 2)
        d.ellipse([w * 0.2 + i, h * 0.15 + i * 1.2, w * 0.8 - i, h * 0.9 - i * 1.2], fill=c)
    d.ellipse([w * 0.4, h * 0.35, w * 0.5, h * 0.45], fill=(250, 240, 200))
    return im


pal = set(R.PAL_RGB)
check("master palette has 32 distinct colours", len(R.PAL_RGB) == 32 and len(pal) == 32)
sp = R.to_sprite(synth(), size=48, colors=8)
cols = {p[:3] for p in sp.getdata() if p[3]}
check("sprite fits the requested size", sp.size == (48, 48))
check("every colour comes from the master palette", cols <= pal, str(len(cols)) + " colours")
check("at most 8 colours plus the outline", len(cols) <= 9)
check("the corners are transparent (background removed)", all(sp.getpixel(p)[3] == 0 for p in [(0, 0), (47, 0), (0, 47), (47, 47)]))
check("the subject has real pixels", sum(1 for p in sp.getdata() if p[3]) > 200)
check("it has a one-pixel outline in the outline colour", R.hex_rgb(R.OUTLINE) in cols)
check("no semi-transparent pixels (crisp edges)", all(p[3] in (0, 255) for p in sp.getdata()))
check("deterministic: same input gives the identical sprite", list(R.to_sprite(synth(), 48, 8).getdata()) == list(sp.getdata()))
check("it also works on non-square images and other sizes", R.to_sprite(synth(640, 300), 32, 6).size == (32, 32) and R.to_sprite(synth(200, 700), 64, 12).size == (64, 64))
check("fewer colours really means fewer colours", len({p[:3] for p in R.to_sprite(synth(), 48, 4).getdata() if p[3]}) <= 5)
sh = R.bob_sheet(sp)
check("the bob sheet has two frames of the same size", sh.size == (96, 48))
check("the enlarged preview keeps crisp pixels (nearest-neighbour)", len({p for p in R.enlarge(sp, 6).getdata()}) == len({p for p in sp.getdata()}))
try:
    R.to_sprite(Image.new("RGB", (100, 100), (30, 30, 30)))
    check("a blank image is refused with a clear error", False)
except ValueError:
    check("a blank image is refused with a clear error", True)

if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]):
    t0 = time.time()
    files = [f for f in sorted(os.listdir(sys.argv[1])) if f.lower().endswith(".png") and "_sprite" not in f and "_sheet" not in f and "_preview" not in f]
    ok = 0
    for f in files:
        try:
            s = R.to_sprite(os.path.join(sys.argv[1], f), 48, 8)
            c = {p[:3] for p in s.getdata() if p[3]}
            if c <= pal and len(c) <= 9 and sum(1 for p in s.getdata() if p[3]) > 100:
                ok += 1
            else:
                print("   weak result:", f, len(c), "colours,", sum(1 for p in s.getdata() if p[3]), "pixels")
        except Exception as e:
            print("   failed:", f, e)
    check("every real concept image converts into a valid sprite (%d images)" % len(files), ok == len(files), "%d/%d in %.1fs" % (ok, len(files), time.time() - t0))
print("FAILED: %s" % fails if fails else "ALL PASSED")
sys.exit(1 if fails else 0)
