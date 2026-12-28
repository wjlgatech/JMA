"""Make every JMA logo, avatar and banner from ONE master file: brand/jma01-logo.png.

Run: uv run --with pillow python scripts/make_brand.py
Each outlet crops differently (round avatars, banners with a "safe area" that every screen shows), so each file is
made for its outlet's published size. Change the master, re-run, and every outlet's file follows.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

B = Path(__file__).resolve().parent.parent / "brand"
IV, INK, OR, MUTED = (250, 249, 245), (20, 20, 19), (217, 119, 87), (94, 93, 89)
AV, CJ = "/System/Library/Fonts/Avenir Next.ttc", "/System/Library/Fonts/Hiragino Sans GB.ttc"

src = Image.open(B / "jma01-logo.png").convert("RGB")
# transparent background: alpha from the distance to white, with a soft edge
px, W = src.load(), src.size[0]
a = Image.new("L", src.size)
ap = a.load()
for y in range(src.size[1]):
    for x in range(W):
        d = 255 - min(px[x, y])
        ap[x, y] = 0 if d < 12 else (255 if d > 60 else int((d - 12) * 255 / 48))
rgba = src.copy(); rgba.putalpha(a)
x0, y0, x1, y1 = a.point(lambda v: 255 if v > 40 else 0).getbbox()
pad = int(0.04 * W)
logo = rgba.crop((x0 - pad, y0 - pad, x1 + pad, y1 + pad))
logo.save(B / "jma01-logo-transparent.png")


def square(n):  # white square, content 86%: survives a round crop (YouTube, WhatsApp, X, Facebook avatars)
    c = Image.new("RGB", (n, n), (255, 255, 255)); t = logo.copy(); s = int(n * 0.86)
    t.thumbnail((s, s), Image.LANCZOS); c.paste(t, ((n - t.width) // 2, (n - t.height) // 2), t); return c


for n in (800, 512, 192, 180, 32):
    square(n).save(B / f"jma01-avatar-{n}.png")


def banner(w, h, safe, name):  # everything inside the centred safe box, so phones, TVs and desktops all show it
    im = Image.new("RGB", (w, h), IV); d = ImageDraw.Draw(im)
    sw, sh = safe; bx, by = (w - sw) // 2, (h - sh) // 2
    l = logo.copy(); l.thumbnail((int(sh * 0.92),) * 2, Image.LANCZOS)
    im.paste(l, (bx, by + (sh - l.height) // 2), l)
    tx = bx + l.width + int(sh * 0.12); tw = bx + sw - tx; s1 = int(sh * 0.20)
    spec = [("Joyful Martial Arts", AV, 0, s1, INK), ("歡樂武道", CJ, 1, int(s1 * 0.85), OR),
            ("Calm before force. Open source, free to join.", AV, 5, int(s1 * 0.42), MUTED),
            ("先静后力。开源武学，免费加入。", CJ, 0, int(s1 * 0.40), MUTED)]
    sc = 1.0
    while any(d.textlength(t, font=ImageFont.truetype(p, int(s * sc), index=i)) > tw for t, p, i, s, _ in spec): sc -= 0.04
    ls = [(t, ImageFont.truetype(p, int(s * sc), index=i), c) for t, p, i, s, c in spec]
    hs = [d.textbbox((0, 0), t, font=f)[3] for t, f, _ in ls]; gap = int(sh * 0.05)
    y = by + (sh - sum(hs) - gap * 3) // 2
    for (t, f, c), hh in zip(ls, hs): d.text((tx, y), t, font=f, fill=c); y += hh + gap
    im.save(B / name)


banner(2560, 1440, (1546, 423), "banner-youtube-2560x1440.png")      # YouTube: safe area 1546×423
banner(1500, 500, (1200, 330), "header-x-1500x500.png")              # X profile header
banner(1640, 856, (1300, 420), "cover-facebook-group-1640x856.png")  # Facebook group cover
banner(1280, 640, (1100, 420), "social-preview-github-1280x640.png") # GitHub repo social preview
banner(1200, 630, (1040, 400), "og-1200x630.png")                    # link previews (Open Graph)
print("brand/ rebuilt from jma01-logo.png")
