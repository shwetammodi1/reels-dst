"""Build media for 2026-12-20 (Sunday).
1) DS Technoverse flyer (1080x1080): Fire Fighting System Installation, angle: who needs it.
2) CORSIA Learning Series Ep 18 reel (1080x1920, no audio): Compliance vs voluntary carbon markets.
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
    d.text((80, 135), "Fire fighting system installation", font=F("s", 34), fill=(219, 234, 254))
    cx, cy = 915, 160   # extinguisher
    d.rounded_rectangle([cx - 46, cy - 40, cx + 46, cy + 110], radius=26, fill=(239, 68, 68))
    d.rectangle([cx - 16, cy - 66, cx + 16, cy - 38], fill=GREY)
    d.rounded_rectangle([cx - 44, cy - 88, cx + 40, cy - 66], radius=8, fill=GREY)
    d.arc([cx + 4, cy - 78, cx + 92, cy + 60], 270, 90, fill=GREY, width=10)
    d.rounded_rectangle([cx - 30, cy + 10, cx + 30, cy + 62], radius=8, fill=WHITE)
    y = 290
    for ln in ["Who needs a fire", "fighting system?"]:
        assert d.textlength(ln, font=F("x", 88)) < 940, ln
        d.text((80, y), ln, font=F("x", 88), fill=WHITE); y += 104
    y += 50
    for b in ["Factories and warehouses", "Hospitals, hotels and schools",
              "Commercial and residential buildings", "Older buildings planning a retrofit"]:
        f = F("s", 44); assert d.textlength(b, font=f) < 880, b
        d.ellipse([90, y + 10, 126, y + 46], fill=MINT)
        d.text((150, y), b, font=f, fill=WHITE); y += 86
    d.rounded_rectangle([60, 900, S - 60, 1030], radius=30, fill=TEAL)
    ctext(d, S/2, 914, "dstechnoverse.com  |  +91 80857 78977", F("b", 44))
    ctext(d, S/2, 972, "Indore, Madhya Pradesh", F("s", 36))
    im.save(out)

# ---------------- 2. CORSIA Ep 18 reel ----------------
EP = "Ep 18"
AMBER = (251, 191, 36)
C_SCENES = [(4.5, "hook", None, True), (6.0, "comp", None, True), (6.0, "vol", None, True), (6.0, "side", None, True),
            (6.0, "corsia", None, True), (6.0, "cross", None, True), (4.5, "take", None, False), (5.0, "end", None, False)]

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    title = lambda ls: text_block(d, ls, 270, F("x", 80), gap=22)
    if kind == "hook":
        k = ease(t, 0.1, 0.9)
        for cx, c, a in [(W/2 - 200*k, SKY, "MUST"), (W/2 + 200*k, LEAF, "CHOOSE")]:
            d.ellipse([cx - 175, 365, cx + 175, 715], fill=c, outline=WHITE, width=6)
            if k > 0.9: ctext(d, cx, 508, a, F("x", 64), NAVY)
        y = text_block(d, ["One carbon credit,", "two very different", "markets"], 850, F("x", 100), gap=24)
        text_block(d, ["Compliance vs voluntary"], y + 60, F("s", 62), col=LEAF)
    elif kind == "comp":
        title(["Compliance market"])
        rows(d, t, [("Set by law or treaty", SKY), ("Targets are mandatory", SKY),
                    ("Rules fix what you can use", SKY)], 480, 200, PANEL, h=150, delay=0.8)
        if t > 2.8: text_block(d, ["Example: the EU Emissions", "Trading System, where", "companies surrender", "allowances."], 1140, F("s", 60), col=LEAF)
    elif kind == "vol":
        title(["Voluntary market"])
        rows(d, t, [("You set your own goal", LEAF), ("You choose to buy", LEAF),
                    ("You choose the standard", LEAF)], 480, 200, PANEL, h=150, delay=0.8)
        if t > 2.8: text_block(d, ["Example: a company buys", "forestry credits to support", "its own climate target."], 1140, F("s", 60), col=SKY)
    elif kind == "side":
        title(["Side by side"])
        ctext(d, 310, 440, "Compliance", F("x", 60), SKY); ctext(d, 770, 440, "Voluntary", F("x", 60), LEAF)
        for i, (q, a, b) in enumerate([("Why buy?", "Obligation", "Own choice"), ("Who sets rules?", "Regulator", "Standards"),
                                       ("Who checks?", "Authority", "Public, buyers")]):
            if t < 0.4 + i*1.1: continue
            yy = 560 + i*290
            ctext(d, W/2, yy, q, F("s", 50), GREY)
            d.rounded_rectangle([80, yy + 76, 530, yy + 216], radius=32, fill=PANEL)
            d.rounded_rectangle([550, yy + 76, W - 80, yy + 216], radius=32, fill=PANEL)
            ctext(d, 305, yy + 116, a, F("b", 54)); ctext(d, 775, yy + 116, b, F("b", 54))
    elif kind == "corsia":
        title(["Where is CORSIA?"])
        plane(d, W/2 - 300 + 600*min(1, t/5), 520, 80, WHITE)
        d.rounded_rectangle([80, 660, W - 80, 920], radius=40, fill=TEAL)
        text_block(d, ["A compliance scheme", "for international aviation"], 710, F("b", 62))
        if t > 1.8: text_block(d, ["But it uses project credits,", "many from the same", "programmes that serve", "the voluntary market."], 1010, F("s", 62), col=LEAF)
    elif kind == "cross":
        title(["Can a credit", "cross over?"])
        d.rounded_rectangle([80, 530, W - 80, 820], radius=40, fill=PANEL)
        text_block(d, ["CORSIA-eligible unit", "used voluntarily: YES"], 595, F("b", 66), col=LEAF, gap=24)
        if t > 1.8:
            d.rounded_rectangle([80, 880, W - 80, 1170], radius=40, fill=(51, 65, 85))
            text_block(d, ["Any voluntary credit", "used for CORSIA: NO"], 945, F("b", 66), col=AMBER, gap=24)
        if t > 3.0: text_block(d, ["CORSIA needs an approved", "programme, vintage and", "the required authorisation."], 1240, F("s", 58))
    elif kind == "take":
        d.rounded_rectangle([80, 540, W - 80, 1360], radius=48, fill=PANEL)
        y = text_block(d, ["Key takeaway"], 630, F("b", 56), col=LEAF)
        text_block(d, ["First ask why you", "are buying.", "The purpose decides", "which credits", "will count."], y + 60, F("x", 76), gap=26)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([80, y + 70, W - 80, y + 340], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 19:", "Carbon market glossary,", "key terms explained"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    ds_flyer(os.path.join(OUT, "ds_flyer_fire_fighting_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep18_compliance_vs_voluntary.mp4"), (8, 47, 73))
