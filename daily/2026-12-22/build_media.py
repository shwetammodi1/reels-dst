"""Build media for 2026-12-22 (Tuesday).
1) DS Technoverse flyer (1080x1080): Socio-Economic Surveys & Statistical Analysis, angle: who needs it.
2) CORSIA Learning Series Ep 20 reel (1080x1920, no audio): How CORSIA Carbon Credit helps.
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
    d.text((80, 135), "Socio-economic surveys & statistics", font=F("s", 34), fill=(219, 234, 254))
    # clipboard + bar chart icon
    cx, cy = 925, 150
    d.rounded_rectangle([cx - 62, cy - 70, cx + 62, cy + 100], radius=16, fill=(219, 234, 254))
    d.rounded_rectangle([cx - 30, cy - 86, cx + 30, cy - 56], radius=8, fill=MINT)
    for i, hgt in enumerate([40, 75, 110]):
        x0 = cx - 42 + i*32
        d.rectangle([x0, cy + 80 - hgt, x0 + 22, cy + 80], fill=TEAL if i != 2 else BLUE)
    y = 290
    for ln in ["Who needs a socio-", "economic survey?"]:
        assert d.textlength(ln, font=F("x", 88)) < 940, ln
        d.text((80, y), ln, font=F("x", 88), fill=WHITE); y += 104
    y += 50
    for b in ["EIA projects and consultants", "NGOs and development projects",
              "Government schemes and departments", "Researchers needing field data"]:
        f = F("s", 44); assert d.textlength(b, font=f) < 880, b
        d.ellipse([90, y + 10, 126, y + 46], fill=MINT)
        d.text((150, y), b, font=f, fill=WHITE); y += 86
    d.rounded_rectangle([60, 900, S - 60, 1030], radius=30, fill=TEAL)
    ctext(d, S/2, 914, "dstechnoverse.com  |  +91 80857 78977", F("b", 44))
    ctext(d, S/2, 972, "Indore, Madhya Pradesh", F("s", 36))
    im.save(out)

# ---------------- 2. CORSIA Ep 20 reel ----------------
EP = "Ep 20"
STEPS = {
 "s1": ("Know your need", SKY, ["Which compliance period?", "How many tonnes of CO2e?", "By when must units", "be cancelled?"]),
 "s2": ("Source eligible units", LEAF, ["Only units from programmes", "on ICAO's current CORSIA", "Eligible Emissions Units", "list, for that period."]),
 "s3": ("Due diligence", SKY, ["Registry record and serials", "Vintage and eligible dates", "Project type and programme", "No double claiming"]),
 "s4": ("Transfer & cancel", LEAF, ["Units move to your", "registry account, then are", "cancelled to meet your", "offsetting requirement."]),
}
C_SCENES = [(4.5, "hook", None, True)] + [(5.0, k, None, True) for k in STEPS] + \
           [(5.0, "list", None, True), (4.0, "take", None, False), (5.0, "end", None, False)]

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        k = ease(t, 0.1, 1.2)
        globe(d, W/2, 560, 190, SKY)
        a = math.pi*(1.1 + 0.8*k)
        plane(d, W/2 + 260*math.cos(a), 560 + 120*math.sin(a), 60, WHITE)
        y = text_block(d, ["Need CORSIA-", "eligible credits?"], 900, F("x", 100), gap=24)
        text_block(d, ["4 steps, done right"], y + 60, F("s", 62), col=LEAF)
    elif kind in STEPS:
        name, col, lines = STEPS[kind]
        idx = list(STEPS).index(kind) + 1
        ctext(d, W/2, 300, f"Step {idx} of 4", F("s", 50), GREY)
        k = ease(t, 0.1, 0.7); off = int((1-k)*80)
        d.rounded_rectangle([100, 400 + off, W - 100, 600 + off], radius=50, fill=col)
        f = F("x", 80 if len(name) > 16 else 92)
        ctext(d, W/2, 448 + off + (8 if len(name) > 16 else 0), name, f, NAVY)
        if kind == "s3":
            rows(d, t, [(l, [SKY, LEAF, SKY, LEAF][i]) for i, l in enumerate(lines)], 700, 175, PANEL, size=46)
        elif t > 1.0:
            text_block(d, lines, 720, F("s", 62), gap=26)
        if kind == "s4" and t > 1.6:
            d.rounded_rectangle([W/2 - 150, 1300, W/2 + 150, 1520], radius=24, fill=PANEL)
            ctext(d, W/2, 1350, "1 t", F("x", 80)); ctext(d, W/2, 1445, "CO2e", F("s", 46), LEAF)
            d.line([W/2 - 170, 1540, W/2 + 170, 1280], fill=AMBER, width=14)
            ctext(d, W/2, 1570, "cancelled = claimed once", F("s", 48), GREY)
    elif kind == "list":
        text_block(d, ["Check the list"], 330, F("x", 84))
        d.rounded_rectangle([80, 500, W - 80, 1300], radius=44, fill=PANEL)
        if t > 0.6:
            text_block(d, ["The ICAO Council", "approves eligible units,", "on advice from its", "Technical Advisory Body."], 570, F("s", 58), gap=22)
        if t > 2.0:
            text_block(d, ["Current edition:", "November 2026"], 1010, F("x", 66), col=LEAF, gap=18)
        if t > 2.8:
            text_block(d, ["Always check before you buy."], 1400, F("s", 54), col=GREY)
    elif kind == "take":
        d.rounded_rectangle([80, 540, W - 80, 1360], radius=48, fill=PANEL)
        y = text_block(d, ["Key takeaway"], 630, F("b", 56), col=LEAF)
        text_block(d, ["Right unit,", "right period,", "right paperwork,", "cancelled once."], y + 70, F("x", 84), gap=30)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([80, y + 70, W - 80, y + 340], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 21:", "Full vs conditional", "programme approval"], y + 100, F("b", 52), gap=16)
    return im

AMBER = (251, 191, 36)

if __name__ == "__main__":
    ds_flyer(os.path.join(OUT, "ds_flyer_socio_economic_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep20_how_we_help.mp4"), (8, 47, 73))
