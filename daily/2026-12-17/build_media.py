"""Build media for 2026-12-17 (Thursday).
1) DS Technoverse flyer (1080x1080 PNG): Environmental Data Analysis for EIA Studies, angle: who needs it.
2) CORSIA Learning Series Ep 15 reel (1080x1920, 44.5 s, no audio): common myths about carbon credits and CORSIA.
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
        tw = d.textlength(ln, font=fnt)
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



def ton(d, cx, cy, s, col=TEAL):
    d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=24, fill=col, outline=WHITE, width=6)
    for k, ln in enumerate(["1 t", "CO2e"]):
        f = F("x", int(s*0.5)); tw = d.textlength(ln, font=f)
        d.text((cx - tw/2, cy - 0.65*s + k*0.6*s), ln, font=f, fill=WHITE)

# ---------------- 1. DS Technoverse flyer ----------------
def ds_flyer(out):
    S = 1080
    im = grad(S, S, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    d.text((80, 70), "DS TECHNOVERSE", font=F("x", 50), fill=MINT)
    d.text((80, 135), "Environmental data analysis for EIA studies", font=F("s", 34), fill=(219, 234, 254))
    for i, bh in enumerate([45, 80, 60, 105]):
        x = 850 + i*38
        d.rounded_rectangle([x, 175 - bh, x + 28, 175], radius=6, fill=MINT if i == 3 else SKY)
    y = 250
    for ln in ["Who needs EIA data", "analysis support?"]:
        d.text((80, y), ln, font=F("x", 72), fill=WHITE); y += 88
    y += 40
    for b in ["Consultancies with a report deadline close",
              "Teams with lab data in many formats",
              "Projects with multi-season baseline data",
              "Teams answering EAC or SEAC queries"]:
        f = F("s", 42); assert d.textlength(b, font=f) < 880, b
        d.ellipse([90, y + 10, 126, y + 46], fill=MINT)
        d.text((150, y), b, font=f, fill=WHITE); y += 92
    d.rounded_rectangle([60, 880, S - 60, 1020], radius=30, fill=TEAL)
    for i, ln in enumerate(["dstechnoverse.com  |  +91 80857 78977", "Indore, Madhya Pradesh"]):
        f = F("b" if i == 0 else "s", 44 if i == 0 else 36)
        tw = d.textlength(ln, font=f); d.text(((S - tw)/2, 898 + i*62), ln, font=f, fill=WHITE)
    im.save(out)

# ---------------- 2. CORSIA Ep 15 reel ----------------
EP = "Ep 15"
RED = (190, 58, 58)
def myth(n, m, f): return (6.0, "myth", dict(n=n, myth=m, fact=f), True)
C_SCENES = [
    (4.5, "hook", None, True),
    myth(1, ["CORSIA covers", "every flight."], ["It covers international", "flights only. Offsetting", "applies on routes between", "participating States."]),
    myth(2, ["Airlines must offset", "all their emissions."], ["They offset a share linked", "to the sector's growth", "above a set baseline."]),
    myth(3, ["Any carbon credit", "will do."], ["Only units on the list", "approved by the", "ICAO Council can be used."]),
    myth(4, ["Offsetting replaces", "cutting emissions."], ["It complements cleaner", "aircraft, better operations", "and sustainable fuels."]),
    myth(5, ["CORSIA will always", "be voluntary."], ["From 2027 it applies to", "all States that meet set", "criteria, with exemptions."]),
    (4.5, "take", None, False),
    (5.5, "end", None, False),
]

def card(d, top, h, tag, lines, col, tagcol, dx=0):
    d.rounded_rectangle([80 + dx, top, W - 80 + dx, top + h], radius=44, fill=col)
    d.text((130 + dx, top + 40), tag, font=F("x", 56), fill=tagcol)
    cx, cy = W - 170 + dx, top + 76
    if tag.startswith("MYTH"):
        d.line([cx - 30, cy - 30, cx + 30, cy + 30], fill=WHITE, width=14); d.line([cx + 30, cy - 30, cx - 30, cy + 30], fill=WHITE, width=14)
    else:
        d.line([(cx - 36, cy), (cx - 8, cy + 28), (cx + 38, cy - 30)], fill=WHITE, width=14, joint="curve")
    y = top + 140
    for ln in lines:
        assert d.textlength(ln, font=F("s", 60)) < W - 260, ln
        d.text((130 + dx, y), ln, font=F("s", 60), fill=WHITE); y += 80

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        globe(d, W/2, 500, 200, SKY)
        plane(d, W/2 - 240 + 480*min(1, t/4), 500, 90, WHITE)
        y = text_block(d, ["5 myths about", "carbon credits", "and CORSIA"], 830, F("x", 92), gap=22)
        text_block(d, ["How many have", "you heard?"], y + 60, F("s", 58), col=LEAF)
    elif kind == "myth":
        card(d, 330, 360, f"MYTH {p['n']}", p["myth"], RED, WHITE)
        if t > 1.6:
            k = min(1, (t - 1.6)/0.5); k = 1 - (1 - k)**3
            card(d, 780, 190 + 80*len(p["fact"]), "FACT", p["fact"], (13, 110, 120), LEAF, int((1 - k)*W))
        for i in range(5):
            x = W/2 - 120 + i*60
            d.ellipse([x - 14, 1480, x + 14, 1508], fill=LEAF if i < p["n"] else (60, 110, 130))
    elif kind == "take":
        d.rounded_rectangle([90, 560, W - 90, 1330], radius=48, fill=(13, 110, 120))
        y = text_block(d, ["Key takeaway"], 650, F("b", 56), col=LEAF)
        text_block(d, ["CORSIA has clear", "limits and rules.", "Check the official", "source first."], y + 60, F("x", 76), gap=26)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 16:", "Sustainable Aviation Fuel", "(SAF) and CORSIA"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    ds_flyer(os.path.join(OUT, "ds_flyer_eia_data_analysis_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep15_common_myths.mp4"), (8, 47, 73))
