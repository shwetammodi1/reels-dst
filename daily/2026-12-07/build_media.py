"""Build media for 2026-12-07.
1) DS Technoverse flyer (1080x1080): Microbiological Testing for Industry, angle: problem -> solution.
2) CORSIA Learning Series Ep 5 reel (1080x1920, ~40 s, no audio): CORSIA phases.
Usage: python3 build_media.py <out_dir> <tmp_frames_dir>
"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
TMP = sys.argv[2]
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(FD + {"r": "Inter-Regular.otf", "s": "Inter-SemiBold.otf", "b": "Inter-Bold.otf", "x": "Inter-ExtraBold.otf"}[w], s)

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

# ---------------- 1. DS Technoverse flyer ----------------
def flyer():
    W = H = 1080
    im = grad(W, H, (10, 37, 64), (14, 74, 110)); d = ImageDraw.Draw(im)
    # decorative petri dish circles
    for r, a in ((260, 40), (200, 55), (140, 70)):
        d.ellipse([W - 120 - r, 110 - r, W - 120 + r, 110 + r], outline=(56, 189, 248, a), width=3)
    for (x, y, r) in ((900, 120, 18), (960, 190, 12), (850, 210, 10), (1000, 90, 8), (930, 260, 14)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(45, 212, 191))
    d.text((80, 80), "DS TECHNOVERSE", font=F("x", 40), fill=(45, 212, 191))
    d.text((80, 132), "Microbiological Testing for Industry", font=F("s", 30), fill=(186, 230, 253))
    y = 250
    for ln in wrap(d, "Microbial failures found too late?", F("x", 76), W - 160):
        d.text((80, y), ln, font=F("x", 76), fill="white"); y += 92
    y += 10
    d.text((80, y), "Test raw materials and finished products before they ship.", font=F("r", 34), fill=(203, 213, 225))
    y += 90
    bullets = ["Food, pharma, cosmetics, water & manufacturing",
               "Microbial limit, bioburden & sterility testing",
               "Clear test reports for your QA records"]
    for b in bullets:
        d.ellipse([84, y + 14, 110, y + 40], fill=(45, 212, 191))
        lines = wrap(d, b, F("s", 38), W - 220)
        for ln in lines:
            d.text((134, y), ln, font=F("s", 38), fill="white"); y += 50
        y += 26
    # footer bar
    d.rectangle([0, H - 150, W, H], fill=(45, 212, 191))
    d.text((80, H - 122), "dstechnoverse.com", font=F("b", 40), fill=(10, 37, 64))
    d.text((80, H - 70), "Call / WhatsApp +91 80857 78977  ·  Indore, MP", font=F("s", 30), fill=(10, 37, 64))
    im.save(os.path.join(OUT, "ds_flyer_microbiological_testing.png"))

# ---------------- 2. CORSIA Ep 5 reel ----------------
W, H, FPS = 1080, 1920, 30
TEAL, SKY, LEAF, NAVY, WHITE = (20, 184, 166), (56, 189, 248), (74, 222, 128), (8, 47, 73), (255, 255, 255)

def bg():
    return grad(W, H, (6, 78, 99), (8, 47, 73))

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

def leaf(d, cx, cy, s, col):
    d.ellipse([cx - s, cy - 0.5*s, cx + s, cy + 0.5*s], fill=col)
    d.line([cx - s, cy, cx + s*0.9, cy], fill=NAVY, width=5)

def timeline(d, y, active):
    segs = [("Pilot", "2021–23"), ("Phase 1", "2024–26"), ("Phase 2", "2027–35")]
    x0, x1 = 110, W - 110; step = (x1 - x0) / 3
    for i, (a, b) in enumerate(segs):
        xa = x0 + i*step + 8; xb = x0 + (i+1)*step - 8
        col = TEAL if i == active else (30, 90, 110)
        d.rounded_rectangle([xa, y, xb, y + 150], radius=24, fill=col)
        for txt, fnt, yy in ((a, F("b", 40), y + 22), (b, F("s", 36), y + 82)):
            tw = d.textlength(txt, font=fnt)
            d.text(((xa + xb)/2 - tw/2, yy), txt, font=fnt, fill=WHITE)

SCENES = [  # (duration_s, kind, payload)
    (4.5, "hook", None),
    (5.0, "text", dict(title="Not all at once", lines=["CORSIA was rolled out in stages,", "so countries and airlines could", "build up step by step."], icon="globe")),
    (5.5, "phase", dict(active=0, title="Pilot phase · 2021–2023", lines=["Voluntary: states chose to join", "Baseline: 2019 CO₂ emissions"])),
    (5.5, "phase", dict(active=1, title="First phase · 2024–2026", lines=["Still voluntary for states", "Once a state joins, its airlines", "must comply", "Baseline: 85% of 2019 emissions"])),
    (5.5, "phase", dict(active=2, title="Second phase · 2027–2035", lines=["Applies to states above set shares", "of international aviation activity", "Some exemptions, e.g. LDCs, SIDS", "and LLDCs, unless they volunteer"])),
    (4.5, "text", dict(title="Every phase", lines=["Airlines monitor and report", "their CO₂, and offset growth", "above the baseline with", "CORSIA-eligible credits."], icon="leaf")),
    (4.5, "take", dict(title="Key takeaway", lines=["Voluntary first,", "broader participation", "from 2027."])),
    (5.5, "end", None),
]

def text_block(d, lines, y, fnt, col=WHITE, gap=18, center=True):
    for ln in lines:
        tw = d.textlength(ln, font=fnt)
        d.text(((W - tw)/2 if center else 100, y), ln, font=fnt, fill=col)
        y += fnt.size + gap
    return y

def draw_scene(kind, p, t):
    im = bg(); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 250, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 220, 88), "Ep 5", font=F("b", 44), fill=WHITE)
    if kind == "hook":
        plane(d, W/2 - 300 + 600*min(1, t/3.5), 520, 110, WHITE)
        y = text_block(d, ["When did CORSIA", "start, and when", "does it get bigger?"], 760, F("x", 84), gap=20)
        text_block(d, ["CORSIA phases explained"], y + 60, F("s", 52), col=LEAF)
    elif kind == "text":
        if p["icon"] == "globe": globe(d, W/2, 560, 190, SKY)
        else:
            leaf(d, W/2 - 60, 520, 120, LEAF); leaf(d, W/2 + 80, 640, 90, TEAL)
        y = text_block(d, [p["title"]], 860, F("x", 76), col=LEAF)
        text_block(d, p["lines"], y + 50, F("s", 54))
    elif kind == "phase":
        timeline(d, 330, p["active"])
        plane(d, 110 + (W - 220)/6 + p["active"]*(W - 220)/3, 580, 60, WHITE)
        y = text_block(d, [p["title"]], 780, F("x", 64), col=LEAF)
        text_block(d, p["lines"], y + 60, F("s", 52))
    elif kind == "take":
        d.rounded_rectangle([90, 600, W - 90, 1350], radius=48, fill=(13, 110, 120))
        y = text_block(d, [p["title"]], 700, F("b", 56), col=LEAF)
        text_block(d, p["lines"], y + 60, F("x", 80), gap=24)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72), col=WHITE)
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 6:", "Which airlines and", "routes are covered?"], y + 100, F("b", 52), gap=16)
    return im

def reel():
    n = 0
    for dur, kind, p in SCENES:
        frames = int(dur * FPS); cache = None
        for i in range(frames):
            t = i / FPS
            if kind == "hook" or cache is None:
                cache = draw_scene(kind, p, t)
            fade = min(1, t / 0.5, (dur - t) / 0.4)
            fr = Image.blend(Image.new("RGB", (W, H), (8, 47, 73)), cache, max(0, fade)) if fade < 1 else cache
            fr.save(os.path.join(TMP, f"f{n:05d}.png")); n += 1
    out = os.path.join(OUT, "corsia_ep05_phases.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-i", os.path.join(TMP, "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", out], check=True)

if __name__ == "__main__":
    flyer(); reel()
