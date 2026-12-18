"""Build media for 2026-12-18 (Friday).
1) DS Technoverse flyer (1080x1080 PNG): Microbiological Testing for Industry, angle: who needs it.
2) CORSIA Learning Series Ep 16 reel (1080x1920, 45 s, no audio): Sustainable Aviation Fuel (SAF) and CORSIA.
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

def drop(d, cx, cy, s, col=LEAF):
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=col)
    d.polygon([(cx - 0.9*s, cy - 0.43*s), (cx, cy - 2.1*s), (cx + 0.9*s, cy - 0.43*s)], fill=col)
    d.arc([cx - 0.65*s, cy - 0.65*s, cx + 0.65*s, cy + 0.65*s], 100, 170, fill=WHITE, width=max(4, int(s*0.12)))

def ctext(d, cx, y, s, f, col=WHITE):
    d.text((cx - d.textlength(s, font=f)/2, y), s, font=f, fill=col)

def ease(t, t0, dur=0.6):
    k = max(0, min(1, (t - t0)/dur)); return 1 - (1 - k)**3

# ---------------- 1. DS Technoverse flyer ----------------
def ds_flyer(out):
    S = 1080
    im = grad(S, S, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    d.text((80, 70), "DS TECHNOVERSE", font=F("x", 50), fill=MINT)
    d.text((80, 135), "Industrial microbiological testing", font=F("s", 34), fill=(219, 234, 254))
    cx, cy, r = 920, 130, 78   # petri dish
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 58, 110), outline=SKY, width=7)
    for dx, dy, q, c in [(-30, -24, 15, MINT), (18, -34, 10, LEAF), (30, 12, 17, MINT), (-14, 24, 11, WHITE), (-44, 16, 7, LEAF), (8, 48, 8, MINT)]:
        d.ellipse([cx + dx - q, cy + dy - q, cx + dx + q, cy + dy + q], fill=c)
    y = 260
    for ln in ["Who needs", "microbiological testing?"]:
        assert d.textlength(ln, font=F("x", 72)) < 940, ln
        d.text((80, y), ln, font=F("x", 72), fill=WHITE); y += 88
    y += 46
    for b in ["Pharma and medical device makers",
              "Food, beverage and dairy units",
              "Cosmetic and nutraceutical brands",
              "Packaged water and treatment plants"]:
        f = F("s", 42); assert d.textlength(b, font=f) < 880, b
        d.ellipse([90, y + 10, 126, y + 46], fill=MINT)
        d.text((150, y), b, font=f, fill=WHITE); y += 92
    d.rounded_rectangle([60, 880, S - 60, 1020], radius=30, fill=TEAL)
    ctext(d, S/2, 898, "dstechnoverse.com  |  +91 80857 78977", F("b", 44))
    ctext(d, S/2, 960, "Indore, Madhya Pradesh", F("s", 36))
    im.save(out)

# ---------------- 2. CORSIA Ep 16 reel ----------------
EP = "Ep 16"
PANEL = (13, 110, 120)
C_SCENES = [
    (4.5, "hook", None, True), (5.0, "what", None, True), (5.5, "ten", None, True),
    (5.5, "life", None, True), (5.0, "cert", None, True), (6.0, "role", None, True),
    (4.5, "once", None, True), (4.0, "take", None, False), (5.0, "end", None, False),
]

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    title = lambda ls: text_block(d, ls, 270, F("x", 80), gap=22)
    if kind == "hook":
        drop(d, W/2, 590, 110)
        plane(d, W/2 - 260 + 520*min(1, t/4), 340, 80, WHITE)
        y = text_block(d, ["What is SAF, and", "how does it fit", "with CORSIA?"], 850, F("x", 92), gap=22)
        text_block(d, ["Sustainable Aviation Fuel,", "explained simply"], y + 60, F("s", 58), col=LEAF)
    elif kind == "what":
        title(["SAF in one line"])
        drop(d, W/2, 690, 120)
        y = text_block(d, ["Aviation fuel made from", "renewable or waste", "sources."], 920, F("x", 70), gap=22)
        if t > 1.5: text_block(d, ["For CORSIA, it must also", "meet ICAO's", "sustainability criteria."], y + 60, F("s", 58), col=LEAF)
    elif kind == "ten":
        title(["The 10% test"])
        base, full = 1090, 600
        k = ease(t, 0.2)
        d.rounded_rectangle([220, base - full*k, 460, base], radius=20, fill=(100, 116, 139))
        k2 = ease(t, 1.0)
        if k2 > 0.05: d.rounded_rectangle([620, base - 0.9*full*k2, 860, base], radius=20, fill=LEAF)
        ctext(d, 340, base + 20, "Baseline fuel", F("s", 48)); ctext(d, 740, base + 20, "Eligible fuel", F("s", 48))
        if t > 1.8:
            for x in range(470, 880, 30): d.line([x, base - full, x + 16, base - full], fill=WHITE, width=5)
            ctext(d, 740, base - 340, "90%", F("x", 64), NAVY); ctext(d, 740, base - 260, "or less", F("b", 50), NAVY)
        ctext(d, 340, base - 320, "100%", F("x", 64))
        text_block(d, ["Life cycle emissions must be", "at least 10% lower than", "the fossil fuel baseline."], 1260, F("s", 58))
    elif kind == "life":
        title(["Why \"life cycle\"?"])
        for i, (a, c) in enumerate([("Growing or collecting feedstock", LEAF), ("Making the fuel", SKY), ("Moving the fuel", SKY), ("Burning it in the engine", TEAL)]):
            k = ease(t, 0.2 + i*0.6)
            if k <= 0.02: continue
            yy = 470 + i*190; dx = int((1 - k)*W)
            d.rounded_rectangle([90 + dx, yy, W - 90 + dx, yy + 130], radius=36, fill=PANEL)
            d.ellipse([125 + dx, yy + 30, 195 + dx, yy + 100], fill=c)
            ctext(d, 160 + dx, yy + 37, str(i + 1), F("x", 46), NAVY)
            assert d.textlength(a, font=F("s", 48)) < 740, a
            d.text((225 + dx, yy + 36), a, font=F("s", 48), fill=WHITE)
            if i < 3 and k > 0.95: d.polygon([(W/2 - 24, yy + 144), (W/2 + 24, yy + 144), (W/2, yy + 176)], fill=LEAF)
        if t > 2.8: text_block(d, ["All of it counts, plus", "land use change."], 1290, F("b", 60), col=LEAF)
    elif kind == "cert":
        title(["Proof matters"])
        d.rounded_rectangle([W/2 - 170, 480, W/2 + 170, 900], radius=28, fill=WHITE)
        for j, w in enumerate([220, 260, 200]): d.rounded_rectangle([W/2 - 130, 540 + j*56, W/2 - 130 + w, 560 + j*56], radius=10, fill=GREY)
        if t > 0.8:
            d.ellipse([W/2 - 5, 730, W/2 + 135, 870], fill=TEAL)
            d.line([(W/2 + 28, 802), (W/2 + 56, 832), (W/2 + 104, 772)], fill=WHITE, width=14, joint="curve")
        y = text_block(d, ["Fuel producers must be", "certified by a scheme", "approved by the", "ICAO Council."], 980, F("x", 66), gap=22)
        text_block(d, ["No proof, no claim."], y + 50, F("s", 58), col=LEAF)
    elif kind == "role":
        title(["Two tools,", "one requirement"])
        x0, x1 = 120, W - 120; split = x0 + 300
        d.rounded_rectangle([x0, 620, x1, 800], radius=30, fill=(100, 116, 139))
        ctext(d, W/2, 545, "Airline's CORSIA requirement", F("s", 48))
        k = ease(t, 0.9)
        if k > 0.12:
            d.rounded_rectangle([x0, 620, x0 + (split - x0)*k, 800], radius=30, fill=LEAF)
            if k > 0.9: ctext(d, (x0 + split)/2, 675, "SAF", F("x", 60), NAVY)
        k = ease(t, 2.2)
        if k > 0.12:
            d.rounded_rectangle([split + 10, 620, split + 10 + (x1 - split - 10)*k, 800], radius=30, fill=TEAL)
            if k > 0.9: ctext(d, (split + x1)/2, 675, "Carbon credits", F("x", 60))
        ctext(d, W/2, 820, "Illustration only, not to scale", F("r", 36), GREY)
        if t > 1.2: text_block(d, ["1. Eligible fuel claims", "reduce the amount to offset"], 950, F("b", 58), col=LEAF)
        if t > 2.6: text_block(d, ["2. CORSIA-eligible credits", "cover what remains"], 1170, F("b", 58))
    elif kind == "once":
        title(["One batch,", "one claim"])
        drop(d, W/2, 760, 120)
        ctext(d, W/2, 715, "1x", F("x", 84), NAVY)
        text_block(d, ["The same fuel reduction", "cannot be counted towards", "two obligations."], 1000, F("x", 66), gap=24)
        if t > 1.4: text_block(d, ["This is called", "double claiming."], 1310, F("s", 58), col=LEAF)
    elif kind == "take":
        d.rounded_rectangle([90, 560, W - 90, 1330], radius=48, fill=PANEL)
        y = text_block(d, ["Key takeaway"], 650, F("b", 56), col=LEAF)
        text_block(d, ["SAF lowers the", "amount to offset.", "Credits cover", "the rest."], y + 60, F("x", 76), gap=26)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 270], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 17:", "India and CORSIA"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    ds_flyer(os.path.join(OUT, "ds_flyer_microbiological_testing_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep16_saf_and_corsia.mp4"), (8, 47, 73))
