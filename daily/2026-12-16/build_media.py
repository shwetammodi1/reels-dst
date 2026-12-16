"""Build media for 2026-12-16 (Wednesday).
1) DS Technoverse checklist (1080x1350 PNG): Data Analytics & Statistical Research, angle: who needs it.
2) CORSIA Learning Series Ep 14 reel (1080x1920, 45 s, no audio): carbon credit due diligence.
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

# ---------------- 1. DS Technoverse checklist ----------------
def ds_checklist(out):
    w, h = 1080, 1350
    im = grad(w, h, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    for i, bh in enumerate([50, 85, 70, 125]):
        x = 850 + i*42
        d.rounded_rectangle([x, 195 - bh, x + 30, 195], radius=6, fill=MINT if i == 3 else SKY)
    d.text((70, 70), "DS TECHNOVERSE", font=F("x", 46), fill=MINT)
    d.text((70, 132), "Data Analytics & Statistical Research", font=F("s", 34), fill=(219, 234, 254))
    y = 220
    for ln in ["Who needs data", "analytics support?"]:
        d.text((70, y), ln, font=F("x", 72), fill=WHITE); y += 86
    d.text((70, y + 8), "It may be time to ask for help if:", font=F("s", 36), fill=GREY)
    y += 78
    pts = ["Business reports take days to prepare",
           "Two reports show two different numbers",
           "Survey data is collected but not analysed",
           "Your thesis needs the right statistical test",
           "An NGO needs to show project impact",
           "Decisions rest on guesswork, not data"]
    for i, p in enumerate(pts, 1):
        d.rounded_rectangle([70, y, w - 70, y + 104], radius=22, fill=(30, 52, 104))
        d.ellipse([92, y + 22, 152, y + 82], fill=TEAL)
        s = str(i); f = F("x", 36); d.text((122 - d.textlength(s, font=f)/2, y + 30), s, font=f, fill=WHITE)
        f = F("s", 38); assert d.textlength(p, font=f) < w - 70 - 200, p
        d.text((180, y + 29), p, font=f, fill=WHITE)
        y += 118
    d.rectangle([0, h - 140, w, h], fill=TEAL)
    d.text((70, h - 120), "dstechnoverse.com", font=F("b", 42), fill=NAVY)
    d.text((70, h - 64), "Call / WhatsApp +91 80857 78977  |  Indore, MP", font=F("s", 34), fill=NAVY)
    im.save(out)

# ---------------- 2. CORSIA Ep 14 reel ----------------
EP = "Ep 14"
C_SCENES = [
    (4.5, "hook", None, True),
    (5.0, "step", dict(ch="1", title="Programme and project", lines=["Is the programme on", "ICAO's eligible list, and", "is this project type", "within its scope?"]), False),
    (5.5, "step", dict(ch="2", title="Vintage", lines=["First phase: reductions", "from 1 Jan 2021 to", "31 Dec 2026, from activities", "that began crediting in", "2016 or later."]), False),
    (5.5, "step", dict(ch="3", title="Host country letter", lines=["Is there a Letter of", "Authorization for CORSIA?", "It helps prevent", "double claiming."]), False),
    (5.0, "step", dict(ch="4", title="Registry record", lines=["Find the units in the", "programme's registry.", "Look for the CORSIA", "eligibility label."]), False),
    (5.0, "step", dict(ch="5", title="Unit status", lines=["Are the units issued", "and active? Cancelled", "units cannot be", "used again."]), False),
    (4.5, "step", dict(ch="6", title="Keep the evidence", lines=["Save the project, registry", "and authorization", "documents on file."]), False),
    (4.5, "take", None, False),
    (5.5, "end", None, False),
]

def lens(d, cx, cy, r):
    d.line([cx + r*0.7, cy + r*0.7, cx + r*1.7, cy + r*1.7], fill=WHITE, width=34)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE, width=16)

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        for k in range(3): ton(d, W/2 - 260 + k*260, 480, 100)
        lens(d, W/2 - 260 + 520*min(1, t/3.5), 480, 140)
        y = text_block(d, ["What should you", "check before", "buying a", "carbon credit?"], 790, F("x", 84), gap=20)
        text_block(d, ["6 due diligence checks", "for CORSIA buyers"], y + 60, F("s", 54), col=LEAF)
    elif kind == "step":
        badge(d, p["ch"], 500, TEAL)
        y = text_block(d, wrap(d, p["title"], F("x", 68), 920), 680, F("x", 68), col=LEAF, gap=14)
        text_block(d, p["lines"], y + 50, F("s", 58), gap=22)
    elif kind == "take":
        d.rounded_rectangle([90, 560, W - 90, 1330], radius=48, fill=(13, 110, 120))
        y = text_block(d, ["Key takeaway"], 650, F("b", 56), col=LEAF)
        text_block(d, ["Check eligibility", "unit by unit, not", "just by the name", "of the programme."], y + 60, F("x", 76), gap=26)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([90, y + 70, W - 90, y + 330], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 15:", "Common myths about", "carbon credits and CORSIA"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    ds_checklist(os.path.join(OUT, "ds_checklist_data_analytics_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep14_due_diligence.mp4"), (8, 47, 73))
