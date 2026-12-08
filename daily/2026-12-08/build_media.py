"""Build media for 2026-12-08 (Tuesday).
1) DS Technoverse flyer (1080x1080): AERMOD Software (free demo), angle: problem -> solution.
2) CORSIA Learning Series Ep 6 reel (1080x1920, ~40 s, no audio): which airlines and routes are covered.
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
    # decorative plume: stack + dispersing concentric contours
    sx, sy = 980, 230
    for i, (rx, ry) in enumerate(((40, 20), (75, 36), (115, 55), (160, 75))):
        cx = sx - 30 - i * 50
        d.ellipse([cx - rx, 120 - ry, cx + rx, 120 + ry], outline=(56, 189, 248), width=3)
    d.rectangle([sx - 14, 110, sx + 14, sy], fill=(45, 212, 191))
    d.text((80, 80), "DS TECHNOVERSE", font=F("x", 40), fill=(45, 212, 191))
    d.text((80, 132), "AERMOD Software", font=F("s", 30), fill=(186, 230, 253))
    y = 290
    for ln in wrap(d, "Air dispersion modelling taking too long?", F("x", 72), W - 160):
        d.text((80, y), ln, font=F("x", 72), fill="white"); y += 88
    y += 10
    d.text((80, y), "Software for AERMOD air dispersion modelling.", font=F("r", 34), fill=(203, 213, 225))
    y += 90
    bullets = ["Built for environmental consultants & modellers",
               "Book a free demo before you decide",
               "Support from our Indore team"]
    for b in bullets:
        d.ellipse([84, y + 14, 110, y + 40], fill=(45, 212, 191))
        for ln in wrap(d, b, F("s", 38), W - 220):
            d.text((134, y), ln, font=F("s", 38), fill="white"); y += 50
        y += 26
    d.rectangle([0, H - 150, W, H], fill=(45, 212, 191))
    d.text((80, H - 122), "dstechnoverse.com", font=F("b", 40), fill=(10, 37, 64))
    d.text((80, H - 70), "Call / WhatsApp +91 80857 78977  ·  Indore, MP", font=F("s", 30), fill=(10, 37, 64))
    im.save(os.path.join(OUT, "ds_flyer_aermod_software.png"))

# ---------------- 2. CORSIA Ep 6 reel ----------------
W, H, FPS = 1080, 1920, 30
TEAL, SKY, LEAF, NAVY, WHITE, GREY = (20, 184, 166), (56, 189, 248), (74, 222, 128), (8, 47, 73), (255, 255, 255), (148, 163, 184)
EP = "Ep 6"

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

def node(d, cx, cy, label, joined):
    col = TEAL if joined else (51, 65, 85)
    d.ellipse([cx - 95, cy - 95, cx + 95, cy + 95], fill=col, outline=WHITE, width=4)
    for txt, fnt, dy in ((label, F("x", 44), -40), ("joined" if joined else "not in", F("s", 30), 14)):
        tw = d.textlength(txt, font=fnt); d.text((cx - tw/2, cy + dy), txt, font=fnt, fill=WHITE)

def route(d, y, a, b, ja, jb, ok, prog):
    x0, x1 = 200, W - 200
    d.line([x0 + 95, y, x1 - 95, y], fill=LEAF if ok else GREY, width=8)
    node(d, x0, y, a, ja); node(d, x1, y, b, jb)
    plane(d, x0 + 120 + (x1 - x0 - 240) * prog, y - 70, 40, WHITE)
    lbl = "Offsetting applies" if ok else "No offsetting"
    fnt = F("b", 46); tw = d.textlength(lbl, font=fnt)
    d.text(((W - tw)/2, y + 120), lbl, font=fnt, fill=LEAF if ok else (251, 191, 36))

SCENES = [
    (4.5, "hook", None),
    (5.0, "text", dict(title="Route-based scheme", lines=["A route is covered only if", "BOTH countries on it", "take part in CORSIA."], icon="globe")),
    (6.0, "routes", None),
    (5.0, "text", dict(title="Small emitters", lines=["Operators emitting", "10,000 tonnes CO₂ a year", "or less on international", "flights are exempt."], icon="plane")),
    (5.0, "text", dict(title="Also exempt", lines=["Aircraft up to 5,700 kg", "max take-off mass", "Humanitarian, medical and", "firefighting flights"], icon="plane")),
    (5.0, "text", dict(title="From 2027", lines=["Phase 2 widens coverage,", "but LDCs, SIDS and LLDCs", "stay exempt unless", "they volunteer."], icon="globe")),
    (4.5, "take", dict(title="Key takeaway", lines=["Coverage depends on", "the route, not just", "the airline."])),
    (5.5, "end", None),
]

def text_block(d, lines, y, fnt, col=WHITE, gap=18):
    for ln in lines:
        tw = d.textlength(ln, font=fnt)
        d.text(((W - tw)/2, y), ln, font=fnt, fill=col)
        y += fnt.size + gap
    return y

def draw_scene(kind, p, t, dur):
    im = bg(); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 250, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 220, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        plane(d, W/2 - 300 + 600*min(1, t/3.5), 520, 110, WHITE)
        y = text_block(d, ["Is every international", "flight covered", "by CORSIA?"], 760, F("x", 80), gap=20)
        text_block(d, ["Which airlines and routes", "are covered"], y + 60, F("s", 52), col=LEAF)
    elif kind == "text":
        if p["icon"] == "globe": globe(d, W/2, 560, 190, SKY)
        else: plane(d, W/2, 560, 150, WHITE)
        y = text_block(d, [p["title"]], 860, F("x", 76), col=LEAF)
        text_block(d, p["lines"], y + 50, F("s", 54))
    elif kind == "routes":
        text_block(d, ["How it works"], 280, F("x", 72), col=LEAF)
        prog = min(1, t / (dur - 1))
        route(d, 640, "A", "B", True, True, True, prog)
        route(d, 1160, "A", "C", True, False, False, prog)
        text_block(d, ["Simplified reporting still applies", "on routes that are not covered."], 1500, F("s", 44), col=(203, 213, 225))
    elif kind == "take":
        d.rounded_rectangle([90, 600, W - 90, 1350], radius=48, fill=(13, 110, 120))
        y = text_block(d, [p["title"]], 700, F("b", 56), col=LEAF)
        text_block(d, p["lines"], y + 60, F("x", 80), gap=24)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 7:", "How are offsetting", "requirements calculated?"], y + 100, F("b", 52), gap=16)
    return im

def reel():
    n = 0
    for dur, kind, p in SCENES:
        frames = int(dur * FPS); cache = None
        for i in range(frames):
            t = i / FPS
            if kind in ("hook", "routes") or cache is None:
                cache = draw_scene(kind, p, t, dur)
            fade = min(1, t / 0.5, (dur - t) / 0.4)
            fr = Image.blend(Image.new("RGB", (W, H), (8, 47, 73)), cache, max(0, fade)) if fade < 1 else cache
            fr.save(os.path.join(TMP, f"f{n:05d}.png")); n += 1
    out = os.path.join(OUT, "corsia_ep06_coverage.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-i", os.path.join(TMP, "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", out], check=True)

if __name__ == "__main__":
    flyer(); reel()
