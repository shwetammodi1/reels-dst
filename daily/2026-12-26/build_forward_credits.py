"""Extra post 2026-12-26: CORSIA forward credits infographic (1080x1350) for CORSIA Instagram.
Usage: python3 build_forward_credits.py <out_dir>
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(FD + {"r": "Inter-Regular.otf", "s": "Inter-SemiBold.otf", "b": "Inter-Bold.otf", "x": "Inter-ExtraBold.otf"}[w], s)
W, H = 1080, 1350
TEAL, SKY, LEAF, WHITE, NAVY, MINT = (20,184,166), (56,189,248), (74,222,128), (255,255,255), (15,23,42), (45,212,191)
im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
for y in range(H):
    t = y/(H-1); d.line([(0,y),(W,y)], fill=tuple(int(a+(b-a)*t) for a,b in zip((8,47,73),(6,78,59))))
def wrap(text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        s = (cur+" "+w).strip()
        if d.textlength(s, font=f) <= maxw: cur = s
        else: out.append(cur); cur = w
    return out + [cur]
d.text((70, 60), "CORSIA CARBON CREDIT", font=F("x", 40), fill=MINT)
# calendar + arrow icon
d.rounded_rectangle([850, 50, 1010, 190], radius=16, outline=SKY, width=7)
d.rectangle([850, 50, 1010, 85], fill=SKY)
d.line([880, 140, 975, 140], fill=LEAF, width=8); d.polygon([(975,122),(1000,140),(975,158)], fill=LEAF)
y = 130
for ln in ["CORSIA forward credits:", "buy now, delivered later"]:
    f = F("x", 62 if ln.startswith("CORSIA") else 54)
    assert d.textlength(ln, font=f) < 780 or y > 150, ln
    d.text((70, y), ln, font=f, fill=WHITE); y += 78
y += 75
pts = [("What", "Agree today to buy CORSIA-eligible units that are delivered later, on set terms."),
       ("Why", "First Phase (2024-2026) supply is limited. Units must be cancelled by 31 Jan 2028."),
       ("Check", "At delivery: approved programme, eligible unit dates, host country authorization."),
       ("Risk", "A project can deliver fewer units than planned, or authorization can be delayed."),
       ("Protect", "Replacement terms, authorization insurance, and volume spread across projects.")]
for i, (tag, txt) in enumerate(pts):
    f = F("s", 31); lines = wrap(txt, f, 700); h = 40 + len(lines)*42
    d.rounded_rectangle([60, y, W-60, y+h], radius=24, fill=(13, 70, 90))
    d.rounded_rectangle([82, y+20, 232, y+72], radius=26, fill=TEAL)
    ft = F("x", 30); d.text((157 - d.textlength(tag, font=ft)/2, y+28), tag, font=ft, fill=NAVY)
    yy = y + 20
    for ln in lines:
        assert d.textlength(ln, font=f) <= 700, ln
        d.text((260, yy), ln, font=f, fill=WHITE); yy += 42
    y += h + 18
assert y < H - 150, y
d.rectangle([0, H-130, W, H], fill=TEAL)
d.text((70, H-112), "corsiacarboncredit.in", font=F("b", 42), fill=NAVY)
d.text((70, H-58), "WhatsApp +91 80857 78977  |  dstechnoverse@gmail.com", font=F("s", 30), fill=NAVY)
im.save(os.path.join(OUT, "corsia_forward_credits.png"))
