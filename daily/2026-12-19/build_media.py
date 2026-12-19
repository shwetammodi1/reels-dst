"""Build media for 2026-12-19 (Saturday).
1) DS Technoverse short video (1080x1920, 23 s, no audio): AERMOD Software (free demo), angle: who needs it.
2) CORSIA Learning Series Ep 17 reel (1080x1920, 44.5 s, no audio): India and CORSIA.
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

# ---------------- 1. DS Technoverse video ----------------
DS_SCENES = [(4.0, "hook", None, True), (6.5, "who", None, True), (5.0, "what", None, True),
             (3.5, "demo", None, True), (4.0, "end", None, False)]

def stack(d, t, cx, base):
    """Factory stack with a drifting plume."""
    d.polygon([(cx - 60, base), (cx + 60, base), (cx + 38, base - 330), (cx - 38, base - 330)], fill=GREY)
    d.rectangle([cx - 300, base - 130, cx - 60, base], fill=SLATE)
    for j in range(9):
        p = (j/9 + t*0.16) % 1
        x = cx + p*560; y = base - 360 - 130*math.sqrt(p); r = 26 + 80*p
        c = tuple(int(MINT[q]*(1 - p) + (23, 37, 84)[q]*p) for q in range(3))
        d.ellipse([x - r, y - r*0.7, x + r, y + r*0.7], fill=c)
    d.line([120, base, W - 120, base], fill=SKY, width=6)

def ds_draw(kind, p, t):
    im = grad(W, H, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    d.text((80, 90), "DS TECHNOVERSE", font=F("x", 52), fill=MINT)
    title = lambda ls, y=270: text_block(d, ls, y, F("x", 80), gap=22)
    if kind == "hook":
        stack(d, t, 400, 860)
        y = text_block(d, ["AERMOD software:", "is it for", "your team?"], 980, F("x", 98), gap=24)
        text_block(d, ["Four teams it is built for"], y + 50, F("s", 60), col=MINT)
    elif kind == "who":
        title(["Who needs it?"])
        rows(d, t, [("EIA consultants", MINT), ("Industries: consent studies", SKY),
                    ("Environmental labs", MINT), ("Engineering and EPC teams", SKY)], 480, 200, PANEL2, h=150, delay=0.8)
        if t > 3.6: text_block(d, ["If stack studies are part", "of your regular work"], 1340, F("b", 58), col=MINT)
    elif kind == "what":
        title(["AERMOD Studio", "in short"])
        rows(d, t, [("Runs in your browser", MINT), ("US EPA AERMOD model", SKY),
                    ("NAAQS 2009 comparison", MINT), ("Maps, tables, PDF report", SKY)], 560, 200, PANEL2, h=150, delay=0.6)
    elif kind == "demo":
        d.rounded_rectangle([80, 560, W - 80, 1250], radius=48, fill=PANEL2)
        y = text_block(d, ["Free demo"], 650, F("x", 110), col=MINT)
        if t > 0.6: text_block(d, ["on one Indian site", "of your choice,", "explained online"], y + 60, F("b", 70), gap=26)
    elif kind == "end":
        y = text_block(d, ["See it on", "your own site"], 480, F("x", 100), gap=24)
        y = text_block(d, ["dstechnoverse.com", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 80, F("s", 60), col=SKY, gap=30)
        d.rounded_rectangle([90, y + 70, W - 90, y + 220], radius=40, fill=TEAL)
        text_block(d, ["Book your free demo"], y + 108, F("b", 62))
        text_block(d, ["Indore, Madhya Pradesh"], y + 290, F("s", 50), col=GREY)
    return im

# ---------------- 2. CORSIA Ep 17 reel ----------------
EP = "Ep 17"
C_SCENES = [(4.5, "hook", None, True), (7.0, "time", None, True), (5.5, "cover", None, True), (6.0, "air", None, True),
            (6.5, "proj", None, True), (5.5, "ccc", None, True), (4.5, "take", None, False), (5.0, "end", None, False)]

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    title = lambda ls: text_block(d, ls, 270, F("x", 80), gap=22)
    if kind == "hook":
        globe(d, W/2, 540, 190, SKY); plane(d, W/2 - 260 + 520*min(1, t/4), 540, 85, WHITE)
        y = text_block(d, ["India and", "CORSIA: what", "changes in 2027?"], 850, F("x", 100), gap=24)
        text_block(d, ["For airlines and projects"], y + 60, F("s", 60), col=LEAF)
    elif kind == "time":
        title(["India's timeline"])
        k = ease(t, 0.2, 4.0)
        d.line([180, 520, 180, 520 + 780*k], fill=SKY, width=10)
        for i, (yr, a, b, c) in enumerate([("2019", "Airlines start monitoring", "and reporting CO2", SKY),
                                           ("2021 to 2026", "Voluntary phases:", "India did not opt in", GREY),
                                           ("2027", "Mandatory phase:", "offsetting starts", LEAF)]):
            if t < 0.4 + i*1.5: continue
            yy = 520 + i*330
            d.ellipse([146, yy - 4, 214, yy + 64], fill=c)
            d.text((270, yy - 12), yr, font=F("x", 72), fill=c)
            d.text((270, yy + 84), a, font=F("s", 56), fill=WHITE); d.text((270, yy + 152), b, font=F("s", 56), fill=WHITE)
    elif kind == "cover":
        title(["Which flights count?"])
        d.rounded_rectangle([80, 480, W - 80, 880], radius=40, fill=PANEL)
        plane(d, W/2, 590, 60, LEAF)
        text_block(d, ["IN: international routes", "between India and other", "participating states"], 670, F("b", 54), gap=12)
        if t > 1.8:
            d.rounded_rectangle([80, 940, W - 80, 1240], radius=40, fill=(51, 65, 85))
            text_block(d, ["OUT: domestic flights", "within India"], 1015, F("b", 58), col=GREY)
        if t > 3.0: text_block(d, ["CORSIA is for", "international aviation only."], 1310, F("s", 58), col=LEAF)
    elif kind == "air":
        title(["What airlines do"])
        rows(d, t, [("Monitor fuel and CO2", SKY), ("Verify and report", SKY),
                    ("Use eligible fuel (SAF)", LEAF), ("Cancel eligible credits", LEAF)], 470, 190, PANEL, delay=0.7)
        if t > 3.2: text_block(d, ["1 and 2 are already routine.", "3 and 4 are the two ways to", "meet a requirement."], 1270, F("b", 56), col=LEAF)
    elif kind == "proj":
        title(["Indian projects:", "three gates"])
        rows(d, t, [("ICAO-approved programme", SKY), ("Unit meets CORSIA rules", SKY),
                    ("Letter from Govt of India", LEAF)], 560, 210, PANEL, h=150, delay=0.9)
        if t > 3.4: text_block(d, ["The letter authorises use", "for CORSIA, so the credit is", "not counted twice."], 1240, F("s", 58), col=LEAF)
    elif kind == "ccc":
        title(["A common mix-up"])
        d.rounded_rectangle([80, 480, W - 80, 740], radius=40, fill=PANEL)
        text_block(d, ["Indian Carbon Market", "certificate (CCC)"], 530, F("b", 62))
        if t > 1.0:
            d.line([W/2 - 70, 800, W/2 + 70, 800], fill=WHITE, width=16); d.line([W/2 - 70, 840, W/2 + 70, 840], fill=WHITE, width=16)
            d.line([W/2 + 40, 766, W/2 - 40, 874], fill=(251, 191, 36), width=16)
            d.rounded_rectangle([80, 900, W - 80, 1160], radius=40, fill=TEAL)
            text_block(d, ["CORSIA-eligible", "unit"], 950, F("b", 62))
        if t > 2.2: text_block(d, ["It is not automatic.", "Eligibility must be proven."], 1240, F("s", 60), col=LEAF)
    elif kind == "take":
        d.rounded_rectangle([80, 540, W - 80, 1360], radius=48, fill=PANEL)
        y = text_block(d, ["Key takeaway"], 630, F("b", 56), col=LEAF)
        text_block(d, ["From 2027, Indian", "airlines offset.", "Indian credits count", "only if eligible", "and authorised."], y + 60, F("x", 74), gap=26)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([80, y + 70, W - 80, y + 340], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 18:", "Compliance vs voluntary", "carbon markets"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    render(DS_SCENES, ds_draw, os.path.join(OUT, "ds_video_aermod_software_who_needs_it.mp4"), (23, 37, 84))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep17_india_and_corsia.mp4"), (8, 47, 73))
