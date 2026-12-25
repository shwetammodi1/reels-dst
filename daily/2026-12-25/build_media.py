"""Build media for 2026-12-25 (Friday).
DS Technoverse flyer (1080x1080): AERMOD Air Dispersion Modelling, angle c (How it works).
(CORSIA Ep 22 reel was built on 2026-12-24 and is reused: daily/2026-12-24/corsia_ep22_programme_scope.mp4)
Usage: python3 build_media.py <out_dir>
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(FD + {"r": "Inter-Regular.otf", "s": "Inter-SemiBold.otf", "b": "Inter-Bold.otf", "x": "Inter-ExtraBold.otf"}[w], s)
TEAL, SKY, MINT, WHITE, NAVY = (20, 184, 166), (56, 189, 248), (45, 212, 191), (255, 255, 255), (15, 23, 42)

def grad(w, h, top, bot):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / (h - 1); d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return im

def stack(d, x, y):
    # chimney with a widening plume of dots (dispersion icon)
    d.rectangle([x, y + 40, x + 34, y + 160], fill=MINT)
    for i in range(7):
        r = 8 + i * 4; cx = x + 17 + i * 26; cy = y + 30 - i * 6
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=SKY, width=5)

def flyer(out):
    w = h = 1080
    im = grad(w, h, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    stack(d, 800, 70)
    d.text((70, 70), "DS TECHNOVERSE", font=F("x", 46), fill=MINT)
    d.text((70, 132), "Air Quality & AERMOD Modelling", font=F("s", 34), fill=(219, 234, 254))
    y = 240
    for ln in ["How AERMOD air", "dispersion modelling works"]:
        f = F("x", 72 if ln.startswith("How") else 62); assert d.textlength(ln, font=f) < 940, ln
        d.text((70, y), ln, font=f, fill=WHITE); y += 86
    y += 40
    pts = ["Collect source and emission data", "Prepare site weather and terrain", "Run AERMOD, map the results"]
    for i, p in enumerate(pts, 1):
        d.rounded_rectangle([70, y, w - 70, y + 110], radius=22, fill=(30, 52, 104))
        d.ellipse([92, y + 25, 152, y + 85], fill=TEAL)
        s = str(i); f = F("x", 36); d.text((122 - d.textlength(s, font=f)/2, y + 33), s, font=f, fill=WHITE)
        f = F("s", 40); assert d.textlength(p, font=f) < w - 70 - 200, p
        d.text((180, y + 31), p, font=f, fill=WHITE); y += 128
    d.rectangle([0, h - 140, w, h], fill=TEAL)
    d.text((70, h - 120), "dstechnoverse.com", font=F("b", 42), fill=NAVY)
    d.text((70, h - 64), "Call / WhatsApp +91 80857 78977  |  Indore, MP", font=F("s", 34), fill=NAVY)
    im.save(out)

flyer(os.path.join(OUT, "ds_flyer_aermod_how_it_works.png"))
