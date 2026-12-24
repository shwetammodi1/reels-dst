"""Build media for 2026-12-24 (Thursday).
1) DS Technoverse flyer (1080x1080): Website & Web Application Development, angle: who needs it.
2) CORSIA Learning Series Ep 22 reel (1080x1920, no audio): Programme scope, what is in and what is out.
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


# ---------------- 1. DS Technoverse flyer ----------------
def monitor(d, x, y, col):
    d.rounded_rectangle([x, y, x + 190, y + 120], radius=14, outline=col, width=8)
    d.line([x + 95, y + 120, x + 95, y + 150], fill=col, width=8)
    d.line([x + 55, y + 152, x + 135, y + 152], fill=col, width=8)
    for i, w in enumerate([120, 90, 140]):
        d.line([x + 25, y + 30 + i*28, x + 25 + w, y + 30 + i*28], fill=SKY if i != 1 else LEAF, width=8)

def ds_flyer(out):
    w, h = 1080, 1080
    im = grad(w, h, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    monitor(d, 820, 60, MINT)
    d.text((70, 70), "DS TECHNOVERSE", font=F("x", 46), fill=MINT)
    d.text((70, 132), "Websites & Web Applications", font=F("s", 34), fill=(219, 234, 254))
    y = 240
    for ln in ["Who needs a custom", "web application?"]:
        assert d.textlength(ln, font=F("x", 72)) < 940, ln
        d.text((70, y), ln, font=F("x", 72), fill=WHITE); y += 86
    y += 40
    pts = ["SMEs still running on spreadsheets",
           "Startups building their first product",
           "Teams that need a better website"]
    for i, p in enumerate(pts, 1):
        d.rounded_rectangle([70, y, w - 70, y + 110], radius=22, fill=(30, 52, 104))
        d.ellipse([92, y + 25, 152, y + 85], fill=TEAL)
        s = str(i); f = F("x", 36); d.text((122 - d.textlength(s, font=f)/2, y + 33), s, font=f, fill=WHITE)
        f = F("s", 40); assert d.textlength(p, font=f) < w - 70 - 200, p
        d.text((180, y + 31), p, font=f, fill=WHITE)
        y += 128
    d.rectangle([0, h - 140, w, h], fill=TEAL)
    d.text((70, h - 120), "dstechnoverse.com", font=F("b", 42), fill=NAVY)
    d.text((70, h - 64), "Call / WhatsApp +91 80857 78977  |  Indore, MP", font=F("s", 34), fill=NAVY)
    im.save(out)

# ---------------- 2. CORSIA Ep 22 reel ----------------
EP = "Ep 22"
RED = (248, 113, 113)
C_SCENES = [(4.5, "hook", None, True), (5.5, "what", None, True), (5.5, "in", None, True),
            (5.5, "out", None, True), (5.0, "out2", None, True), (5.5, "check", None, True),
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
        y = text_block(d, ["Approved", "programme = every", "credit eligible?"], 860, F("x", 88), gap=24)
        if t > 1.6:
            text_block(d, ["Not quite. Meet the scope."], y + 50, F("s", 54), col=LEAF)
    elif kind == "what":
        text_block(d, ["What is scope?"], 330, F("x", 84))
        d.rounded_rectangle([80, 500, W - 80, 1250], radius=44, fill=PANEL)
        if t > 0.6:
            text_block(d, ["For each approved", "programme, ICAO lists", "which of its units can", "be used for CORSIA:", "an inclusion part and", "an exclusion part."], 570, F("s", 60), gap=22)
        if t > 2.4:
            text_block(d, ["Published in ICAO's", "'CORSIA Eligible Emissions Units'"], 1330, F("b", 46), col=LEAF)
    elif kind == "in":
        text_block(d, ["What's IN"], 330, F("x", 84), col=LEAF)
        rows(d, t, [("Host country authorization", LEAF), ("Unit dates in the period", LEAF), ("Activity started 2016+", LEAF)], 520, 190, PANEL, size=46)
        if t > 2.6:
            text_block(d, ["Authorization means an attestation", "against double-claiming."], 1180, F("s", 46), col=GREY)
    elif kind == "out":
        text_block(d, ["What's OUT", "(examples)"], 330, F("x", 80), col=RED)
        rows(d, t, [("Some methodologies", RED), ("Some activity types", RED), ("Projects above size limits", RED)], 600, 190, PANEL2, size=46)
        if t > 2.6:
            text_block(d, ["Exclusions differ from", "programme to programme."], 1250, F("s", 50), col=GREY)
    elif kind == "out2":
        y = card(d, t, "Permanence too", AMBER, ["Units from programmes", "without a reversal", "mechanism can be", "excluded from scope."])
        if t > 2.2:
            text_block(d, ["This matters most for", "forestry and land projects."], y + 60, F("s", 50), col=GREY)
    elif kind == "check":
        text_block(d, ["Before you buy"], 330, F("x", 84))
        rows(d, t, [("Find the programme", SKY), ("Read its scope", SKY), ("Match project & dates", SKY), ("Confirm authorization", SKY)], 500, 175, PANEL, size=46, h=130)
    elif kind == "take":
        d.rounded_rectangle([80, 540, W - 80, 1360], radius=48, fill=PANEL)
        y = text_block(d, ["Key takeaway"], 630, F("b", 56), col=LEAF)
        text_block(d, ["Check the unit,", "not just the", "programme it", "comes from."], y + 70, F("x", 80), gap=30)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([80, y + 70, W - 80, y + 340], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 23:", "Permanence and reversals", "in carbon credits"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    ds_flyer(os.path.join(OUT, "ds_flyer_web_app_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep22_programme_scope.mp4"), (8, 47, 73))
