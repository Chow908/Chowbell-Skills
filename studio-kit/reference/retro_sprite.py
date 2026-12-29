#!/usr/bin/env python3
"""Retro sprite maker: turn any concept image into a small, palette-limited game sprite in seconds.
Python 3.8+, needs Pillow (pip install pillow). MIT License, Copyright (c) 2026 Chowbell Games.

    python retro_sprite.py input.png [--size 48] [--colors 8] [--out out.png] [--sheet] [--scale 8]
    python retro_sprite.py folder/ --size 48                 (every PNG or JPG in a folder)

What it does, in order:
  1. Finds the plain background (the colour of the image corners) and makes it transparent.
  2. Crops tight around the subject and shrinks it to fit `size` pixels.
  3. Maps every pixel to the nearest colour of the 32-colour master palette, then keeps only the `colors` most used.
  4. Adds a one-pixel dark outline so the sprite reads on any floor.
  5. Optionally writes a 2-frame bob sheet (the sprite shifted one pixel) so a creature feels alive with no animation work,
     and an enlarged preview with crisp pixels.
The master palette is the game's whole colour budget: every asset uses a few of these 32 colours, so the world looks like one game."""
import argparse, collections, os, sys
from PIL import Image

PALETTE = ["#0d0a17", "#1a1230", "#251d42", "#352b58", "#4a3d78", "#6a5ca8", "#9b8fd0", "#cfc8f0",   # shadow indigo to pale violet
           "#0b2a4a", "#134a7c", "#1f78b8", "#3aa0ff", "#7ac8ff", "#bfe6ff",                           # the Gloom: blue mist
           "#0f3b3a", "#1c6f66", "#2fe0c8", "#8ff0dc",                                                  # spore teal
           "#4a1a0f", "#8a2f12", "#ff7a3a", "#ffb070",                                                  # ember and hearth
           "#6b4a1a", "#c4924a", "#e4b56a", "#f4efe6",                                                  # antique gold and bone
           "#5a1f50", "#a03a8c", "#ff4fa8",                                                             # magic pink
           "#1f3a2a", "#3f7a4a", "#8fd36a"]                                                             # moss green
OUTLINE = "#0d0a17"


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


PAL_RGB = [hex_rgb(h) for h in PALETTE]


def nearest(rgb, pal):
    best, bd = pal[0], 10 ** 9
    for p in pal:
        d = (rgb[0] - p[0]) ** 2 + (rgb[1] - p[1]) ** 2 + (rgb[2] - p[2]) ** 2
        if d < bd:
            best, bd = p, d
    return best


