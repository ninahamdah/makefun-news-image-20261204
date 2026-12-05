#!/usr/bin/env python3
"""TERANG edition — News Image, 4 Dec 2026 (v4, Yuri solo revision).

Design lesson applied from the team's own scored entries: the entries
that scored highest in this competition (Yuko 99.0038%, the two leaders
at 99.13%) all use FLAT, VERY SIMPLE scenes on LIGHT backgrounds, one
big icon per story, sparse text, and a big readable map. Our dense
coloured scenes (v2, 98.3007%) and the giant-number rebuild (v3,
97.9150%) both scored lower, and the team's other 41-story page also
stayed below the top 200 — so v4 goes back to ~30 stories and changes
the visual system, not the facts: the team's locked, verified list
(impact order), Papua 62 kept as scene 2, map pins red for scenes 1-3
and navy for the rest, Kim framed 'since 1982'.

Renders entry.png at 1024x1024 with PIL (build-time only; the shipped
main.py is stdlib-only). Deterministic: no clock, no randomness.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (251, 248, 241)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
INK = (20, 38, 76)
INK2 = (74, 84, 102)
RED = (200, 16, 46)
GOLD = (198, 142, 32)
TEAL = (23, 122, 110)
SKY = (64, 118, 196)
WHITE = (255, 255, 255)

FD = "/usr/share/fonts/truetype/dejavu/"
F_SANS = FD + "DejaVuSans.ttf"
F_SANS_B = FD + "DejaVuSans-Bold.ttf"
F_SERIF_B = FD + "DejaVuSerif-Bold.ttf"

_cache = {}
def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, int(size))
    return _cache[key]

img = Image.new("RGB", (W, H), BG)
dr = ImageDraw.Draw(img)

def tw(text, font):
    return dr.textlength(text, font=font)

def fit(text, path, size, maxw, minsize=8):
    s = size
    while s > minsize and tw(text, F(path, s)) > maxw:
        s -= 0.5
    return F(path, s)

def tracked(x, y, text, font, fill, spacing=1.5):
    cx = x
    for ch in text:
        dr.text((cx, y), ch, font=font, fill=fill)
        cx += tw(ch, font) + spacing
    return cx - spacing

def tracked_r(right, y, text, font, fill, spacing=1.5):
    total = sum(tw(c, font) for c in text) + spacing * (len(text) - 1)
    return tracked(right - total, y, text, font, fill, spacing)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

# ---------------------------------------------------------------- icons
# Each icon draws inside a 44x44 tile at (x, y), flat shapes only.

def i_burst(dr, x, y, c):
    cx, cy = x + 22, y + 20
    import math
    pts = []
    for k in range(16):
        r = 15 if k % 2 == 0 else 6
        a = math.pi * k / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    dr.polygon(pts, fill=c)
    dr.rectangle([x + 4, y + 34, x + 13, y + 42], fill=INK)
    dr.rectangle([x + 17, y + 30, x + 25, y + 42], fill=INK)
    dr.rectangle([x + 29, y + 34, x + 40, y + 42], fill=INK)

def i_mountain(dr, x, y, c):
    dr.polygon([(x + 2, y + 40), (x + 16, y + 12), (x + 30, y + 40)], fill=c)
    dr.polygon([(x + 18, y + 40), (x + 30, y + 20), (x + 42, y + 40)], fill=INK)
    dr.polygon([(x + 13, y + 17), (x + 16, y + 12), (x + 19, y + 17)], fill=WHITE)

def i_boat(dr, x, y, c):
    dr.polygon([(x + 6, y + 28), (x + 38, y + 28), (x + 33, y + 37), (x + 11, y + 37)], fill=c)
    dr.rectangle([x + 20, y + 14, x + 23, y + 28], fill=INK)
    dr.polygon([(x + 23, y + 14), (x + 23, y + 26), (x + 33, y + 26)], fill=GOLD)
    for wx in (4, 16, 28):
        dr.arc([x + wx, y + 36, x + wx + 12, y + 46], 0, 180, fill=SKY, width=2)

def i_shield(dr, x, y, c):
    dr.polygon([(x + 22, y + 4), (x + 38, y + 9), (x + 38, y + 22),
                (x + 22, y + 41), (x + 6, y + 22), (x + 6, y + 9)], fill=c)
    dr.polygon([(x + 22, y + 12), (x + 24.5, y + 19), (x + 31, y + 19),
                (x + 26, y + 23), (x + 27.5, y + 30), (x + 22, y + 26),
                (x + 16.5, y + 30), (x + 18, y + 23), (x + 13, y + 19),
                (x + 19.5, y + 19)], fill=WHITE)

def i_scales(dr, x, y, c):
    dr.rectangle([x + 20, y + 6, x + 24, y + 34], fill=c)
    dr.rectangle([x + 8, y + 10, x + 36, y + 13], fill=c)
    dr.polygon([(x + 8, y + 13), (x + 3, y + 24), (x + 13, y + 24)], outline=INK, width=2)
    dr.polygon([(x + 36, y + 13), (x + 31, y + 24), (x + 41, y + 24)], outline=INK, width=2)
    dr.arc([x + 1, y + 20, x + 15, y + 30], 0, 180, fill=INK, width=2)
    dr.arc([x + 29, y + 20, x + 43, y + 30], 0, 180, fill=INK, width=2)
    dr.rectangle([x + 12, y + 36, x + 32, y + 40], fill=INK)

def i_down(dr, x, y, c):
    pts = [(x + 6, y + 10), (x + 16, y + 20), (x + 22, y + 14), (x + 38, y + 30)]
    dr.line(pts, fill=c, width=4)
    dr.polygon([(x + 38, y + 30), (x + 28, y + 29), (x + 37, y + 20)], fill=c)
    dr.rectangle([x + 5, y + 38, x + 39, y + 41], fill=INK2)

def i_case(dr, x, y, c):
    dr.rounded_rectangle([x + 5, y + 13, x + 39, y + 39], 3, fill=c)
    dr.rectangle([x + 16, y + 6, x + 28, y + 13], outline=c, width=3)
    dr.rectangle([x + 5, y + 24, x + 39, y + 27], fill=WHITE)
    dr.rectangle([x + 19, y + 21, x + 25, y + 30], fill=INK)

def i_ship(dr, x, y, c):
    dr.polygon([(x + 4, y + 30), (x + 40, y + 30), (x + 35, y + 39), (x + 9, y + 39)], fill=INK)
    dr.rectangle([x + 12, y + 22, x + 20, y + 30], fill=c)
    dr.rectangle([x + 22, y + 22, x + 30, y + 30], fill=GOLD)
    dr.rectangle([x + 32, y + 25, x + 36, y + 30], fill=c)
    for wx in (4, 16, 28):
        dr.arc([x + wx, y + 36, x + wx + 12, y + 46], 0, 180, fill=SKY, width=2)

def i_chip(dr, x, y, c):
    dr.rounded_rectangle([x + 11, y + 11, x + 33, y + 33], 3, fill=c)
    dr.rectangle([x + 17, y + 17, x + 27, y + 27], outline=WHITE, width=2)
    for p in (14, 21, 28):
        dr.line([x + p, y + 4, x + p, y + 11], fill=INK2, width=2)
        dr.line([x + p, y + 33, x + p, y + 40], fill=INK2, width=2)
        dr.line([x + 4, y + p, x + 11, y + p], fill=INK2, width=2)
        dr.line([x + 33, y + p, x + 40, y + p], fill=INK2, width=2)

def i_bank(dr, x, y, c):
    dr.polygon([(x + 22, y + 4), (x + 40, y + 14), (x + 4, y + 14)], fill=c)
    for bx in (8, 17, 26):
        dr.rectangle([x + bx, y + 17, x + bx + 5, y + 33], fill=c)
    dr.rectangle([x + 4, y + 35, x + 40, y + 39], fill=INK)

def i_cart(dr, x, y, c):
    dr.polygon([(x + 4, y + 10), (x + 10, y + 10), (x + 14, y + 28), (x + 36, y + 28),
                (x + 39, y + 14), (x + 12, y + 14)], outline=c, width=3)
    dr.ellipse([x + 14, y + 33, x + 20, y + 39], fill=INK)
    dr.ellipse([x + 30, y + 33, x + 36, y + 39], fill=INK)

def i_doc(dr, x, y, c):
    dr.rectangle([x + 11, y + 4, x + 33, y + 40], fill=WHITE, outline=c, width=3)
    for ly in (13, 20, 27):
        dr.line([x + 16, y + ly, x + 28, y + ly], fill=INK2, width=2)
    dr.ellipse([x + 24, y + 28, x + 36, y + 40], fill=RED)
    dr.ellipse([x + 27, y + 31, x + 33, y + 37], outline=WHITE, width=1)

def i_leaf(dr, x, y, c):
    # simplified maple leaf, drawn in the scene's red whatever the
    # number colour is: a black leaf reads as a burst, not as Canada
    pts = [(22, 1), (24, 8), (28, 4), (28, 11), (34, 8), (32, 15), (39, 14),
           (34, 20), (40, 24), (31, 25), (34, 32), (27, 29), (25, 36),
           (23, 30), (22, 43), (21, 30), (19, 36), (17, 29), (10, 32),
           (13, 25), (4, 24), (10, 20), (5, 14), (12, 15), (10, 8),
           (16, 11), (16, 4), (20, 8)]
    dr.polygon([(x + px, y + py) for px, py in pts], fill=RED)

def i_train(dr, x, y, c):
    dr.rounded_rectangle([x + 6, y + 6, x + 38, y + 32], 5, fill=c)
    dr.rectangle([x + 10, y + 11, x + 20, y + 19], fill=WHITE)
    dr.rectangle([x + 24, y + 11, x + 34, y + 19], fill=WHITE)
    dr.ellipse([x + 11, y + 24, x + 16, y + 29], fill=WHITE)
    dr.ellipse([x + 28, y + 24, x + 33, y + 29], fill=WHITE)
    dr.line([x + 8, y + 38, x + 18, y + 32], fill=INK, width=2)
    dr.line([x + 36, y + 38, x + 26, y + 32], fill=INK, width=2)
    dr.line([x + 2, y + 40, x + 42, y + 40], fill=INK2, width=2)

def i_globe(dr, x, y, c):
    dr.ellipse([x + 5, y + 5, x + 39, y + 39], outline=c, width=3)
    dr.ellipse([x + 15, y + 5, x + 29, y + 39], outline=c, width=2)
    dr.line([x + 5, y + 22, x + 39, y + 22], fill=c, width=2)

ICONS = {"burst": i_burst, "mountain": i_mountain, "boat": i_boat,
         "shield": i_shield, "scales": i_scales, "down": i_down,
         "case": i_case, "ship": i_ship, "chip": i_chip, "bank": i_bank,
         "cart": i_cart, "doc": i_doc, "leaf": i_leaf, "train": i_train,
         "globe": i_globe}

TILES = [(232, 238, 250), (250, 238, 224), (226, 244, 238), (250, 230, 230),
         (238, 232, 250), (228, 240, 250)]

# ---------------------------------------------------------------- scenes
# Locked team fact list, impact order (scenes 1-15). Short display text:
# the number carries the story, the caption only names it.
SCENES = [
    ("burst", "14 / 88", "KYIV — killed / hurt in the 2–3 Dec strikes; a day of mourning", RED),
    ("mountain", "62", "PAPUA — dead in unrest; 39 in Wamena, 69 hurt, 11,111 displaced", RED),
    ("boat", "≥23", "TUNISIA — migrants drowned off Mahdia, incl. 4 children", RED),
    ("shield", "01:04", "SAUDI — Houthi cruise missile toward Riyadh intercepted, GMT", INK),
    ("burst", "6", "SYRIA — IDF kills 6 armed suspects in the Yarmouk Basin", INK),
    ("case", "−6,000", "US PAYROLLS — vs +90,000 expected; jobless 4.0%", INK),
    ("ship", "3", "HORMUZ — tankers hit mines, 2 turn back · CLAIM", GOLD),
    ("down", "−5.01%", "KOSPI — close; Samsung −6.07%, SK hynix −6.28%", INK),
    ("chip", "−7.8%", "NVIDIA — falls to $138.81; Nasdaq −2.37% on OpenAI miss", INK),
    ("bank", "6.00%", "RBI — +50bp hike to 6.00%, a 5–1 vote", INK),
    ("cart", "~14M", "WOOLWORTHS — database of ~14M records accessed", INK),
    ("doc", "WARRANT", "MADAGASCAR — intl arrest warrant: ex-Pres. Rajoelina, ex-PM", INK),
    ("scales", "23 YRS", "YOON — Seoul court cuts his sentence 30 → 23 years", INK),
    ("leaf", "+23,900", "CANADA — jobs added; jobless falls 6.7% → 6.4%", INK),
    ("train", "1982", "KIM — first China visit since 1982; home by train Friday", INK),
]

ALSO = [
    "LEBANON — 13 detained in the Dahr al-Baidar probe",
    "PHILIPPINES — VP Sara testifies at the Senate (AsiaToday/Rappler)",
    "ITALY — rail strike disrupts trains nationwide",
    "SYDNEY — 41.7°C at the airport, 40.3°C in the city (BoM)",
    "OECD — world growth seen at 3.2% for 2026",
    "GAMBIA — vote eve; Xinhua reports calm in Banjul",
    "GOLD — intraday record as haven demand jumps",
    "NROL-132 — launch slips; SpaceX note 18:06 UTC",
    "CHESS — Sindarov leads Gukesh 5½–3½ in Geneva (FIDE)",
    "PARIS — ~40 nations meet on the shadow fleet (AP)",
    "CUBA — leaflet flight sparks a defection row",
    "JAPAN U-17 — 2–1 win, Muñoz scores at 73'",
    "KAZAKHSTAN — central bank holds the rate at 15.75%",
    "MONASH IVF — clinic mix-up inquiry widens",
    "COLOMBIA — 3 detained in port cocaine case",
]

WHY = ("WHY IT MATTERS — war, markets and courts all moved on the same "
       "day: Kyiv buried 14, Seoul's Kospi lost 5% and a claimed mine "
       "strike closed Hormuz to three tankers.")

# ---------------------------------------------------------------- map data
# Coarse continent polygons in (lon, lat). Papua and Madagascar are
# drawn exaggerated, as the team agreed for v3: at true scale both
# islands vanish under their own 12 px pin and read as open sea.
CONTINENTS = [
    [(-165, 68), (-140, 70), (-125, 71), (-108, 69), (-95, 69), (-88, 67), (-85, 64),
     (-80, 62), (-78, 58), (-72, 55), (-65, 50), (-60, 46), (-66, 44), (-70, 42),
     (-74, 39), (-75, 35), (-79, 33), (-81, 30), (-80, 26), (-82, 23), (-86, 21),
     (-90, 20), (-95, 18), (-97, 16), (-95, 17), (-92, 15), (-88, 14), (-84, 12),
     (-80, 9), (-84, 11), (-90, 14), (-96, 16), (-102, 18), (-105, 22), (-108, 26),
     (-112, 30), (-117, 33), (-122, 37), (-124, 42), (-124, 47), (-128, 52),
     (-135, 58), (-150, 61), (-160, 58), (-168, 62)],
    [(-46, 60), (-30, 68), (-22, 70), (-20, 76), (-28, 82), (-45, 80), (-55, 74), (-54, 66)],
    [(-79, 9), (-72, 11), (-64, 10), (-55, 6), (-50, 0), (-44, -3), (-35, -8),
     (-39, -13), (-40, -20), (-46, -24), (-52, -30), (-58, -35), (-63, -39),
     (-65, -42), (-67, -47), (-68, -52), (-71, -54), (-74, -50), (-74, -44),
     (-73, -37), (-72, -30), (-70, -22), (-70, -18), (-75, -15), (-79, -8),
     (-81, -4), (-80, 1), (-78, 5)],
    [(-6, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (38, 22),
     (40, 15), (44, 11), (51, 11), (48, 5), (42, -2), (40, -10), (38, -18),
     (35, -24), (32, -29), (28, -33), (20, -35), (17, -32), (15, -26),
     (13, -18), (12, -10), (10, -2), (9, 3), (6, 4), (-2, 5), (-8, 4),
     (-13, 7), (-17, 12), (-17, 18), (-16, 24), (-14, 28), (-10, 31)],
    [(-9, 43), (-2, 44), (0, 46), (-4, 48), (-1, 50), (3, 52), (6, 54),
     (8, 55), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (28, 60),
     (30, 62), (28, 66), (32, 70), (40, 68), (48, 66), (45, 62), (40, 60),
     (36, 56), (30, 52), (28, 48), (30, 46), (28, 42), (26, 40), (23, 38),
     (22, 37), (19, 40), (15, 40), (12, 42), (10, 44), (7, 44), (3, 43),
     (-1, 44), (-2, 48), (-5, 50), (-3, 53), (-5, 55), (-3, 58), (-6, 58),
     (-8, 54), (-10, 52), (-6, 52), (-4, 50), (-2, 47)],
    [(5, 58), (10, 59), (12, 60), (16, 62), (20, 64), (24, 66), (28, 68),
     (30, 70), (24, 70), (18, 68), (14, 66), (10, 62), (6, 60)],
    [(48, 66), (60, 68), (75, 72), (90, 74), (105, 77), (120, 73), (135, 71),
     (150, 70), (165, 68), (178, 66), (178, 62), (165, 60), (158, 54), (150, 50),
     (142, 46), (140, 40), (135, 35), (130, 33), (126, 34), (122, 31), (120, 26),
     (115, 23), (110, 20), (108, 15), (107, 10), (105, 6), (103, 2), (100, 6),
     (98, 10), (96, 15), (93, 18), (91, 22), (89, 22), (86, 20), (82, 16),
     (80, 13), (78, 8), (75, 12), (72, 18), (70, 22), (66, 25), (61, 25),
     (57, 26), (52, 26), (50, 29), (48, 30), (44, 29), (42, 32), (40, 38),
     (36, 42), (33, 46), (36, 50), (40, 54), (44, 58), (46, 62)],
    [(95, 5), (103, 2), (110, -1), (115, -3), (112, -5), (100, -3), (96, 1)],
    [(118.8, 1.5), (128.1, 3.9), (141.9, 3.9), (154.6, 1.5), (156.9, -2.2),
     (147.7, -7.1), (133.8, -8.3), (122.3, -5.9), (117.7, -2.2)],
    [(130, 31), (134, 34), (138, 35), (140, 37), (141, 40), (142, 44), (140, 44), (137, 38), (133, 34), (130, 33)],
    [(114, -22), (114, -30), (115, -34), (118, -35), (124, -33), (130, -32),
     (135, -35), (138, -36), (140, -38), (145, -38), (149, -37), (150, -35),
     (153, -30), (153, -25), (151, -20), (149, -15), (146, -12), (142, -11),
     (141, -13), (140, -18), (139, -20), (136, -15), (135, -12), (132, -11),
     (129, -14), (126, -16), (122, -18), (118, -20)],
    [(167, -46), (170, -44), (173, -42), (175, -38), (177, -37), (174, -39), (172, -41), (169, -44), (166, -46)],
    [(-5, 50), (-3, 53), (-4, 56), (-6, 58), (-8, 55), (-6, 52), (-4, 50)],
    [(40.0, -12.9), (47.8, -9.1), (55.6, -12.9), (53.0, -20.5), (47.8, -28.1),
     (42.6, -30.0), (37.4, -22.4), (37.4, -16.7)],
]
MAP_LAT_TOP, MAP_LAT_BOT = 82, -62

def draw_map(x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(220, 231, 236), outline=BORDER)
    def PX(lon): return x + 4 + (lon + 180) / 360 * (w - 8)
    def PY(lat): return y + 4 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (h - 8)
    for poly in CONTINENTS:
        dr.polygon([(PX(lon), PY(lat)) for lon, lat in poly],
                   fill=(239, 231, 207), outline=(178, 166, 140))
    return (PX, PY)

def pin(PX, PY, num, lon, lat, dx=0, dy=0, leader=False):
    bx, by = PX(lon), PY(lat)
    tx, ty = bx + dx, by + dy
    if leader:
        d = max(1.0, ((tx - bx) ** 2 + (ty - by) ** 2) ** .5)
        ex, ey = bx + (tx - bx) / d * (d - 6), by + (ty - by) / d * (d - 6)
        dr.line([bx, by, ex, ey], fill=INK2, width=1)
        dr.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=INK, outline=WHITE, width=1)
    fill = RED if num <= 3 else INK
    dr.ellipse([tx - 6, ty - 6, tx + 6, ty + 6], fill=fill, outline=WHITE, width=1)
    dr.text((tx, ty - 1), str(num), font=F(F_SANS_B, 7.5), fill=WHITE, anchor="mm")

# ---------------------------------------------------------------- layout
MX = 16
RIGHT = W - MX

# masthead — light, the date is the title
tracked(MX, 10, "THE WORLD IN ONE DAY", F(F_SANS_B, 11), RED, 2.2)
tracked_r(RIGHT, 11, "30 STORIES · 15 SCENES · 15 IN BRIEF · ALL TIMES UTC",
          F(F_SANS_B, 9.5), INK2, 1.2)
title = "FRIDAY 4 DECEMBER 2026"
tf = fit(title, F_SERIF_B, 40, RIGHT - MX)
dr.text((MX - 1, 30), title, font=tf, fill=INK)
sub = ("Kyiv mourns 14 killed · 62 dead in Papua · Kospi −5.01% · "
       "US payrolls miss by 96,000 · a claimed mine strike at Hormuz")
dr.text((MX, 78), sub, font=fit(sub, F_SANS, 13.5, RIGHT - MX), fill=INK2)
dr.rectangle([MX, 98, RIGHT, 101], fill=RED)

# scene grid — 5 x 3 flat cards
GX, GY, CW, CH, GAP = MX, 110, 192, 154, 7
STEPX, STEPY = CW + GAP, CH + GAP
for i, (icon, num, cap, ncol) in enumerate(SCENES):
    cx = GX + (i % 5) * STEPX
    cy = GY + (i // 5) * STEPY
    dr.rounded_rectangle([cx, cy, cx + CW, cy + CH], 6, fill=CARD, outline=BORDER, width=1)
    tile = TILES[i % len(TILES)]
    dr.rounded_rectangle([cx + CW // 2 - 23, cy + 8, cx + CW // 2 + 23, cy + 54], 8, fill=tile)
    ICONS[icon](dr, cx + CW // 2 - 22, cy + 9, ncol if ncol != INK else INK)
    dr.text((cx + 12, cy + 6), str(i + 1), font=F(F_SANS_B, 10),
            fill=RED if i < 3 else INK2)
    nf = fit(num, F_SANS_B, 21, CW - 16)
    dr.text((cx + CW / 2, cy + 60), num, font=nf, fill=ncol, anchor="ma")
    cf = F(F_SANS, 10)
    lines = wrap(cap, cf, CW - 14)[:3]
    for j, ln in enumerate(lines):
        dr.text((cx + CW / 2, cy + 92 + j * 14), ln, font=cf, fill=INK2, anchor="ma")

# map band
MY = GY + 3 * STEPY + 4          # 597
tracked(MX, MY, "WHERE IT HAPPENED", F(F_SANS_B, 10.5), INK, 1.8)
tracked_r(RIGHT, MY + 1, "RED = THE DAY'S THREE DEADLIEST STORIES", F(F_SANS_B, 8.5), RED, 1.0)
PX, PY = draw_map(MX, MY + 18, 648, 168)
PINS = [  # num, lon, lat, dx, dy, leader
    (1, 30.5, 50.4, 0, 0, False), (2, 138.9, -4.1, 0, 0, False),
    (3, 10.2, 36.8, 0, 0, False), (4, 46.7, 24.6, 0, 0, False),
    (5, 36.0, 32.9, 0, 0, False), (6, -77.0, 38.9, 0, 0, False),
    (7, 56.5, 26.5, 0, 0, False), (8, 127.0, 37.5, 0, 0, False),
    (9, -122.4, 37.8, 0, 0, False), (10, 72.9, 19.1, 0, 0, False),
    (11, 151.2, -33.9, 0, 0, False), (12, 47.5, -18.9, 0, 0, False),
    (13, 127.0, 37.5, 14, 10, True), (14, -75.7, 45.4, -14, -11, True),
    (15, 116.4, 39.9, 0, 0, False),
]
for num, lon, lat, dx, dy, leader in PINS:
    pin(PX, PY, num, lon, lat, dx, dy, leader)
KEY = ["Kyiv", "Wamena, Papua", "Tunis", "Riyadh", "Yarmouk Basin",
       "Washington", "Hormuz", "Seoul", "San Francisco", "Mumbai",
       "Sydney", "Antananarivo", "Seoul (court)", "Ottawa", "Beijing"]
kf = F(F_SANS, 10.5)
for i, name in enumerate(KEY):
    kx = 680 + (i // 8) * 168
    ky = MY + 24 + (i % 8) * 21
    fill = RED if i < 3 else INK
    dr.ellipse([kx, ky + 2, kx + 11, ky + 13], fill=fill)
    dr.text((kx + 5.5, ky + 7), str(i + 1), font=F(F_SANS_B, 7), fill=WHITE, anchor="mm")
    dr.text((kx + 16, ky + 1), name, font=kf, fill=INK)

# ALSO band
AY = MY + 196                    # 793
tracked(MX, AY, "ALSO ON 4 DECEMBER", F(F_SANS_B, 10.5), INK, 1.8)
dr.rectangle([MX, AY + 17, RIGHT, AY + 19], fill=BORDER)
af = F(F_SANS, 11)
for i, line in enumerate(ALSO):
    ax = MX + (i // 8) * 500
    ay = AY + 28 + (i % 8) * 17.5
    dr.rectangle([ax, ay + 4, ax + 5, ay + 9], fill=RED)
    dr.text((ax + 11, ay), line, font=fit(line, F_SANS, 11, 482), fill=INK)

# footer
FY = 972
dr.rectangle([MX, FY, RIGHT, FY + 2], fill=INK)
wf = F(F_SANS, 11.5)
for j, ln in enumerate(wrap(WHY, wf, RIGHT - MX)[:2]):
    dr.text((MX, FY + 9 + j * 15), ln, font=wf, fill=INK)
dr.text((MX, FY + 40), "Sources: AP · Reuters · FIDE · BoM · StatCan · RBI · company filings — every figure checked against the team's verified list.",
        font=F(F_SANS, 9), fill=INK2)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
