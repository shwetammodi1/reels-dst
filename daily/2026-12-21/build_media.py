"""Build media for 2026-12-21 (Monday).
1) DS Technoverse flyer (1080x1080): Shelf-Life & Stability Studies, angle: who needs it.
2) CORSIA Learning Series Ep 19 reel (1080x1920, no audio): Carbon market glossary.
Usage: python3 build_media.py <out_dir> <tmp_frames_dir>
"""
import math, os, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
TMP = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(FD + {"r": "Inter-Regular.otf", "s": "Inter-SemiBold.otf", "b": "Inter-Bold.otf", "x": "Inter-ExtraBold.otf"}[w], s)

W, H, FPS = 1080, 1920, 30
TEAL, SKY, LEAF, WHITE, GREY = (20, 184, 166), (56, 189, 248), (74, 222, 128), (255, 255, 255), (203, 213, 225)
NAVY, MINT, BLUE = (15, 23, 42), (45, 212, 191), (37, 99, 235)

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def grad(w, h, top, bot):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return im

def text_block(d, lines, y, fnt, col=WHITE, gap=18):
    for ln in lines:
        tw = d.textlength(ln, font=fnt); assert tw < 980, (ln, tw)
        d.text(((W - tw)/2, y), ln, font=fnt, fill=col)
        y += fnt.size + gap
    return y

def badge(d, ch, cy, col):
    d.ellipse([W/2 - 110, cy - 110, W/2 + 110, cy + 110], fill=col, outline=WHITE, width=6)
    f = F("x", 130); tw = d.textlength(ch, font=f)
    d.text((W/2 - tw/2, cy - 82), ch, font=f, fill=WHITE)

def plane(d, cx, cy, s, col):
    d.polygon([(cx - 1.2*s, cy), (cx + 1.3*s, cy - 0.12*s), (cx + 1.5*s, cy), (cx + 1.3*s, cy + 0.12*s)], fill=col)
    d.polygon([(cx - 0.1*s, cy), (cx + 0.4*s, cy), (cx - 0.5*s, cy - 0.9*s), (cx - 0.75*s, cy - 0.9*s)], fill=col)
    d.polygon([(cx - 0.1*s, cy), (cx + 0.4*s, cy), (cx - 0.5*s, cy + 0.9*s), (cx - 0.75*s, cy + 0.9*s)], fill=col)
    d.polygon([(cx - 1.1*s, cy), (cx - 0.9*s, cy), (cx - 1.3*s, cy - 0.45*s), (cx - 1.45*s, cy - 0.45*s)], fill=col)

def globe(d, cx, cy, r, col):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=8)
    d.ellipse([cx - r*0.45, cy - r, cx + r*0.45, cy + r], outline=col, width=5)
    d.line([cx - r, cy, cx + r, cy], fill=col, width=5)
    for k in (-0.5, 0.5):
        yy = cy + k*r; hw = r*math.sqrt(1 - k*k)
        d.line([cx - hw, yy, cx + hw, yy], fill=col, width=4)

def render(scenes, draw, out, bgcol):
    shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
    n = 0
    for dur, kind, p, animated in scenes:
        frames = int(dur * FPS); cache = None
        for i in range(frames):
            t = i / FPS
            if animated or cache is None:
                cache = draw(kind, p, t)
            fade = min(1, t / 0.5, (dur - t) / 0.4)
            fr = Image.blend(Image.new("RGB", (W, H), bgcol), cache, max(0, fade)) if fade < 1 else cache
            fr.save(os.path.join(TMP, f"f{n:05d}.png")); n += 1
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-i", os.path.join(TMP, "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", out], check=True)
    shutil.rmtree(TMP, ignore_errors=True)

def drop(d, cx, cy, s, col=LEAF):
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=col)
    d.polygon([(cx - 0.9*s, cy - 0.43*s), (cx, cy - 2.1*s), (cx + 0.9*s, cy - 0.43*s)], fill=col)
    d.arc([cx - 0.65*s, cy - 0.65*s, cx + 0.65*s, cy + 0.65*s], 100, 170, fill=WHITE, width=max(4, int(s*0.12)))

