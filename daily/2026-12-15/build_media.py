"""Build media for 2026-12-15 (Tuesday).
1) DS Technoverse flyer (1080x1080 PNG): Fire NOC, angle: who needs it.
2) CORSIA Learning Series Ep 13 reel (1080x1920, 44.5 s, no audio): How airlines buy, hold and retire credits.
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



def flame(d, cx, cy, s):
    d.polygon([(cx, cy - 1.5*s), (cx + 0.9*s, cy), (cx - 0.9*s, cy)], fill=(249, 115, 22))
    d.ellipse([cx - 0.95*s, cy - 0.75*s, cx + 0.95*s, cy + 0.95*s], fill=(249, 115, 22))
    d.polygon([(cx, cy - 0.6*s), (cx + 0.45*s, cy + 0.3*s), (cx - 0.45*s, cy + 0.3*s)], fill=(253, 224, 71))
    d.ellipse([cx - 0.48*s, cy - 0.1*s, cx + 0.48*s, cy + 0.8*s], fill=(253, 224, 71))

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
    d.text((80, 135), "Fire NOC support, Indore & Madhya Pradesh", font=F("s", 34), fill=(219, 234, 254))
    flame(d, 930, 150, 56)
    y = 250
    for ln in ["Who needs a Fire NOC", "in Madhya Pradesh?"]:
        d.text((80, y), ln, font=F("x", 64), fill=WHITE); y += 80
    y += 45
    for b in ["Builders and commercial buildings",
              "Hospitals, schools and hotels",
              "Factories and warehouses",
              "It depends on use, height and floor area"]:
        d.ellipse([90, y + 14, 126, y + 50], fill=MINT)
        for ln in wrap(d, b, F("s", 44), 850):
            d.text((150, y), ln, font=F("s", 44), fill=WHITE); y += 56
        y += 34
    d.rounded_rectangle([60, 880, S - 60, 1020], radius=30, fill=TEAL)
    for i, ln in enumerate(["dstechnoverse.com  |  +91 80857 78977", "Indore, Madhya Pradesh"]):
        f = F("b" if i == 0 else "s", 44 if i == 0 else 36)
        tw = d.textlength(ln, font=f); d.text(((S - tw)/2, 898 + i*62), ln, font=f, fill=WHITE)
    im.save(out)

# ---------------- 2. CORSIA Ep 13 reel ----------------
EP = "Ep 13"
C_SCENES = [
    (4.5, "hook", None, True),
    (5.0, "step", dict(ch="1", title="Know the number", lines=["The State notifies the", "airline of its CO2", "offsetting requirement."]), False),
    (5.0, "step", dict(ch="2", title="Pick eligible units", lines=["Check ICAO's list:", "programme, project type,", "vintage and host-country", "authorization."]), False),
    (5.0, "step", dict(ch="3", title="Buy", lines=["Units are bought on the", "international carbon", "market."]), False),
    (5.0, "step", dict(ch="4", title="Hold", lines=["Units sit in a programme", "registry account, each", "with its own serial", "number."]), False),
    (5.0, "step", dict(ch="5", title="Cancel (retire)", lines=["Units are cancelled for", "good in the registry and", "shown on its public", "website."]), False),
    (5.0, "step", dict(ch="6", title="Report", lines=["The airline reports its", "cancelled units to its", "State, with independent", "verification."]), False),
    (4.5, "take", None, False),
    (5.5, "end", None, False),
]

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        for k in range(3): ton(d, W/2 - 260 + k*260, 560, 100)
        plane(d, W/2 - 300 + 600*min(1, t/3.5), 340, 60, WHITE)
        y = text_block(d, ["How does an", "airline use a", "carbon credit?"], 760, F("x", 84), gap=20)
        text_block(d, ["Buy, hold and retire,", "step by step."], y + 60, F("s", 54), col=LEAF)
    elif kind == "step":
        badge(d, p["ch"], 500, TEAL)
        y = text_block(d, wrap(d, p["title"], F("x", 68), 920), 680, F("x", 68), col=LEAF, gap=14)
        text_block(d, p["lines"], y + 50, F("s", 56))
    elif kind == "take":
        d.rounded_rectangle([90, 560, W - 90, 1400], radius=48, fill=(13, 110, 120))
        y = text_block(d, ["Key takeaway"], 650, F("b", 56), col=LEAF)
        y = text_block(d, ["Buying is not", "enough. Units only", "count once they", "are cancelled."], y + 50, F("x", 72), gap=22)
        text_block(d, ["First phase deadline:", "31 January 2028"], y + 40, F("s", 52))
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 14:", "Carbon credit", "due diligence"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    ds_flyer(os.path.join(OUT, "ds_flyer_fire_noc_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep13_buy_hold_retire.mp4"), (8, 47, 73))
