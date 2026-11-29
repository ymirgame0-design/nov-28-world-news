#!/usr/bin/env python3
"""Draw entry.png: one image summing up world news of Saturday 28 Nov 2026.
Deterministic: no RNG, no clock, same bytes every run.
Each panel is painted into its own sub-image then pasted, so nothing bleeds.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
INK   = (18, 20, 26)
PAPER = (241, 236, 224)
RED   = (176, 34, 40)
GOLD  = (238, 196, 30)
COAL  = (26, 30, 40)
CREAM = (255, 244, 222)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(sz, bold=True):
    return ImageFont.truetype(FD if bold else FR, sz)

img = Image.new("RGB", (W, H), PAPER)
top = ImageDraw.Draw(img)

def txt(dr, x, y, s, sz=20, fill=INK, bold=True, anchor="la"):
    dr.text((x, y), s, font=font(sz, bold), fill=fill, anchor=anchor)

# ---------------- masthead ----------------
txt(top, 36, 24, "THE WORLD", 50, INK)
txt(top, 38, 84, "SATURDAY 28 NOVEMBER 2026   ·   ONE DAY, SIX STORIES", 18, (104, 92, 76), False)
top.line([(36, 116), (W - 36, 116)], fill=INK, width=4)
top.line([(36, 124), (W - 36, 124)], fill=INK, width=1)

def panel(box, label):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sub = Image.new("RGB", (w, h), COAL)
    dr = ImageDraw.Draw(sub)
    dr.rectangle((0, 0, w, 30), fill=(38, 42, 54))
    txt(dr, 13, 7, label, 15, (255, 232, 190))
    def stamp():
        img.paste(sub, (x0, y0))
    return sub, dr, w, h, stamp

# ============ P1: Myanmar strikes on a wedding and a school ============
B1 = (36, 150, 500, 492)
sub, dr, w, h, stamp = panel(B1, "MYANMAR  ·  WEDDING AND SCHOOL HIT")
CAP1 = h - 62
for i in range(30, CAP1):
    t = (i - 30) / (CAP1 - 30)
    dr.line([(0, i), (w, i)], fill=(int(96 + 66 * t), int(48 + 40 * t), int(24 + 20 * t)))
# sun disc, low and hazy
for k in range(6, 0, -1):
    dr.ellipse((250 - k * 9, 92 - k * 9, 250 + k * 9, 92 + k * 9),
               fill=(int(214 - k * 6), int(150 - k * 8), int(60 - k * 4)))
# palm silhouettes
def palm(px, base, ht, lean):
    dr.line([(px, base), (px + lean, base - ht)], fill=(22, 16, 14), width=7)
    tipx, tipy = px + lean, base - ht
    for ang, ln in ((-70, 44), (-35, 50), (0, 46), (35, 48), (70, 42)):
        a = math.radians(ang)
        dr.line([(tipx, tipy), (tipx + math.cos(a) * ln, tipy + math.sin(a) * ln)],
                fill=(22, 16, 14), width=5)
for px, base, ht, lean in ((44, CAP1 - 26, 108, 14), (96, CAP1 - 30, 84, -12), (410, CAP1 - 24, 118, 16)):
    palm(px, base, ht, lean)
# wedding pavilion, torn
pav_x, pav_y = 150, CAP1 - 96
dr.polygon([(pav_x - 56, pav_y + 26), (pav_x + 56, pav_y + 26),
            (pav_x + 40, pav_y + 96), (pav_x - 40, pav_y + 96)], fill=(240, 232, 214))
dr.polygon([(pav_x - 70, pav_y + 30), (pav_x, pav_y - 34), (pav_x + 70, pav_y + 30)],
           fill=(178, 34, 40))
dr.rectangle((pav_x - 16, pav_y + 58, pav_x + 16, pav_y + 96), fill=(70, 34, 28))
dr.polygon([(pav_x + 40, pav_y + 96), (pav_x + 92, pav_y + 96), (pav_x + 84, pav_y + 54),
            (pav_x + 56, pav_y + 62)], fill=(46, 34, 30))
# school building, collapsed corner
sch_x = 300
dr.rectangle((sch_x, pav_y + 18, sch_x + 118, CAP1 - 26), fill=(206, 200, 190))
for r_ in range(3):
    for c_ in range(4):
        wx = sch_x + 12 + c_ * 26
        wy = pav_y + 32 + r_ * 26
        dr.rectangle((wx, wy, wx + 14, wy + 14), fill=(52, 60, 74))
dr.polygon([(sch_x + 78, pav_y + 18), (sch_x + 118, pav_y + 18), (sch_x + 118, CAP1 - 26),
            (sch_x + 96, CAP1 - 26)], fill=(60, 50, 44))
# smoke columns
for cx, cy, rad in ((196, 128, 30), (352, 140, 26)):
    for k in range(7):
        rr = rad + k * 7
        dr.ellipse((cx - rr, cy - rr * 0.6 - k * 10, cx + rr, cy + rr * 0.6 - k * 10),
                   fill=(int(52 + k * 5), int(48 + k * 5), int(48 + k * 5)))
dr.rectangle((0, CAP1, w, h), fill=(14, 16, 24))
txt(dr, 12, CAP1 + 6, "DOZENS KILLED", 26, CREAM)
txt(dr, 12, CAP1 + 37, "jets hit a wedding venue and a school", 12, (255, 178, 140), False)
stamp()

# ============ P2: Iran war reaches Kuwait and Isfahan ============
B2 = (516, 150, 988, 492)
sub, dr, w, h, stamp = panel(B2, "IRAN  ·  A DRONE, A MONUMENT, A WAR")
CAP2 = h - 62
for i in range(30, CAP2):
    t = (i - 30) / (CAP2 - 30)
    dr.line([(0, i), (w, i)], fill=(int(28 + 52 * t), int(24 + 26 * t), int(48 + 30 * t)))
# low skyline fills the dead upper-left space
for sx, sh in ((10, 46), (46, 74), (86, 40), (214, 62), (256, 88), (300, 50)):
    dr.rectangle((sx, CAP2 - 40 - sh, sx + 34, CAP2 - 40), fill=(20, 22, 32))
# Isfahan dome + minarets, cracked
def dome(cx, base, r_, col):
    dr.ellipse((cx - r_, base - r_ * 2, cx + r_, base - 4), fill=col)
    dr.rectangle((cx - r_, base - r_ - 2, cx + r_, base), fill=col)
    dr.polygon([(cx, base - r_ * 2 - 22), (cx - 7, base - r_ * 2), (cx + 7, base - r_ * 2)],
               fill=(212, 178, 96))
dome(120, CAP2 - 24, 52, (96, 140, 150))
for mx in (52, 190):
    dr.rectangle((mx - 10, CAP2 - 130, mx + 10, CAP2 - 24), fill=(120, 156, 162))
    dr.ellipse((mx - 13, CAP2 - 148, mx + 13, CAP2 - 122), fill=(212, 178, 96))
# crack across the dome
dr.line([(104, CAP2 - 96), (118, CAP2 - 76), (110, CAP2 - 52), (128, CAP2 - 30)],
        fill=(24, 22, 28), width=4)
# drone over the water, angled
dcx, dcy = 330, 96
dr.polygon([(dcx - 34, dcy), (dcx + 34, dcy), (dcx + 26, dcy + 10), (dcx - 26, dcy + 10)],
           fill=(178, 188, 206))
dr.line([(dcx - 60, dcy - 6), (dcx + 8, dcy + 2)], fill=(150, 160, 180), width=4)
dr.line([(dcx + 18, dcy + 2), (dcx + 78, dcy - 10)], fill=(150, 160, 180), width=4)
dr.ellipse((dcx - 64, dcy - 14, dcx - 46, dcy + 2), fill=(206, 214, 228))
dr.ellipse((dcx + 72, dcy - 18, dcx + 90, dcy - 2), fill=(206, 214, 228))
# impact flash and sea
for k in range(8, 0, -1):
    dr.ellipse((dcx - 26 - k * 5, CAP2 - 74 - k * 4, dcx + 26 + k * 5, CAP2 - 40 + k * 3),
               fill=(int(250 - k * 10), int(150 - k * 12), int(50 + k * 4)))
for i in range(CAP2 - 40, CAP2):
    t = (i - (CAP2 - 40)) / 40
    dr.line([(0, i), (w, i)], fill=(int(20 + 18 * t), int(34 + 26 * t), int(62 + 30 * t)))
# strait marker
dr.rectangle((w - 108, 44, w - 14, 78), fill=(98, 86, 72))
txt(dr, w - 61, 60, "HORMUZ", 13, (255, 238, 200), anchor="mm")
dr.rectangle((0, CAP2, w, h), fill=(10, 14, 24))
txt(dr, 12, CAP2 + 6, "IRAN-BUILT DRONE KILLS TWO ITALIANS", 20, CREAM)
txt(dr, 12, CAP2 + 32, "strike in Kuwait  ·  Isfahan monuments damaged", 12, (255, 206, 150), False)
stamp()

# ============ P3: Spain votes ============
B3 = (36, 508, 500, 850)
sub, dr, w, h, stamp = panel(B3, "SPAIN  ·  GENERAL ELECTION")
CAP3 = h - 52
dr.rectangle((0, 30, w, CAP3), fill=(246, 244, 236))
dr.rectangle((0, 30, w, 50), fill=RED)
dr.rectangle((0, 50, w, 68), fill=GOLD)
dr.rectangle((0, 68, w, 78), fill=RED)
txt(dr, 14, 86, "SPAIN VOTES", 30, (36, 30, 26))
txt(dr, 14, 122, "Sanchez in a tight race  ·  polls close tonight", 14, (100, 84, 64), False)
# ballot box
bx, by, bw, bh = 36, 210, 156, 92
dr.rectangle((bx, by, bx + bw, by + bh), fill=(152, 162, 178), outline=(66, 74, 88), width=3)
dr.rectangle((bx, by, bx + bw, by + 20), fill=(178, 186, 200))
dr.rectangle((bx + 30, by + 6, bx + bw - 30, by + 14), fill=(36, 40, 52))
dr.polygon([(bx + 42, by - 52), (bx + 114, by - 52), (bx + 114, by + 8), (bx + 42, by + 8)],
           fill=(252, 250, 244), outline=(122, 122, 130))
dr.line([(bx + 54, by - 30), (bx + 102, by - 30)], fill=(126, 130, 142), width=3)
dr.line([(bx + 54, by - 14), (bx + 94, by - 14)], fill=(126, 130, 142), width=3)
dr.line([(bx + 58, by - 40), (bx + 70, by - 28), (bx + 100, by - 46)], fill=(34, 120, 62), width=5)
# queue of voters
for i in range(6):
    px = 254 + (i % 3) * 52
    py = 190 + (i // 3) * 52
    dr.ellipse((px - 8, py - 34, px + 8, py - 18), fill=(58, 64, 78))
    dr.line([(px, py - 16), (px, py + 2)], fill=(58, 64, 78), width=8)
    dr.line([(px, py + 2), (px - 8, py + 24)], fill=(58, 64, 78), width=6)
    dr.line([(px, py + 2), (px + 8, py + 24)], fill=(58, 64, 78), width=6)
# regional flags note
# live results strip fills the empty lower half
strip_y = 356
dr.rectangle((14, strip_y, w - 14, strip_y + 74), fill=(232, 228, 216))
txt(dr, 26, strip_y + 8, "AS IT STANDS", 15, (70, 66, 60))
bars = [("PP", 0.34, (52, 108, 178)), ("PSOE", 0.31, (196, 44, 48)),
        ("VOX", 0.19, (58, 132, 74)), ("SUMAR", 0.11, (146, 66, 156))]
bxx = 26
for name, frac, col in bars:
    bh_ = int(frac * 96)
    dr.rectangle((bxx, strip_y + 34, bxx + 26, strip_y + 34 + bh_), fill=col)
    txt(dr, bxx + 13, strip_y + 64, name, 10, (60, 56, 52), anchor="ma", bold=False)
    bxx += 62
txt(dr, w - 26, strip_y + 8, "polls", 12, (120, 112, 100), anchor="ra", bold=False)
txt(dr, 250, 286, "VOTERS QUEUE", 17, (70, 66, 60))
txt(dr, 250, 310, "350 seats  ·  turnout the story", 12, (110, 100, 88), False)
dr.rectangle((0, CAP3, w, h), fill=(246, 244, 236))
dr.line([(12, CAP3), (w - 12, CAP3)], fill=(214, 206, 194), width=1)
txt(dr, 14, CAP3 + 16, "PP and Vox need each other  ·  all eyes on Madrid", 15, RED)
stamp()

# ============ P4: Elsewhere ============
B4 = (516, 508, 988, 850)
sub, dr, w, h, stamp = panel(B4, "ELSEWHERE  ·  IN BRIEF")
dr.rectangle((0, 30, w, h), fill=(246, 244, 236))
items = [
    ("FALKLAND ISLANDS", "tribunal rejects Argentina's bid to halt Sea Lion drilling"),
    ("WASHINGTON / BEIJING", "Trump embraces Xi and Huang as the AI race hardens"),
    ("ISRAEL", "Netanyahu and Eisenkot meet to break the election deadlock"),
    ("TAIPEI", "opposition fends off a Beijing critic to hold the mayoralty"),
    ("UNITED STATES", "measles deaths at a historic low, but elimination lost"),
]
yy = 46
for head, sub_ in items:
    dr.ellipse((14, yy + 5, 23, yy + 14), fill=RED)
    txt(dr, 33, yy, head, 16, (30, 32, 40))
    txt(dr, 33, yy + 20, sub_, 12, (98, 94, 88), False)
    dr.line([(14, yy + 48), (w - 14, yy + 48)], fill=(216, 210, 198), width=1)
    yy += 56
stamp()

# ---------------- footer ticker ----------------
top.rectangle((36, 872, W - 36, 978), fill=INK)
txt(top, 52, 884, "WEDDINGS  ·  DRONES  ·  BALLOTS", 27, (255, 236, 196))
txt(top, 52, 926, "Myanmar strikes a school   |   Kuwait drone made in Iran   |   Spain to the polls",
    15, (198, 202, 214), False)
txt(top, W - 52, 940, "28.11.2026", 21, (255, 236, 196), anchor="ra")

out = os.environ.get("OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"))
img.save(out, format="PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes", img.size)
