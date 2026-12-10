"""Build media for 2026-12-10 (Thursday).
1) DS Technoverse flyer (1080x1080): Shelf-Life & Stability Studies, angle: problem -> solution.
2) CORSIA Learning Series Ep 8 reel (1080x1920, ~42 s, no audio): MRV - monitoring, reporting and verification.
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
    W, H = 1080, 1080
    BLUE, MINT, NAVY, LIGHT = (37, 99, 235), (45, 212, 191), (15, 23, 42), (219, 234, 254)
    im = grad(W, H, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    # calendar + flask icon
    cx, cy = 900, 240
    d.rounded_rectangle([cx - 90, cy - 80, cx + 90, cy + 90], radius=18, fill=LIGHT)
    d.rectangle([cx - 90, cy - 80, cx + 90, cy - 30], fill=MINT)
    for k in (-50, 50): d.rounded_rectangle([cx + k - 8, cy - 100, cx + k + 8, cy - 60], radius=6, fill=NAVY)
    for r in range(3):
        for c in range(4):
            x = cx - 68 + c * 40; y = cy - 10 + r * 32
            d.rectangle([x, y, x + 24, y + 18], fill=(148, 163, 184) if (r, c) != (2, 3) else (239, 68, 68))
    d.text((70, 70), "DS TECHNOVERSE", font=F("x", 40), fill=MINT)
    d.text((70, 122), "Shelf-Life & Stability Studies", font=F("s", 30), fill=LIGHT)
    y = 220
    for ln in wrap(d, "Know your shelf life before customers do", F("x", 68), 700):
        d.text((70, y), ln, font=F("x", 68), fill="white"); y += 82
    y += 40
    pts = ["Check how quality holds up over storage time",
           "Set best-before and expiry dates on evidence",
           "For food, FMCG, cosmetics and pharma brands"]
    for p in pts:
        d.rounded_rectangle([70, y, W - 70, y + 100], radius=22, fill=(30, 58, 110))
        d.ellipse([96, y + 30, 136, y + 70], fill=MINT)
        d.line([(106, y + 50), (114, y + 60), (128, y + 40)], fill=NAVY, width=6)
        lines = wrap(d, p, F("s", 36), W - 260)
        ty = y + 50 - len(lines) * 22
        for ln in lines:
            d.text((165, ty), ln, font=F("s", 36), fill="white"); ty += 44
        y += 118
    d.rectangle([0, H - 140, W, H], fill=MINT)
    d.text((70, H - 116), "dstechnoverse.com", font=F("b", 40), fill=NAVY)
    d.text((70, H - 64), "Call / WhatsApp +91 80857 78977  ·  Indore, MP", font=F("s", 30), fill=NAVY)
    im.save(os.path.join(OUT, "ds_flyer_shelf_life_stability.png"))

# ---------------- 2. CORSIA Ep 8 reel ----------------
W, H, FPS = 1080, 1920, 30
TEAL, SKY, LEAF, WHITE, GREY = (20, 184, 166), (56, 189, 248), (74, 222, 128), (255, 255, 255), (203, 213, 225)
EP = "Ep 8"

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

def letter_badge(d, ch, cy, col=TEAL):
    d.ellipse([W/2 - 120, cy - 120, W/2 + 120, cy + 120], fill=col, outline=WHITE, width=6)
    f = F("x", 150); tw = d.textlength(ch, font=f)
    d.text((W/2 - tw/2, cy - 95), ch, font=f, fill=WHITE)

def text_block(d, lines, y, fnt, col=WHITE, gap=18):
    for ln in lines:
        tw = d.textlength(ln, font=fnt)
        d.text(((W - tw)/2, y), ln, font=fnt, fill=col)
        y += fnt.size + gap
    return y

SCENES = [
    (4.5, "hook", None),
    (5.5, "who", None),
    (5.5, "mrv", dict(ch="M", title="Monitor", lines=["An Emissions Monitoring", "Plan, approved by the State.", "Fuel use is recorded", "for each international flight."])),
    (5.0, "fuel", None),
    (5.0, "mrv", dict(ch="R", title="Report", lines=["Each year the airline", "sends an Emissions Report", "to its State."])),
    (5.5, "mrv", dict(ch="V", title="Verify", lines=["An accredited, independent", "verification body", "checks the report.", "The State then reports", "to ICAO."])),
    (4.5, "take", dict(title="Key takeaway", lines=["No trusted data,", "no fair offsetting.", "MRV comes first."])),
    (5.5, "end", None),
]

def draw_scene(kind, p, t, dur):
    im = bg(); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 250, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 220, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        plane(d, W/2 - 300 + 600*min(1, t/3.5), 520, 110, WHITE)
        y = text_block(d, ["How do we know", "how much CO₂", "an airline emits?"], 760, F("x", 84), gap=20)
        text_block(d, ["MRV: Monitoring,", "Reporting, Verification"], y + 60, F("s", 56), col=LEAF)
    elif kind == "who":
        text_block(d, ["Who must do MRV?"], 300, F("x", 76), col=LEAF)
        rows = [("Airlines emitting over", "10,000 t CO₂ a year"), ("on international flights,", "aircraft over 5,700 kg"),
                ("Since", "1 January 2019")]
        y = 500
        for i, (a, b) in enumerate(rows):
            if t > 0.4 + i * 0.7:
                d.rounded_rectangle([100, y, W - 100, y + 230], radius=32, fill=(13, 110, 120))
                text_block(d, [a], y + 40, F("s", 50))
                text_block(d, [b], y + 115, F("x", 60), col=LEAF)
            y += 270
        text_block(d, ["Humanitarian, medical and", "firefighting flights are exempt"], y + 20, F("r", 48), col=GREY, gap=12)
    elif kind == "mrv":
        letter_badge(d, p["ch"], 520)
        y = text_block(d, [p["title"]], 720, F("x", 80), col=LEAF)
        text_block(d, p["lines"], y + 50, F("s", 56))
    elif kind == "fuel":
        text_block(d, ["From fuel to CO₂"], 280, F("x", 76), col=LEAF)
        prog = min(1, t / 2.5)
        # fuel drop
        fx, fy = 270, 720
        d.ellipse([fx - 110, fy - 20, fx + 110, fy + 200], fill=SKY)
        d.polygon([(fx - 105, fy + 60), (fx, fy - 170), (fx + 105, fy + 60)], fill=SKY)
        text_block_x(d, "1 kg fuel", fx, fy + 240, F("b", 48))
        # arrow
        ax0, ax1 = 430, 430 + 220 * prog
        d.line([(ax0, fy + 60), (ax1, fy + 60)], fill=WHITE, width=12)
        if prog > 0.95:
            d.polygon([(ax1 + 30, fy + 60), (ax1 - 10, fy + 30), (ax1 - 10, fy + 90)], fill=WHITE)
        # CO2 block
        if prog > 0.6:
            bx, by = 810, 720
            d.rounded_rectangle([bx - 140, by - 110, bx + 140, by + 170], radius=28, fill=(13, 110, 120), outline=LEAF, width=6)
            text_block_x(d, "CO₂", bx, by - 40, F("x", 96))
            text_block_x(d, "3.16 kg", bx, by + 240, F("b", 48))
        text_block(d, ["Fuel burned × a fixed", "CO₂ factor = emissions"], 1150, F("s", 56))
        text_block(d, ["(3.16 for Jet-A / Jet-A1 fuel,", "ICAO Annex 16 Vol. IV)"], 1360, F("r", 48), col=GREY, gap=12)
        text_block(d, ["Smaller emitters can use", "ICAO's CERT estimation tool"], 1530, F("s", 48), col=SKY, gap=14)
    elif kind == "take":
        d.rounded_rectangle([90, 600, W - 90, 1350], radius=48, fill=(13, 110, 120))
        y = text_block(d, [p["title"]], 700, F("b", 56), col=LEAF)
        text_block(d, p["lines"], y + 60, F("x", 80), gap=24)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 9:", "What makes a carbon", "credit CORSIA-eligible?"], y + 100, F("b", 52), gap=16)
    return im

def text_block_x(d, s, cx, y, fnt, col=WHITE):
    d.text((cx - d.textlength(s, font=fnt)/2, y), s, font=fnt, fill=col)

def reel():
    n = 0
    for dur, kind, p in SCENES:
        frames = int(dur * FPS); cache = None
        for i in range(frames):
            t = i / FPS
            if kind in ("hook", "who", "fuel") or cache is None:
                cache = draw_scene(kind, p, t, dur)
            fade = min(1, t / 0.5, (dur - t) / 0.4)
            fr = Image.blend(Image.new("RGB", (W, H), (8, 47, 73)), cache, max(0, fade)) if fade < 1 else cache
            fr.save(os.path.join(TMP, f"f{n:05d}.png")); n += 1
    out = os.path.join(OUT, "corsia_ep08_mrv.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-i", os.path.join(TMP, "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", out], check=True)

if __name__ == "__main__":
    flyer(); reel()
