"""Build media for 2026-12-23 (Wednesday).
1) DS Technoverse checklist (1080x1350): Water & Effluent Modelling, angle: who needs it.
2) CORSIA Learning Series Ep 21 reel (1080x1920, no audio): Full vs conditional programme approval.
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
        tw = d.textlength(ln, font=fnt); assert tw < 980, (ln, tw)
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


PANEL, PANEL2 = (13, 110, 120), (30, 58, 110)
SLATE = (100, 116, 139)

def rows(d, t, items, y0, step, panel, size=50, h=140, delay=0.6):
    """Numbered rows that slide in one after another."""
    for i, (a, c) in enumerate(items):
        k = ease(t, 0.3 + i*delay)
        if k <= 0.02: continue
        yy = y0 + i*step; dx = int((1 - k)*W); f = F("s", size)
        assert d.textlength(a, font=f) < 745, (a, d.textlength(a, font=f))
        d.rounded_rectangle([80 + dx, yy, W - 80 + dx, yy + h], radius=36, fill=panel)
        cy = yy + h/2
        d.ellipse([112 + dx, cy - 38, 188 + dx, cy + 38], fill=c)
        ctext(d, 150 + dx, cy - 30, str(i + 1), F("x", 50), NAVY)
        d.text((218 + dx, cy - size*0.62), a, font=f, fill=WHITE)


AMBER = (251, 191, 36)

# ---------------- 1. DS Technoverse checklist ----------------
def ds_checklist(out):
    w, h = 1080, 1350
    im = grad(w, h, (12, 30, 66), (23, 37, 84)); d = ImageDraw.Draw(im)
    for i, (dx, dy) in enumerate([(870, 150), (950, 120), (1010, 165)]):
        drop(d, dx, dy, 26, SKY if i != 1 else MINT)
    d.text((70, 70), "DS TECHNOVERSE", font=F("x", 46), fill=MINT)
    d.text((70, 132), "Water & Effluent Modelling", font=F("s", 34), fill=(219, 234, 254))
    y = 220
    for ln in ["Who needs water &", "effluent modelling?"]:
        assert d.textlength(ln, font=F("x", 72)) < 940, ln
        d.text((70, y), ln, font=F("x", 72), fill=WHITE); y += 86
    d.text((70, y + 8), "It is worth a look if you are:", font=F("s", 36), fill=GREY)
    y += 78
    pts = ["An industry with effluent discharge",
           "Planning a new or bigger discharge point",
           "An EIA consultant on a water baseline",
           "Choosing between treatment options",
           "Discharging to a river, lake or drain",
           "Asked how far your effluent travels"]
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

# ---------------- 2. CORSIA Ep 21 reel ----------------
EP = "Ep 21"
C_SCENES = [(4.5, "hook", None, True), (5.0, "who", None, True), (5.5, "full", None, True),
            (5.5, "cond", None, True), (5.0, "defer", None, True), (5.0, "scope", None, True),
            (4.0, "take", None, False), (5.0, "end", None, False)]

def card(d, t, title, col, lines, y0=420):
    k = ease(t, 0.1, 0.7); off = int((1-k)*80)
    d.rounded_rectangle([100, y0 + off, W - 100, y0 + 200 + off], radius=50, fill=col)
    sz = 92
    while d.textlength(title, font=F("x", sz)) > 800: sz -= 4
    ctext(d, W/2, y0 + 100 - sz*0.62 + off, title, F("x", sz), NAVY)
    if t > 1.0:
        return text_block(d, lines, y0 + 320, F("s", 60), gap=26)
    return y0 + 320

def c_draw(kind, p, t):
    im = grad(W, H, (6, 78, 99), (8, 47, 73)); d = ImageDraw.Draw(im)
    d.text((80, 90), "CORSIA Learning Series", font=F("s", 40), fill=SKY)
    d.rounded_rectangle([W - 270, 78, W - 80, 148], radius=35, fill=TEAL)
    d.text((W - 245, 88), EP, font=F("b", 44), fill=WHITE)
    if kind == "hook":
        k = ease(t, 0.1, 1.2)
        globe(d, W/2, 560, 190, SKY)
        a = math.pi*(1.1 + 0.8*k)
        plane(d, W/2 + 260*math.cos(a), 560 + 120*math.sin(a), 60, WHITE)
        y = text_block(d, ["Approved or", "conditionally", "approved?"], 860, F("x", 100), gap=24)
        text_block(d, ["Why it matters for your credits"], y + 50, F("s", 54), col=LEAF)
    elif kind == "who":
        text_block(d, ["Who decides?"], 330, F("x", 84))
        d.rounded_rectangle([80, 500, W - 80, 1250], radius=44, fill=PANEL)
        if t > 0.6:
            text_block(d, ["The ICAO Council", "approves programmes", "for each compliance", "period, on advice from", "its Technical Advisory", "Body (TAB)."], 570, F("s", 60), gap=22)
        if t > 2.2:
            text_block(d, ["2021-23  |  2024-26  |  2027-29"], 1350, F("b", 52), col=LEAF)
    elif kind == "full":
        y = card(d, t, "Approved", LEAF, ["The programme can supply", "CORSIA Eligible Emissions", "Units for that period,", "within its approved scope."])
        if t > 2.2:
            text_block(d, ["Some follow-up actions", "may still be reviewed later."], y + 60, F("s", 50), col=GREY)
    elif kind == "cond":
        y = card(d, t, "Conditionally approved", AMBER, ["Approval depends on", "further actions, such as", "updated procedures,", "by a set deadline."])
        if t > 2.2:
            text_block(d, ["Units may not be usable", "until conditions are met."], y + 60, F("s", 50), col=GREY)
    elif kind == "defer":
        y = card(d, t, "Not yet", (148, 163, 184), ["Some applicants are only", "partly consistent with", "the criteria. Decisions", "wait; they can reapply."])
    elif kind == "scope":
        y = card(d, t, "Check the scope", SKY, ["Even approved programmes", "can exclude some activity", "types, methods or project", "sizes from CORSIA."])
        if t > 2.2:
            text_block(d, ["Host country authorization", "still applies."], y + 60, F("s", 50), col=GREY)
    elif kind == "take":
        d.rounded_rectangle([80, 540, W - 80, 1360], radius=48, fill=PANEL)
        y = text_block(d, ["Key takeaway"], 630, F("b", 56), col=LEAF)
        text_block(d, ["Check status,", "period and scope", "on ICAO's current", "list before you buy."], y + 70, F("x", 80), gap=30)
    elif kind == "end":
        globe(d, W/2, 470, 150, SKY); plane(d, W/2, 470, 70, WHITE)
        y = text_block(d, ["CORSIA Carbon Credit"], 720, F("x", 72))
        y = text_block(d, ["corsiacarboncredit.in", "+91 80857 78977", "dstechnoverse@gmail.com"], y + 40, F("s", 54), col=SKY, gap=26)
        d.rounded_rectangle([80, y + 70, W - 80, y + 340], radius=40, fill=TEAL)
        text_block(d, ["Follow for Ep 22:", "Programme scope: what's", "in and what's out"], y + 100, F("b", 52), gap=16)
    return im

if __name__ == "__main__":
    ds_checklist(os.path.join(OUT, "ds_checklist_water_effluent_who_needs_it.png"))
    render(C_SCENES, c_draw, os.path.join(OUT, "corsia_ep21_full_vs_conditional.mp4"), (8, 47, 73))
