"""Build media for 2026-12-26 (Saturday).
1) DS Technoverse reel (1080x1920, ~23 s, no audio): Fire NOC, angle: how it works.
2) CORSIA Learning Series Ep 23 reel (1080x1920, no audio): Permanence and reversals.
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


AMBER = (251, 191, 36)



RED = (248, 113, 113)

# ---------------- 1. DS Technoverse reel: Fire NOC, how it works ----------------
FIRE = (249, 115, 22)
D_BG = (12, 30, 66)

def flame(d, cx, cy, s, col=FIRE):
    d.ellipse([cx - s, cy - s*0.4, cx + s, cy + s*1.4], fill=col)
    d.polygon([(cx - s*0.95, cy + 0.3*s), (cx, cy - 1.6*s), (cx + s*0.95, cy + 0.3*s)], fill=col)
    d.ellipse([cx - s*0.45, cy + s*0.35, cx + s*0.45, cy + s*1.25], fill=AMBER)

def building(d, cx, by, col):
    d.rectangle([cx - 150, by - 420, cx + 150, by], outline=col, width=8)
    for r in range(5):
        for c in range(3):
            x = cx - 110 + c*85; y = by - 390 + r*75
            d.rectangle([x, y, x + 50, y + 45], fill=col)

def shield_tick(d, cx, cy, s, col=LEAF):
    d.polygon([(cx - s, cy - s*0.8), (cx, cy - s*1.15), (cx + s, cy - s*0.8), (cx + s*0.85, cy + s*0.35), (cx, cy + s*1.1), (cx - s*0.85, cy + s*0.35)], fill=col)
    d.line([(cx - s*0.45, cy), (cx - s*0.1, cy + s*0.4), (cx + s*0.5, cy - s*0.4)], fill=NAVY, width=int(s*0.18))

D_SCENES = [(3.5, "hook", None, True), (4.5, "prov", None, True), (4.5, "final", None, True),
            (4.0, "docs", None, True), (3.0, "take", None, False), (3.5, "end", None, False)]

def d_draw(kind, p, t):
    im = grad(W, H, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    d.text((80, 90), "DS TECHNOVERSE", font=F("x", 46), fill=MINT)
    d.text((80, 150), "Fire NOC | Indore & MP", font=F("s", 38), fill=(219, 234, 254))
    if kind == "hook":
        building(d, W/2, 900, SKY)
        flame(d, W/2 + 200, 560, 50 + 6*math.sin(t*6))
        y = text_block(d, ["How does a", "Fire NOC work?"], 1030, F("x", 92), gap=24)
        if t > 1.2:
            text_block(d, ["Two stages: provisional", "and final."], y + 50, F("s", 56), col=LEAF)
    elif kind == "prov":
        text_block(d, ["1. Provisional NOC"], 330, F("x", 78), col=SKY)
        text_block(d, ["At the plan stage,", "before construction"], 460, F("s", 52), col=GREY)
        rows(d, t, [("Design review", SKY), ("Fire drawings & calcs", SKY), ("Apply & answer queries", SKY)], 700, 190, (30, 52, 104), size=46)
        if t > 2.6:
            text_block(d, ["Supports building permission,", "not occupancy."], 1330, F("s", 46), col=AMBER)
    elif kind == "final":
        text_block(d, ["2. Final NOC"], 330, F("x", 78), col=LEAF)
        text_block(d, ["After construction,", "before occupancy"], 460, F("s", 52), col=GREY)
        rows(d, t, [("Pre-inspection audit", LEAF), ("Test & commission systems", LEAF), ("Fire officer inspection", LEAF)], 700, 190, (30, 52, 104), size=46)
        if t > 2.6:
            text_block(d, ["Often asked for by insurers,", "banks and licensing bodies."], 1330, F("s", 46), col=AMBER)
    elif kind == "docs":
        text_block(d, ["Keep these ready"], 330, F("x", 80))
        rows(d, t, [("Ownership & permission", MINT), ("Architect-signed plans", MINT), ("Fire layout drawings", MINT), ("Installer test certificates", MINT)], 500, 175, (30, 52, 104), size=44, h=130, delay=0.5)
    elif kind == "take":
        shield_tick(d, W/2, 560, 130)
        d.rounded_rectangle([80, 800, W - 80, 1400], radius=48, fill=(30, 52, 104))
        y = text_block(d, ["Key takeaway"], 870, F("b", 56), col=LEAF)
        text_block(d, ["Plan fire safety at", "the design stage,", "not after it."], y + 60, F("x", 74), gap=28)
    elif kind == "end":
        shield_tick(d, W/2, 520, 110)
        y = text_block(d, ["DS Technoverse"], 760, F("x", 80))
        y = text_block(d, ["Fire NOC support,", "provisional & final"], y + 20, F("s", 54), col=GREY)
        d.rounded_rectangle([80, y + 60, W - 80, y + 470], radius=40, fill=TEAL)
        text_block(d, ["dstechnoverse.com", "+91 80857 78977", "dstechnoverse@gmail.com", "Indore, MP"], y + 95, F("b", 54), col=NAVY, gap=26)
    return im

# ---------------- 2. CORSIA Ep 23 reel ----------------
EP = "Ep 23"
C_SCENES = [(4.5, "hook", None, True), (5.0, "what", None, True), (5.0, "risk", None, True),
            (5.5, "icao", None, True), (6.0, "buffer", None, True), (5.5, "check", None, True),
            (4.0, "take", None, False), (5.0, "end", None, False)]

def card(d, t, title, col, lines, y0=420):
    k = ease(t, 0.1, 0.7); off = int((1-k)*80)
    d.rounded_rectangle([100, y0 + off, W - 100, y0 + 200 + off], radius=50, fill=col)
    sz = 92
    while d.textlength(title, font=F("x", sz)) > 800: sz -= 4
    ctext(d, W/2, y0 + 100 - sz*0.62 + off, title, F("x", sz), NAVY)
    if t > 1.0:
        return text_block(d, lines, y0 + 320, F("s", 58), gap=24)
    return y0 + 320

def tree(d, cx, by, s, col=LEAF):
    d.rectangle([cx - s*0.12, by - s*0.9, cx + s*0.12, by], fill=(120, 80, 50))
    d.ellipse([cx - s*0.7, by - s*2.1, cx + s*0.7, by - s*0.7], fill=col)

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        for i, x in enumerate([W/2 - 240, W/2, W/2 + 240]):
            tree(d, x, 820, 150)
        if t > 1.2:
            flame(d, W/2 + 240, 560, 55 + 6*math.sin(t*6))
        y = text_block(d, ["What if the", "forest burns", "down?"], 900, F("x", 92), gap=24)
        if t > 1.8:
            text_block(d, ["That's the permanence question."], y + 50, F("s", 52), col=LEAF)
    elif kind == "what":
        text_block(d, ["Permanence"], 330, F("x", 88))
        d.rounded_rectangle([80, 500, W - 80, 1180], radius=44, fill=PANEL)
        if t > 0.6:
            text_block(d, ["A credit should stand", "for a reduction or", "removal that is not", "undone later."], 590, F("s", 62), gap=24)
        if t > 2.2:
            text_block(d, ["If the stored carbon goes back", "into the air, that is a reversal."], 1260, F("s", 48), col=AMBER)
    elif kind == "risk":
        text_block(d, ["Where reversals", "can happen"], 330, F("x", 80))
        rows(d, t, [("Fire, pests, storms", AMBER), ("Illegal logging", AMBER), ("Land-use change", AMBER)], 600, 190, PANEL2, size=48)
        if t > 2.6:
            text_block(d, ["Highest risk: forestry, land", "and other stored carbon."], 1250, F("s", 48), col=GREY)
    elif kind == "icao":
        y = card(d, t, "ICAO's rule", AMBER, ["Credits must be", "permanent. If there is", "a risk of reversal,", "programmes must"], y0=380)
        if t > 1.0:
            text_block(d, ["monitor, mitigate", "and compensate it."], y, F("s", 58), col=LEAF, gap=24)
            text_block(d, ["Otherwise the credits are not eligible."], y + 200, F("s", 46), col=GREY)
    elif kind == "buffer":
        text_block(d, ["Example: a buffer pool"], 330, F("x", 72))
        rows(d, t, [("Project risk is rated", SKY), ("Share of credits held back", SKY), ("Reversal? Buffer cancelled", SKY)], 520, 190, PANEL, size=46, delay=0.8)
        if t > 3.0:
            text_block(d, ["Verra uses this for land-based", "(AFOLU) projects. Buffer credits", "can't be sold."], 1150, F("s", 46), col=GREY)
    elif kind == "check":
        text_block(d, ["Buyer checklist"], 330, F("x", 84))
        rows(d, t, [("Is reversal risk rated?", LEAF), ("Is there a buffer?", LEAF), ("Who compensates losses?", LEAF), ("Is the unit in scope?", LEAF)], 500, 175, PANEL, size=46, h=130)
    elif kind == "take":
        d.rounded_rectangle([80, 540, W - 80, 1360], radius=48, fill=PANEL)
        y = text_block(d, ["Key takeaway"], 630, F("b", 56), col=LEAF)
        text_block(d, ["A credit is only", "as strong as its", "reversal", "safeguards."], y + 70, F("x", 80), gap=30)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([80, y + 70, W - 80, y + 340], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 24:", "Additionality: would it", "have happened anyway?"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    render(D_SCENES, d_draw, os.path.join(OUT, "ds_reel_fire_noc_how_it_works.mp4"), (12, 30, 66))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep23_permanence_reversals.mp4"), (8, 47, 73))
