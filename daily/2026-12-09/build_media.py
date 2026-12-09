"""Build media for 2026-12-09 (Wednesday).
1) DS Technoverse checklist infographic (1080x1350): Fire Fighting System Installation, angle: problem -> solution.
2) CORSIA Learning Series Ep 7 reel (1080x1920, ~41 s, no audio): how offsetting requirements are calculated.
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

# ---------------- 1. DS Technoverse checklist ----------------
def checklist():
    W, H = 1080, 1350
    RED, AMBER, NAVY = (239, 68, 68), (251, 146, 60), (15, 23, 42)
    im = grad(W, H, (17, 24, 39), (30, 41, 59)); d = ImageDraw.Draw(im)
    # flame icon
    fx, fy = 960, 150
    d.ellipse([fx - 55, fy - 10, fx + 55, fy + 100], fill=RED)
    d.polygon([(fx - 55, fy + 40), (fx, fy - 110), (fx + 55, fy + 40)], fill=RED)
    d.ellipse([fx - 28, fy + 30, fx + 28, fy + 92], fill=AMBER)
    d.polygon([(fx - 28, fy + 58), (fx, fy - 10), (fx + 28, fy + 58)], fill=AMBER)
    d.text((70, 70), "DS TECHNOVERSE", font=F("x", 40), fill=AMBER)
    d.text((70, 122), "Fire Fighting System Installation", font=F("s", 30), fill=(254, 215, 170))
    y = 210
    for ln in wrap(d, "Fire system checklist before Fire NOC", F("x", 64), W - 260):
        d.text((70, y), ln, font=F("x", 64), fill="white"); y += 78
    y += 6
    for ln in wrap(d, "Late or mismatched installation causes rework and delays. Plan it right:", F("r", 32), W - 140):
        d.text((70, y), ln, font=F("r", 32), fill=(203, 213, 225)); y += 42
    y += 28
    pts = ["Plan the system at the design stage",
           "Match it to the building's use and fire risk",
           "Size water storage and pumps as per design",
           "Install to approved drawings and NBC norms",
           "Test and commission before handover",
           "Keep drawings and test records on file"]
    for i, p in enumerate(pts, 1):
        d.rounded_rectangle([70, y, W - 70, y + 104], radius=22, fill=(39, 52, 74))
        d.ellipse([92, y + 22, 152, y + 82], fill=RED)
        s = str(i); tw = d.textlength(s, font=F("x", 36)); d.text((122 - tw / 2, y + 30), s, font=F("x", 36), fill="white")
        lines = wrap(d, p, F("s", 34), W - 280)
        ty = y + 52 - len(lines) * 21
        for ln in lines:
            d.text((180, ty), ln, font=F("s", 34), fill="white"); ty += 42
        y += 120
    d.rectangle([0, H - 140, W, H], fill=AMBER)
    d.text((70, H - 116), "dstechnoverse.com", font=F("b", 40), fill=NAVY)
    d.text((70, H - 64), "Call / WhatsApp +91 80857 78977  ·  Indore, MP", font=F("s", 30), fill=NAVY)
    im.save(os.path.join(OUT, "ds_checklist_fire_fighting_installation.png"))

# ---------------- 2. CORSIA Ep 7 reel ----------------
W, H, FPS = 1080, 1920, 30
TEAL, SKY, LEAF, WHITE, GREY = (20, 184, 166), (56, 189, 248), (74, 222, 128), (255, 255, 255), (148, 163, 184)
EP = "Ep 7"

def bg(): return grad(W, H, (6, 78, 99), (8, 47, 73))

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

def step_badge(d, n, cy):
    d.ellipse([W/2 - 110, cy - 110, W/2 + 110, cy + 110], fill=TEAL, outline=WHITE, width=6)
    t1, t2 = "STEP", str(n)
    d.text((W/2 - d.textlength(t1, font=F("b", 40))/2, cy - 80), t1, font=F("b", 40), fill=WHITE)
    d.text((W/2 - d.textlength(t2, font=F("x", 110))/2, cy - 40), t2, font=F("x", 110), fill=WHITE)

def text_block(d, lines, y, fnt, col=WHITE, gap=18):
    for ln in lines:
        tw = d.textlength(ln, font=fnt)
        d.text(((W - tw)/2, y), ln, font=fnt, fill=col)
        y += fnt.size + gap
    return y

SCENES = [
    (4.5, "hook", None),
    (5.5, "step", dict(n=1, title="The baseline", lines=["85% of 2019 CO₂", "emissions on the", "routes CORSIA covers"], note="(baseline used from 2024)")),
    (6.0, "step", dict(n=2, title="Sector's Growth Factor", lines=["Each year ICAO works out", "what share of the sector's", "emissions is above", "the baseline."], note=None)),
    (5.5, "step", dict(n=3, title="Airline's share", lines=["Airline's emissions on", "covered routes", "× Sector's Growth Factor", "= tonnes to offset"], note=None)),
    (6.5, "example", None),
    (5.0, "step", dict(n=4, title="From 2033", lines=["85% sector growth", "+ 15% the airline's", "own growth"], note="(2033–2035)")),
    (4.5, "take", dict(title="Key takeaway", lines=["Airlines offset", "emissions growth", "above the baseline."])),
    (5.5, "end", None),
]

def draw_scene(kind, p, t, dur):
    im = bg(); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 250, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 220, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        plane(d, W/2 - 300 + 600*min(1, t/3.5), 520, 110, WHITE)
        y = text_block(d, ["How much CO₂", "must an airline", "offset?"], 760, F("x", 84), gap=20)
        text_block(d, ["How offsetting requirements", "are calculated"], y + 60, F("s", 52), col=LEAF)
    elif kind == "step":
        step_badge(d, p["n"], 520)
        y = text_block(d, [p["title"]], 760, F("x", 72), col=LEAF)
        y = text_block(d, p["lines"], y + 50, F("s", 56))
        if p["note"]: text_block(d, [p["note"]], y + 30, F("r", 44), col=(203, 213, 225))
    elif kind == "example":
        text_block(d, ["Example: 2024"], 280, F("x", 72), col=LEAF)
        text_block(d, ["ICAO's Sector's Growth", "Factor for 2024: about 0.154"], 420, F("s", 52))
        # bar: 100,000 t covered emissions, ~15.4% to offset
        x0, x1, by = 120, W - 120, 800
        prog = min(1, t / 3.0)
        d.rounded_rectangle([x0, by, x1, by + 170], radius=24, fill=(30, 64, 90), outline=SKY, width=4)
        fill_to = x0 + (x1 - x0) * 0.154 * prog
        if fill_to > x0 + 30:
            d.rounded_rectangle([x0, by, fill_to, by + 170], radius=24, fill=LEAF)
        text_block(d, ["100,000 t CO₂ on covered routes"], by + 210, F("s", 44), col=SKY)
        text_block(d, ["× 0.154 ≈ 15,400 t", "to offset"], by + 340, F("x", 72), col=LEAF)
        text_block(d, ["Illustrative airline, ICAO 2024 factor"], by + 600, F("r", 40), col=(203, 213, 225))
    elif kind == "take":
        d.rounded_rectangle([90, 600, W - 90, 1350], radius=48, fill=(13, 110, 120))
        y = text_block(d, [p["title"]], 700, F("b", 56), col=LEAF)
        text_block(d, p["lines"], y + 60, F("x", 80), gap=24)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 8:", "How airline emissions are", "monitored and verified"], y + 100, F("b", 52), gap=16)
    return im

def reel():
    n = 0
    for dur, kind, p in SCENES:
        frames = int(dur * FPS); cache = None
        for i in range(frames):
            t = i / FPS
            if kind in ("hook", "example") or cache is None:
                cache = draw_scene(kind, p, t, dur)
            fade = min(1, t / 0.5, (dur - t) / 0.4)
            fr = Image.blend(Image.new("RGB", (W, H), (8, 47, 73)), cache, max(0, fade)) if fade < 1 else cache
            fr.save(os.path.join(TMP, f"f{n:05d}.png")); n += 1
    out = os.path.join(OUT, "corsia_ep07_offsetting_calculation.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-i", os.path.join(TMP, "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", out], check=True)

if __name__ == "__main__":
    checklist(); reel()
