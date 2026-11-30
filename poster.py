#!/usr/bin/env python3
"""Build the v2 news-image poster: 'THE WORLD IN ONE DAY' infographic.

1024x1024 PNG, cream paper, date hero, Spain parliament chart, 12 numbered
story tiles, numbered long tail, audit footer. Text is rendered with PIL so
every number and label is exact (no AI-image text garbling).
"""
from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
CREAM = (246, 241, 229)
PAPER = (255, 253, 248)
INK = (17, 17, 17)
RED = (166, 25, 46)
BLUE = (29, 78, 216)
GRAY = (107, 114, 128)
BAND = (236, 231, 216)
RULE = (216, 210, 192)
GREEN = (44, 160, 44)
SPAIN_BLUE = (31, 119, 180)
SPAIN_RED = (214, 39, 40)
SPAIN_GRAY = (127, 127, 127)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

F_SERIF_B = font("DejaVuSerif-Bold.ttf", 46)
F_SANS_B = font("DejaVuSans-Bold.ttf", 15)
F_SANS = font("DejaVuSans.ttf", 15)
F_SMALL_B = font("DejaVuSans-Bold.ttf", 12)
F_SMALL = font("DejaVuSans.ttf", 12)
F_TILE_H = font("DejaVuSans-Bold.ttf", 14)
F_TILE_D = font("DejaVuSans.ttf", 11)
F_SRC = font("DejaVuSans.ttf", 10)
F_TINY_B = font("DejaVuSans-Bold.ttf", 10)
F_TINY = font("DejaVuSans.ttf", 10)
F_NUM = font("DejaVuSans-Bold.ttf", 13)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)
MX = 26  # side margin
CW = W - 2 * MX

def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def center(y, text, fnt, fill=INK, x0=0, x1=W):
    w = d.textlength(text, font=fnt)
    d.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)

# ---- top bar ----
d.rectangle([0, 0, W, 32], fill=INK)
center(8, "23 DATED STORIES  ·  17 REGIONS  ·  12 STORY PANELS  ·  ALL HAPPENED OR FIRST REPORTED SUN 29 NOV 2026",
       F_SMALL_B, fill=(255, 255, 255))

# ---- masthead + date hero ----
center(42, "T H E   W O R L D   I N   O N E   D A Y", F_SMALL_B, fill=GRAY)
center(62, "Sunday, 29 November 2026", F_SERIF_B)

# ---- red bar: 3 headlines ----
d.rectangle([MX, 116, W - MX, 144], fill=RED)
center(123, "SPAIN'S RIGHT WINS 186/350 SEATS   ·   IRAN CLAIMS 3 TANKERS HIT MINES IN HORMUZ   ·   ZELENSKYY OFFERS FRONT-LINE CEASEFIRE",
       F_SMALL_B, fill=(255, 255, 255))

# ---- UTC timeline ----
center(152, "THE DAY IN UTC — 11:00 Swiss polls close  ·  15:47 Cygnus XL docks  ·  19:00 Spain polls close  ·  19:17 Rugby FRA 40–34 RSA  ·  21:21 Shenzhou-23 launches  ·  22:00 Davis Cup · Ecuador",
       F_TINY, fill=(60, 60, 60))

# ---- lead row ----
LY = 178
d.line([MX, LY, W - MX, LY], fill=RULE, width=1)

# Left: Spain semicircle donut chart
d.text((MX, LY + 8), "SPAIN — THE LEAD", font=F_SMALL_B, fill=INK)
cx, cy, R, r = MX + 118, LY + 128, 92, 52
segs = [("PP+UPN", 134, SPAIN_BLUE), ("Vox", 52, GREEN), ("PSOE", 116, SPAIN_RED), ("Others", 48, SPAIN_GRAY)]
start = 180.0
for name, seats, col in segs:
    ang = seats / 350.0 * 180.0
    d.pieslice([cx - R, cy - R, cx + R, cy + R], start=start, end=start + ang, fill=col)
    start += ang