def ctext(d, cx, y, s, f, col=WHITE):
    d.text((cx - d.textlength(s, font=f)/2, y), s, font=f, fill=col)

def ease(t, t0, dur=0.6):
    k = max(0, min(1, (t - t0)/dur)); return 1 - (1 - k)**3


PANEL, PANEL2 = (13, 110, 120), (30, 58, 110)
SLATE = (100, 116, 139)

def rows(d, t, items, y0, step, panel, size=50, h=140, delay=0.6):
    """Numbered rows that slide in one after another."""
    for i, (a, c) in enumerate(items):
        k = ease(t, 0.3 + i*delay)
        if k <= 0.02: continue
        yy = y0 + i*step; dx = int((1 - k)*W); f = F("s", size)
        assert d.textlength(a, font=f) < 745, (a, d.textlength(a, font=f))
        d.rounded_rectangle([80 + dx, yy, W - 80 + dx, yy + h], radius=36, fill=panel)
        cy = yy + h/2
        d.ellipse([112 + dx, cy - 38, 188 + dx, cy + 38], fill=c)
        ctext(d, 150 + dx, cy - 30, str(i + 1), F("x", 50), NAVY)
        d.text((218 + dx, cy - size*0.62), a, font=f, fill=WHITE)


# ---------------- 1. DS Technoverse flyer ----------------
def ds_flyer(out):
    S = 1080
    im = grad(S, S, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    d.text((80, 70), "DS TECHNOVERSE", font=F("x", 50), fill=MINT)
    d.text((80, 135), "Shelf-life & stability studies", font=F("s", 34), fill=(219, 234, 254))
    cx, cy = 915, 150   # jar + clock
    d.rounded_rectangle([cx - 60, cy - 50, cx + 60, cy + 110], radius=24, fill=(219, 234, 254))
    d.rounded_rectangle([cx - 68, cy - 80, cx + 68, cy - 46], radius=10, fill=MINT)
    d.rounded_rectangle([cx - 44, cy + 5, cx + 44, cy + 70], radius=10, fill=TEAL)
    d.ellipse([cx + 20, cy + 40, cx + 110, cy + 130], fill=WHITE, outline=NAVY, width=6)
    d.line([cx + 65, cy + 85, cx + 65, cy + 58], fill=NAVY, width=6); d.line([cx + 65, cy + 85, cx + 88, cy + 92], fill=NAVY, width=6)
    y = 290
    for ln in ["Who needs a", "shelf-life study?"]:
        assert d.textlength(ln, font=F("x", 88)) < 940, ln
        d.text((80, y), ln, font=F("x", 88), fill=WHITE); y += 104
    y += 50
    for b in ["Food and beverage brands", "FMCG and packaged products",
              "Cosmetics and personal care", "Pharma and nutraceuticals"]:
        f = F("s", 44); assert d.textlength(b, font=f) < 880, b
        d.ellipse([90, y + 10, 126, y + 46], fill=MINT)
        d.text((150, y), b, font=f, fill=WHITE); y += 86
    d.rounded_rectangle([60, 900, S - 60, 1030], radius=30, fill=TEAL)
    ctext(d, S/2, 914, "dstechnoverse.com  |  +91 80857 78977", F("b", 44))
    ctext(d, S/2, 972, "Indore, Madhya Pradesh", F("s", 36))
    im.save(out)

# ---------------- 2. CORSIA Ep 19 reel ----------------
EP = "Ep 19"
AMBER = (251, 191, 36)
TERMS = {
 "co2e": ("CO2e", SKY, ["Carbon dioxide equivalent.", "Other greenhouse gases", "are converted to the CO2", "amount with the same", "warming effect."]),
 "vintage": ("Vintage", LEAF, ["The year linked to a credit:", "when the reduction or", "removal happened, or", "when it was issued.", "Check which one is meant."]),
 "registry": ("Registry", SKY, ["The system that records", "projects and tracks every", "credit: issued, moved,", "and finally retired."]),
 "retire": ("Retirement", LEAF, ["Permanently taking a credit", "out of use in the registry,", "so it is claimed once", "and never sold again."]),
 "offset": ("Offset", SKY, ["Compensating for your own", "emissions by retiring an", "equal amount of credits.", "1 credit = 1 tonne CO2e."]),
}
C_SCENES = [(4.5, "hook", None, True)] + [(5.0, k, None, True) for k in TERMS] + \
           [(6.5, "rva", None, True), (4.0, "take", None, False), (5.0, "end", None, False)]

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        k = ease(t, 0.1, 0.9)
        for i, a in enumerate(["CO2e", "Vintage", "Registry", "Retire"]):
            cx = 240 + (i % 2)*600; cy = 450 + (i//2)*230
            dx = int((1 - k)*(-500 if i % 2 == 0 else 500))
            d.rounded_rectangle([cx - 210 + dx, cy - 80, cx + 210 + dx, cy + 80], radius=40, fill=[SKY, LEAF, LEAF, SKY][i])
            ctext(d, cx + dx, cy - 38, a, F("x", 62), NAVY)
        y = text_block(d, ["Carbon market", "jargon, decoded"], 1000, F("x", 100), gap=24)
        text_block(d, ["6 terms in 40 seconds"], y + 60, F("s", 62), col=LEAF)
    elif kind in TERMS:
        name, col, lines = TERMS[kind]
        idx = list(TERMS).index(kind) + 1
        ctext(d, W/2, 300, f"Term {idx} of 6", F("s", 50), GREY)
        k = ease(t, 0.1, 0.7)
        d.rounded_rectangle([140, 400 + int((1-k)*80), W - 140, 600 + int((1-k)*80)], radius=50, fill=col)
        ctext(d, W/2, 448 + int((1-k)*80), name, F("x", 96), NAVY)
        if kind == "co2e" and t > 0.8:
            d.rounded_rectangle([W/2 - 150, 1420, W/2 + 150, 1640], radius=24, fill=PANEL)
            ctext(d, W/2, 1470, "1 t", F("x", 80)); ctext(d, W/2, 1565, "CO2e", F("s", 46), LEAF)
        if t > 1.0: text_block(d, lines, 720, F("s", 62), gap=26)
    elif kind == "rva":
        ctext(d, W/2, 300, "Term 6 of 6", F("s", 50), GREY)
        text_block(d, ["Removal vs avoidance"], 390, F("x", 78))
        k1, k2 = ease(t, 0.3), ease(t, 1.6)
        if k1 > 0.02:
            dx = int((1-k1)*W)
            d.rounded_rectangle([80 + dx, 560, W - 80 + dx, 940], radius=40, fill=PANEL)
            text_block(d, ["Avoidance"], 600, F("x", 66), col=SKY) if k1 > 0.95 else None
            if k1 > 0.95: text_block(d, ["Stops emissions that", "would have happened.", "e.g. renewable power"], 700, F("s", 54), gap=18)
        if k2 > 0.02:
            dx = int((1-k2)*W)
            d.rounded_rectangle([80 - dx, 1000, W - 80 - dx, 1380], radius=40, fill=PANEL2)
            if k2 > 0.95:
                text_block(d, ["Removal"], 1040, F("x", 66), col=LEAF)
                text_block(d, ["Takes CO2 out of", "the atmosphere.", "e.g. growing new forests"], 1140, F("s", 54), gap=18)
        if t > 3.2: text_block(d, ["Both are measured in", "tonnes of CO2e."], 1460, F("s", 56), col=GREY)
    elif kind == "take":
        d.rounded_rectangle([80, 540, W - 80, 1360], radius=48, fill=PANEL)
        y = text_block(d, ["Key takeaway"], 630, F("b", 56), col=LEAF)
        text_block(d, ["Know the terms,", "and you can read", "any credit's", "registry record", "with confidence."], y + 60, F("x", 76), gap=26)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([80, y + 70, W - 80, y + 340], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 20:", "How CORSIA Carbon", "Credit can help you"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    ds_flyer(os.path.join(OUT, "ds_flyer_shelf_life_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep19_carbon_market_glossary.mp4"), (8, 47, 73))
