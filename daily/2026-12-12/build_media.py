"""Build media for 2026-12-12 (Saturday).
1) DS Technoverse short video (1080x1920, ~22 s, no audio): Water & Effluent Modelling, angle: problem -> solution.
2) CORSIA Learning Series Ep 10 reel (1080x1920, ~41 s, no audio): approved programmes and registries.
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

# ---------------- 1. DS Technoverse video ----------------
DS_SCENES = [
    (4.0, "hook", None, True),
    (4.5, "problem", None, False),
    (5.0, "solution", None, False),
    (4.0, "use", None, False),
    (4.5, "end", None, False),
]

def ds_draw(kind, p, t):
    im = grad(W, H, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    d.text((80, 90), "DS TECHNOVERSE", font=F("x", 46), fill=MINT)
    d.text((80, 150), "Water & Effluent Modelling", font=F("s", 36), fill=(219, 234, 254))
    if kind == "hook":
        river(d, 470, t)
        y = text_block(d, ["Where does your", "effluent go after", "discharge?"], 880, F("x", 84), gap=20)
        text_block(d, ["Modelling can show you", "before regulators ask."], y + 50, F("s", 54), col=MINT)
    elif kind == "problem":
        badge(d, "!", 480, (220, 90, 60))
        y = text_block(d, ["The problem"], 660, F("x", 72), col=MINT)
        text_block(d, ["Discharge plans and", "EIA reports often lack", "a clear picture of", "impact on the", "receiving water body."], y + 40, F("s", 58))
    elif kind == "solution":
        badge(d, "✓", 480, TEAL)
        y = text_block(d, ["The solution"], 660, F("x", 72), col=MINT)
        text_block(d, ["Model how effluent", "mixes and dilutes", "under different flow", "conditions, using", "site data."], y + 40, F("s", 58))
    elif kind == "use":
        y = text_block(d, ["Useful for"], 420, F("x", 72), col=MINT)
        y += 40
        for s in ["Industries with effluent discharge", "EIA projects", "Planning discharge points"]:
            d.rounded_rectangle([90, y, W - 90, y + 150], radius=30, fill=(30, 58, 110))
            lines = wrap(d, s, F("b", 52), W - 260)
            ty = y + 75 - len(lines) * 32
            for ln in lines:
                d.text((150, ty), ln, font=F("b", 52), fill=WHITE); ty += 64
            y += 190
    elif kind == "end":
        y = text_block(d, ["Talk to DS Technoverse"], 560, F("x", 70))
        y = text_block(d, ["dstechnoverse.com", "+91 80857 78977", "dstechnoverse@gmail.com", "Indore, Madhya Pradesh"], y + 60, F("s", 56), col=MINT, gap=30)
    return im

# ---------------- 2. CORSIA Ep 10 reel ----------------
EP = "Ep 10"
PROGS = ["American Carbon Registry", "ART (REDD+ Transactions)", "Climate Action Reserve", "Gold Standard",
         "Verified Carbon Standard", "Global Carbon Council", "+ others on ICAO's list"]
C_SCENES = [
    (4.5, "hook", None, True),
    (5.0, "step", dict(ch="1", title="The programme", lines=["Sets the rules, checks", "projects and issues", "carbon credits."]), False),
    (5.0, "step", dict(ch="2", title="The registry", lines=["Tracks every unit:", "issued, transferred", "and cancelled."]), False),
    (6.5, "list", None, True),
    (5.5, "step", dict(ch="3", title="Cancelled for CORSIA", lines=["Units must be cancelled", "in the programme's", "designated registry,", "publicly identified."]), False),
    (4.5, "step", dict(ch="4", title="Check the phase", lines=["The list differs for", "2021-2023 and", "2024-2026. Check", "ICAO's latest edition."]), False),
    (4.5, "take", None, False),
    (5.5, "end", None, False),
]

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        plane(d, W/2 - 300 + 600*min(1, t/3.5), 500, 110, WHITE)
        y = text_block(d, ["Who approves", "the credits airlines", "can use?"], 740, F("x", 84), gap=20)
        text_block(d, ["Programmes and", "registries, explained."], y + 60, F("s", 56), col=LEAF)
    elif kind == "step":
        badge(d, p["ch"], 500, TEAL)
        y = text_block(d, wrap(d, p["title"], F("x", 72), 900), 680, F("x", 72), col=LEAF, gap=14)
        text_block(d, p["lines"], y + 50, F("s", 58))
    elif kind == "list":
        y = text_block(d, ["First phase (2024-2026)", "programmes include"], 260, F("x", 62), col=LEAF, gap=12)
        y += 40
        for i, s in enumerate(PROGS):
            if t > 0.3 + i*0.45:
                d.rounded_rectangle([100, y, W - 100, y + 118], radius=26, fill=(13, 110, 120))
                d.ellipse([135, y + 39, 175, y + 79], fill=LEAF)
                d.text((205, y + 30), s, font=F("b", 48), fill=WHITE)
            y += 140
        text_block(d, ["Source: ICAO, Nov 2026 edition"], y + 20, F("r", 40), col=GREY)
    elif kind == "take":
        d.rounded_rectangle([90, 600, W - 90, 1350], radius=48, fill=(13, 110, 120))
        y = text_block(d, ["Key takeaway"], 700, F("b", 56), col=LEAF)
        text_block(d, ["Check the", "programme AND", "the registry."], y + 60, F("x", 80), gap=24)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 11:", "Letters of Authorization", "& corresponding adj."], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    render(DS_SCENES, ds_draw, os.path.join(OUT, "ds_video_water_effluent_modelling.mp4"), (12, 30, 66))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep10_programmes_registries.mp4"), (8, 47, 73))