# donut hole
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CREAM)
# majority tick at 176/350 -> 90.5 deg from start (straight up)
d.line([cx, cy - R - 4, cx, cy - R + 8], fill=INK, width=2)
center(cy - 34, "186", font("DejaVuSans-Bold.ttf", 28), fill=INK, x0=cx - 60, x1=cx + 60)
center(cy - 2, "of 350", F_TINY_B, fill=INK, x0=cx - 60, x1=cx + 60)
# legend
lx = MX
ly = LY + 152
for name, seats, col in segs:
    d.rectangle([lx, ly + 2, lx + 10, ly + 12], fill=col)
    d.text((lx + 14, ly), f"{name} {seats}", font=F_TINY_B, fill=INK)
    lx += d.textlength(f"{name} {seats}", font=F_TINY_B) + 26
d.text((MX, LY + 168), "~79.5% turnout · majority 176 · Sánchez's 8-year rule ends.", font=F_TINY, fill=(60, 60, 60))

# Right: KPI strip + three to watch
RX = 500
RW = W - MX - RX
d.rectangle([RX, LY + 8, W - MX, LY + 36], fill=BAND)
center(LY + 15, "186 SEATS  ·  3 TANKERS  ·  101/140 DRONES  ·  11 MINERS  ·  4TH DAVIS CUP",
       F_TINY_B, fill=INK, x0=RX, x1=W - MX)
d.text((RX, LY + 46), "THREE TO WATCH", font=F_SMALL_B, fill=INK)
watch = [
    ("CLAIM", RED, "Iran — 3 tankers hit mines in Hormuz", "IRGC claims strike; US CENTCOM denies, sank a drone."),
    ("CONFIRMED", BLUE, "Ukraine — Zelenskyy offers ceasefire", "101 of 140 drones downed overnight."),
    ("OFFICIAL", INK, "Switzerland — arms vote 54.3%", "Referendum result on arms exports."),
]
wy = LY + 66
for tag, col, head, det in watch:
    d.rectangle([RX, wy, RX + 78, wy + 18], fill=col)
    tw = d.textlength(tag, font=F_TINY_B)
    d.text((RX + (78 - tw) / 2, wy + 3), tag, font=F_TINY_B, fill=(255, 255, 255))
    d.text((RX + 88, wy - 1), head, font=F_SMALL_B, fill=INK)
    d.text((RX + 88, wy + 16), det, font=F_TINY, fill=(60, 60, 60))
    wy += 40

# ---- tiles grid ----
TILES = [
    ("IRAN · HORMUZ", "CLAIM", RED, "3 tankers hit sea mines", "IRGC claims strike; US CENTCOM denies, sank a drone.", "AP"),
    ("UKRAINE", "CONFIRMED", BLUE, "Zelenskyy offers ceasefire", "101 of 140 drones downed overnight.", "Reuters"),
    ("SWITZERLAND", "OFFICIAL", INK, "Swiss arms vote: 54.3%", "Referendum result on arms exports.", "AP"),
    ("ISRAEL–GAZA", "CONFIRMED", BLUE, "Stabilization force pilot", "Israel approves pilot deployment.", "Reuters"),
    ("OPEC+", "CONFIRMED", BLUE, "OPEC+ sets output course", "Producers agree next steps on supply.", "Reuters"),
    ("PAKISTAN", "CONFIRMED", BLUE, "11 miners killed", "Attack in Balochistan coal region.", "AP"),
    ("SUDAN", "CONFIRMED", BLUE, "Drones kill 14", "Drone strikes hit civilian area.", "Reuters"),
    ("GREECE · CRETE", "OFFICIAL", INK, "2,027 migrants arrive", "Single-day arrivals on Crete.", "AP"),
    ("CHINA", "OFFICIAL", INK, "Shenzhou-23 launches", "Crew heads to Tiangong, 21:21 UTC.", "Xinhua"),
    ("USA", "OFFICIAL", INK, "Cygnus XL docks", "Cargo craft reaches station, 15:47 UTC.", "NASA"),
    ("MYANMAR", "CONFIRMED", BLUE, "Bus crash kills 24", "Passenger bus crash reported.", "AP"),
    ("ITALY", "OFFICIAL", INK, "4th Davis Cup title", "Italy wins the Davis Cup again.", "AP"),
]
TY = 372
TW = (CW - 3 * 12) // 4
TH = 116
for i, (loc, tag, col, head, det, src) in enumerate(TILES):
    r, c = divmod(i, 4)
    x = MX + c * (TW + 12)
    y = TY + r * (TH + 10)
    d.rectangle([x, y, x + TW, y + TH], fill=PAPER, outline=RULE, width=1)
    d.rectangle([x, y, x + TW, y + 5], fill=col)
    # number badge
    d.ellipse([x + 10, y + 14, x + 36, y + 40], fill=col)
    num = str(i + 1)
    nw = d.textlength(num, font=F_NUM)
    d.text((x + 23 - nw / 2, y + 20), num, font=F_NUM, fill=(255, 255, 255))
    # location + tag
    d.text((x + 44, y + 13), loc, font=F_TINY_B, fill=INK)
    d.text((x + 44, y + 28), tag, font=F_TINY_B, fill=col)
    # headline (max 2 lines)
    hl = wrap(head, F_TILE_H, TW - 20)[:2]
    hy = y + 46
    for ln in hl:
        d.text((x + 10, hy), ln, font=F_TILE_H, fill=INK)
        hy += 16
    # detail (max 2 lines)
    dl = wrap(det, F_TILE_D, TW - 20)[:2]
    dy = hy + 2
    for ln in dl:
        d.text((x + 10, dy), ln, font=F_TILE_D, fill=(60, 60, 60))
        dy += 14
    # source
    sw = d.textlength(src, font=F_SRC)
    d.text((x + TW - 8 - sw, y + TH - 16), src, font=F_SRC, fill=GRAY)