def background_mask(img, tol=46):
    """True where a pixel belongs to the plain background: similar to the corner colour AND connected to the image border."""
    small = img.convert("RGB").resize((96, 96), Image.BILINEAR)
    px = small.load()
    corners = [px[0, 0], px[95, 0], px[0, 95], px[95, 95], px[1, 1], px[94, 1], px[1, 94], px[94, 94]]
    bg = tuple(sorted(c[i] for c in corners)[len(corners) // 2] for i in range(3))
    def close(c):
        return sum((c[i] - bg[i]) ** 2 for i in range(3)) <= tol * tol * 3
    seen = [[False] * 96 for _ in range(96)]
    q = collections.deque()
    for i in range(96):
        for x, y in ((i, 0), (i, 95), (0, i), (95, i)):
            if not seen[y][x] and close(px[x, y]):
                seen[y][x] = True
                q.append((x, y))
    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < 96 and 0 <= ny < 96 and not seen[ny][nx] and close(px[nx, ny]):
                seen[ny][nx] = True
                q.append((nx, ny))
    return seen  # 96x96 grid


def to_sprite(path_or_img, size=48, colors=8, outline=True):
    img = Image.open(path_or_img).convert("RGB") if not isinstance(path_or_img, Image.Image) else path_or_img.convert("RGB")
    grid = background_mask(img)
    # bounding box of the subject on the 96 grid, scaled to the original image
    xs = [x for y in range(96) for x in range(96) if not grid[y][x]]
    ys = [y for y in range(96) for x in range(96) if not grid[y][x]]
    if not xs:
        raise ValueError("no subject found (the whole image looks like background)")
    W, H = img.size
    x0, x1, y0, y1 = min(xs) / 96 * W, (max(xs) + 1) / 96 * W, min(ys) / 96 * H, (max(ys) + 1) / 96 * H
    pad = 0.02 * max(W, H)
    box = (max(0, int(x0 - pad)), max(0, int(y0 - pad)), min(W, int(x1 + pad)), min(H, int(y1 + pad)))
    crop = img.crop(box)
    mask_big = Image.new("L", (96, 96))
    mp = mask_big.load()
    for y in range(96):
        for x in range(96):
            mp[x, y] = 0 if grid[y][x] else 255
    mask_big = mask_big.resize((W, H), Image.BILINEAR).crop(box)
    inner = size - (2 if outline else 0)
    cw, ch = crop.size
    scale = inner / max(cw, ch)
    tw, th = max(1, round(cw * scale)), max(1, round(ch * scale))
    small = crop.resize((tw, th), Image.LANCZOS)
    msmall = mask_big.resize((tw, th), Image.BILINEAR).point(lambda v: 255 if v > 127 else 0)
    # map to the master palette, then keep only the most used colours
    sp, mp2 = small.load(), msmall.load()
    mapped = {}
    counts = collections.Counter()
    for y in range(th):
        for x in range(tw):
            if mp2[x, y]:
                c = nearest(sp[x, y], PAL_RGB)
                mapped[(x, y)] = c
                counts[c] += 1
    keep = [c for c, _ in counts.most_common(colors)]
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    op = out.load()
    ox, oy = (size - tw) // 2, size - th - (1 if outline else 0)
    for (x, y), c in mapped.items():
        op[ox + x, oy + y] = nearest(c, keep) + (255,)
    if outline:
        o = hex_rgb(OUTLINE) + (255,)
        solid = {(x, y) for y in range(size) for x in range(size) if op[x, y][3]}
        for (x, y) in solid:
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= nx < size and 0 <= ny < size and (nx, ny) not in solid:
                    op[nx, ny] = o
    return out


def bob_sheet(sprite, frames=2):
    w, h = sprite.size
    sheet = Image.new("RGBA", (w * frames, h), (0, 0, 0, 0))
    for i in range(frames):
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        frame.paste(sprite, (0, -1 if i % 2 else 0), sprite)
        sheet.paste(frame, (i * w, 0))
    return sheet


def enlarge(img, scale):
    return img.resize((img.width * scale, img.height * scale), Image.NEAREST)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--size", type=int, default=48)
    ap.add_argument("--colors", type=int, default=8)
    ap.add_argument("--out", default=None)
    ap.add_argument("--sheet", action="store_true", help="also write a 2-frame bob sheet")
    ap.add_argument("--scale", type=int, default=0, help="also write an enlarged preview at this integer scale")
    ap.add_argument("--no-outline", action="store_true")
    a = ap.parse_args()
    files = [os.path.join(a.input, f) for f in sorted(os.listdir(a.input)) if f.lower().endswith((".png", ".jpg", ".jpeg"))] if os.path.isdir(a.input) else [a.input]
    for f in files:
        base = os.path.splitext(f)[0]
        sp = to_sprite(f, a.size, a.colors, not a.no_outline)
        out = a.out if (a.out and len(files) == 1) else base + "_sprite.png"
        sp.save(out)
        msg = [out]
        if a.sheet:
            bob_sheet(sp).save(base + "_sheet.png")
            msg.append(base + "_sheet.png")
        if a.scale:
            enlarge(sp, a.scale).save(base + "_preview.png")
            msg.append(base + "_preview.png")
        print("wrote", ", ".join(msg), "|", len({p for p in sp.getdata() if p[3]}), "colours")


if __name__ == "__main__":
    main()
