"""Build media for 2026-12-11 (Friday).
1) DS Technoverse flyer (1080x1080): Socio-Economic Surveys & Statistical Analysis, angle: problem -> solution.
2) CORSIA Learning Series Ep 9 reel (1080x1920, ~41 s, no audio): what makes a carbon credit CORSIA-eligible.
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
    # clipboard + bar chart icon
    cx, cy = 900, 240
    d.rounded_rectangle([cx - 85, cy - 95, cx + 85, cy + 105], radius=18, fill=LIGHT)
    d.rounded_rectangle([cx - 40, cy - 115, cx + 40, cy - 80], radius=10, fill=MINT)
    for k, hh in enumerate([50, 95, 70, 130]):
        x = cx - 62 + k * 34
        d.rectangle([x, cy + 80 - hh, x + 22, cy + 80], fill=(37, 99, 235) if k != 3 else MINT)
    d.line([(cx - 68, cy + 82), (cx + 68, cy + 82)], fill=NAVY, width=4)
    d.text((70, 70), "DS TECHNOVERSE", font=F("x", 40), fill=MINT)
    d.text((70, 122), "Socio-Economic Surveys & Statistics", font=F("s", 30), fill=LIGHT)
    y = 220
    for ln in wrap(d, "Survey data you can stand behind", F("x", 68), 700):
        d.text((70, y), ln, font=F("x", 68), fill="white"); y += 82
    y += 40
    pts = ["Structured questionnaires and sampling",
           "Statistical analysis, tables and charts",
           "For EIA projects, NGOs and govt. schemes"]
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
    im.save(os.path.join(OUT, "ds_flyer_socio_economic_surveys.png"))

# ---------------- 2. CORSIA Ep 8 reel ----------------
W, H, FPS = 1080, 1920, 30
TEAL, SKY, LEAF, WHITE, GREY = (20, 184, 166), (56, 189, 248), (74, 222, 128), (255, 255, 255), (203, 213, 225)
EP = "Ep 9"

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
    (5.0, "rule", None),
    (5.5, "step", dict(ch="1", title="ICAO checks the programme", lines=["The Technical Advisory", "Body (TAB) assesses", "carbon credit programmes", "against ICAO criteria."])),
    (5.0, "step", dict(ch="2", title="The Council approves", lines=["The ICAO Council decides", "which programmes and", "units are eligible,", "phase by phase."])),
    (5.5, "dates", None),
    (5.5, "step", dict(ch="3", title="Host country sign-off", lines=["For 2024-2026, most units", "need the host country's", "authorization for CORSIA,", "to avoid double-claiming."])),
    (4.5, "take", dict(title="Key takeaway", lines=["Eligibility is set", "by ICAO, not by", "the seller's label."])),
    (5.5, "end", None),
]

def draw_scene(kind, p, t, dur):
    im = bg(); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 250, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 220, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        plane(d, W/2 - 300 + 600*min(1, t/3.5), 520, 110, WHITE)
        y = text_block(d, ["Can any carbon", "credit be used", "for CORSIA?"], 760, F("x", 84), gap=20)
        text_block(d, ["No. Here is what", "makes one eligible."], y + 60, F("s", 56), col=LEAF)
    elif kind == "rule":
        text_block(d, ["Not every credit counts"], 330, F("x", 70), col=LEAF)
        # two blocks: generic credit vs CORSIA eligible
        for i, (lab, ok) in enumerate([("Any carbon credit", False), ("CORSIA-eligible unit", True)]):
            if t > 0.4 + i * 1.0:
                y = 560 + i * 420
                d.rounded_rectangle([110, y, W - 110, y + 330], radius=36, fill=(13, 110, 120), outline=LEAF if ok else GREY, width=6)
                d.rounded_rectangle([170, y + 85, 330, y + 245], radius=20, fill=LEAF if ok else GREY)
                d.text((205, y + 120), "1t", font=F("x", 70), fill=(8, 47, 73))
                lines = wrap(d, lab, F("b", 54), 520)
                ty = y + 165 - len(lines) * 34
                for ln in lines:
                    d.text((380, ty), ln, font=F("b", 54), fill=WHITE); ty += 68
                mark = "✓" if ok else "?"
                d.text((W - 210, y + 110), mark, font=F("x", 90), fill=LEAF if ok else GREY)
        text_block(d, ["Airlines can only cancel", "eligible units"], 1440, F("s", 54))
    elif kind == "step":
        letter_badge(d, p["ch"], 520)
        y = text_block(d, wrap(d, p["title"], F("x", 72), 900), 700, F("x", 72), col=LEAF, gap=14)
        text_block(d, p["lines"], y + 50, F("s", 56))
    elif kind == "dates":
        text_block(d, ["First phase (2024-2026)", "date rules"], 280, F("x", 68), col=LEAF, gap=14)
        rows = [("Project's first crediting", "period from 1 Jan 2016"), ("Emission reductions", "from 2021 to 2026")]
        y = 560
        for i, (a, b) in enumerate(rows):
            if t > 0.4 + i * 0.9:
                d.rounded_rectangle([100, y, W - 100, y + 250], radius=32, fill=(13, 110, 120))
                text_block(d, [a], y + 45, F("s", 50))
                text_block(d, [b], y + 125, F("x", 58), col=LEAF)
            y += 300
        text_block(d, ["Plus each programme's own", "conditions in ICAO's list"], y + 40, F("r", 48), col=GREY, gap=12)
    elif kind == "take":
        d.rounded_rectangle([90, 600, W - 90, 1350], radius=48, fill=(13, 110, 120))
        y = text_block(d, [p["title"]], 700, F("b", 56), col=LEAF)
        text_block(d, p["lines"], y + 60, F("x", 80), gap=24)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 10:", "Approved programmes", "and registries"], y + 100, F("b", 52), gap=16)
    return im

def text_block_x(d, s, cx, y, fnt, col=WHITE):
    d.text((cx - d.textlength(s, font=fnt)/2, y), s, font=fnt, fill=col)

def reel():
    n = 0
    for dur, kind, p in SCENES:
        frames = int(dur * FPS); cache = None
        for i in range(frames):
            t = i / FPS
            if kind in ("hook", "rule", "dates") or cache is None:
                cache = draw_scene(kind, p, t, dur)
            fade = min(1, t / 0.5, (dur - t) / 0.4)
            fr = Image.blend(Image.new("RGB", (W, H), (8, 47, 73)), cache, max(0, fade)) if fade < 1 else cache
            fr.save(os.path.join(TMP, f"f{n:05d}.png")); n += 1
    out = os.path.join(OUT, "corsia_ep09_eligibility.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-i", os.path.join(TMP, "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", out], check=True)

if __name__ == "__main__":
    flyer(); reel()