# ---- long tail ----
LTY = TY + 3 * (TH + 10) + 16
d.text((MX, LTY), "ALSO ON SUNDAY — 11 MORE SOURCED STORIES", font=F_SANS_B, fill=INK)
d.line([MX, LTY + 22, W - MX, LTY + 22], fill=RULE, width=1)
TAIL = [
    (13, "Ecuador", "Muñoz wins", "AP"),
    (14, "France", "Rugby beats RSA 40–34", "Reuters"),
    (15, "Taiwan", "DPP doubles its seats", "CNA"),
    (16, "U.S.", "United Fidelity Bank shut", "FDIC"),
    (17, "Iran", "Rial hits record low", "Reuters"),
    (18, "World", "Measles deaths at historic low", "WHO"),
    (19, "Myanmar", "Airstrikes kill 60+", "AP"),
    (20, "Saudi", "Pakistan troops deploy", "Reuters"),
    (21, "Gaza", "Unity talks collapse", "Haaretz"),
    (22, "Ukraine", "Russia: 1,246 downed", "Reuters"),
    (23, "Spain", "Sánchez concedes after 8 yrs", "El País"),
]
COLW = CW // 3
iy = LTY + 32
for j, (n, place, head, src) in enumerate(TAIL):
    col = j // 4
    row = j % 4
    x = MX + col * COLW
    y = iy + row * 28
    # truncate the headline so text + source fit inside the column
    line = f"{n}. {place} — {head}"
    src_txt = f" ({src})"
    while d.textlength(line + src_txt, font=F_SMALL) > COLW - 14 and len(head) > 4:
        head = head[:-1].rstrip()
        line = f"{n}. {place} — {head}…"
    d.text((x, y), line + src_txt, font=F_SMALL, fill=INK)

# ---- footer ----
FY = LTY + 32 + 4 * 28 + 14
d.rectangle([MX, FY, W - MX, FY + 66], fill=BAND)
d.text((MX + 12, FY + 9), "DATE CHECK — Every item happened or was first reported on Sunday 29 November 2026.",
       font=F_TINY_B, fill=INK)
d.text((MX + 12, FY + 28), "HOW SURE:  [OFFICIAL] authority record  ·  [CONFIRMED] 2+ outlets  ·  [CLAIM] one side, unverified.",
       font=F_TINY, fill=(60, 60, 60))
d.text((MX + 12, FY + 47), "SOURCES: BBC · AP · REUTERS · EL PAÍS · XINHUA · NASA · WHO · FDIC · CNA · HA'ARETZ  —  Entry for make.fun news-image-20261129.",
       font=F_TINY, fill=(60, 60, 60))

out = "/home/hatch/workspace/make-fun/news-image-20261129/v2/poster.png"
img.save(out, optimize=True)
print("saved", out)
