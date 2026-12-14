"""Build media for 2026-12-14 (Monday).
1) DS Technoverse flyer (1080x1080 PNG): AERMOD Air Dispersion Modelling, angle: who needs it.
2) CORSIA Learning Series Ep 12 reel (1080x1920, ~44 s, no audio): Types of carbon projects.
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

def river(d, y0, t, plume=True):
    # wavy river band with a discharge pipe and a spreading plume
    for x in range(0, W, 6):
        yy = y0 + 18*math.sin(x/90 + t*2)
        d.line([(x, yy), (x, yy + 220)], fill=(14, 116, 144), width=6)
    d.rectangle([60, y0 - 90, 220, y0 - 40], fill=GREY)  # pipe
    d.rectangle([180, y0 - 90, 220, y0 + 30], fill=GREY)
    if plume:
        L = min(1, t/2.5)
        for k in range(12):
            f = k/11*L
            cx = 220 + f*760; r = 25 + f*90
            d.ellipse([cx - r, y0 + 110 - r*0.55, cx + r, y0 + 110 + r*0.55], fill=(146, 64, 14) if f < 0.4 else (180, 120, 60))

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



def leaf(d, cx, cy, s, col):
    d.ellipse([cx - s, cy - 0.55*s, cx + s, cy + 0.55*s], fill=col)
    d.line([cx - 1.25*s, cy + 0.25*s, cx + 0.9*s, cy - 0.1*s], fill=(8, 47, 73), width=6)

def stack(d, x, ybase, col):
    d.rectangle([x, ybase - 120, x + 44, ybase], fill=col)
    for k in range(4):
        r = 22 + k*14
        d.ellipse([x + 22 + k*48 - r, ybase - 135 - k*18 - r*0.6, x + 22 + k*48 + r, ybase - 135 - k*18 + r*0.6], fill=(148, 163, 184))

# ---------------- 1. DS Technoverse flyer ----------------
def ds_flyer(out):
    S = 1080
    im = grad(S, S, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    d.text((80, 70), "DS TECHNOVERSE", font=F("x", 50), fill=MINT)
    d.text((80, 135), "AERMOD Air Dispersion Modelling", font=F("s", 34), fill=(219, 234, 254))
    stack(d, 860, 230, GREY)
    y = 250
    for ln in ["Who needs AERMOD", "air quality modelling?"]:
        d.text((80, y), ln, font=F("x", 64), fill=WHITE); y += 80
    y += 50
    for b in ["Industries applying for EC, CTE or CTO",
              "EIA consultants preparing air quality studies",
              "Projects adding or changing emission stacks"]:
        d.ellipse([90, y + 14, 126, y + 50], fill=MINT)
        lines = wrap(d, b, F("s", 44), 820)
        for ln in lines:
            d.text((150, y), ln, font=F("s", 44), fill=WHITE); y += 56
        y += 30
    d.rounded_rectangle([60, 880, S - 60, 1020], radius=30, fill=TEAL)
    for i, ln in enumerate(["dstechnoverse.com  |  +91 80857 78977", "Indore, Madhya Pradesh"]):
        f = F("b" if i == 0 else "s", 44 if i == 0 else 36)
        tw = d.textlength(ln, font=f); d.text(((S - tw)/2, 898 + i*62), ln, font=f, fill=WHITE)
    im.save(out)

# ---------------- 2. CORSIA Ep 12 reel ----------------
EP = "Ep 12"
C_SCENES = [
    (4.5, "hook", None, True),
    (5.0, "step", dict(ch="1", title="Two big families", lines=["Avoid or reduce", "emissions, or remove", "CO2 that is already", "in the air."]), False),
    (5.0, "step", dict(ch="2", title="Renewable energy", lines=["Solar, wind and", "hydro power that", "replaces electricity", "from fossil fuels."]), False),
    (5.0, "step", dict(ch="3", title="Forests", lines=["REDD+ protects standing", "forests. Planting trees", "(afforestation and", "reforestation) removes CO2."]), False),
    (5.0, "step", dict(ch="4", title="Cookstoves & methane", lines=["Cleaner cookstoves", "burn less fuel. Methane", "capture at landfills", "and farms."]), False),
    (5.5, "step", dict(ch="5", title="The CORSIA filter", lines=["ICAO's list excludes", "some types, e.g. grid", "renewables above 15 MW", "under several programmes."]), False),
    (5.0, "step", dict(ch="6", title="Authorization too", lines=["Reductions from 2021", "onwards also need", "host-country", "authorization."]), False),
    (4.5, "take", None, False),
    (5.5, "end", None, False),
]

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        leaf(d, W/2 - 200, 500, 70, LEAF); globe(d, W/2 + 40, 500, 110, SKY)
        plane(d, W/2 - 300 + 600*min(1, t/3.5), 330, 60, WHITE)
        y = text_block(d, ["Where do carbon", "credits come", "from?"], 740, F("x", 84), gap=20)
        text_block(d, ["Types of carbon", "projects, explained."], y + 60, F("s", 54), col=LEAF)
    elif kind == "step":
        badge(d, p["ch"], 500, TEAL)
        y = text_block(d, wrap(d, p["title"], F("x", 68), 920), 680, F("x", 68), col=LEAF, gap=14)
        text_block(d, p["lines"], y + 50, F("s", 56))
    elif kind == "take":
        d.rounded_rectangle([90, 600, W - 90, 1350], radius=48, fill=(13, 110, 120))
        y = text_block(d, ["Key takeaway"], 700, F("b", 56), col=LEAF)
        text_block(d, ["Project type matters.", "Check it against", "ICAO's list."], y + 60, F("x", 72), gap=24)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 13:", "How airlines buy &", "retire credits"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    ds_flyer(os.path.join(OUT, "ds_flyer_aermod_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep12_types_of_carbon_projects.mp4"), (8, 47, 73))
