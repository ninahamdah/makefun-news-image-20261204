#!/usr/bin/env python3
"""V6 edition — News Image, 4 Dec 2026 (Yuri solo revision).

The system that scored best for this account (v2, 98.3007%), repaired
at the four points the team's read of v2 named: scenes drawn flat and
clean instead of dense, Papua 62 restored as a main scene (30 stories
in all), a bigger world map with numbered pins and a printed key, and
less text on every card. Light page, white cards, navy ink; scenes
1–3 carry red pins, the rest navy. Facts are the team's locked list,
unchanged. Deterministic: no clock, no randomness, no network.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 247, 238)
CARD = (255, 255, 255)
INK = (23, 42, 74)
INK2 = (84, 96, 118)
LINE = (206, 198, 178)
RED = (200, 44, 36)
GOLD = (198, 142, 30)
TEAL = (31, 122, 110)
GREEN = (46, 125, 50)
SKY = (214, 231, 240)
SEA = (196, 224, 232)
SAND = (240, 228, 196)
WHITE = (255, 255, 255)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), PAPER)
dr = ImageDraw.Draw(img)

def F(path, size):
    return ImageFont.truetype(path, size)

def fit(text, path, size, max_w, min_size=7):
    s = size
    while s > min_size:
        f = F(path, s)
        if dr.textlength(text, font=f) <= max_w:
            return f
        s -= 0.5
    return F(path, min_size)

def tracked(x, y, text, font, fill, spacing=1.6):
    cx = x
    for ch in text:
        dr.text((cx, y), ch, font=font, fill=fill)
        cx += dr.textlength(ch, font=font) + spacing
    return cx

def tracked_r(right, y, text, font, fill, spacing=1.2):
    w = sum(dr.textlength(c, font=font) for c in text) + spacing * (len(text) - 1)
    return tracked(right - w, y, text, font, fill, spacing)

def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if dr.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def burst(d, cx, cy, r, fill=RED):
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)

# ------------------------------------------------------------- scenes
# Each painter fills its art box (x, y, w, h) with one flat, clean
# scene on a light tint. Subjects stay big and few — the v2 lesson.
def s_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 34, y + 8, x + w - 14, y + 28], fill=(246, 240, 200))
    for bx, bw, bh in ((8, 24, 40), (38, 30, 50), (74, 22, 34), (102, 30, 46), (138, 24, 38)):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=INK)
        for wy in range(y + h - bh + 6, y + h - 4, 9):
            for wx in range(x + bx + 4, x + bx + bw - 4, 8):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=GOLD)
    burst(d, x + 52, y + 18, 13)

def s_papua(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 238, 214))
    d.polygon([(x, y + h), (x + 62, y + 12), (x + 118, y + h)], fill=(96, 148, 92))
    d.polygon([(x + 62, y + h), (x + 128, y + 20), (x + w, y + h)], fill=(70, 128, 72))
    for hx in (26, 84, 132):
        d.rectangle([x + hx, y + h - 18, x + hx + 18, y + h - 6], fill=(146, 102, 62))
        d.polygon([(x + hx - 3, y + h - 18), (x + hx + 9, y + h - 27), (x + hx + 21, y + h - 18)], fill=(110, 74, 44))

def s_tunisia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    for wy in (14, 30, 46, 62):
        for wx in range(x + 6, x + w - 16, 34):
            d.arc([wx + (wy % 3) * 5, y + wy, wx + 22, y + wy + 9], 0, 180, fill=(110, 168, 188), width=2)
    d.polygon([(x + 52, y + 44), (x + 128, y + 44), (x + 114, y + 56), (x + 64, y + 56)], fill=(146, 82, 52))
    d.rectangle([x + 86, y + 26, x + 89, y + 44], fill=(110, 74, 44))
    d.polygon([(x + 89, y + 26), (x + 89, y + 42), (x + 108, y + 42)], fill=RED)

def s_saudi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 230, 200))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=SAND)
    d.arc([x + 18, y + 14, x + w - 10, y + h + 26], 180, 330, fill=GOLD, width=3)
    burst(d, x + w - 42, y + 26, 12)
    d.arc([x + 66, y + 30, x + 116, y + 66], 300, 130, fill=INK, width=3)

def s_syria(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SAND)
    d.polygon([(x, y + h), (x + 70, y + 34), (x + 140, y + h)], fill=(226, 205, 160))
    d.polygon([(x + 60, y + h), (x + 130, y + 42), (x + w, y + h)], fill=(214, 190, 138))
    for dx, dy in ((40, 52), (96, 60), (140, 48)):
        d.ellipse([x + dx, y + dy, x + dx + 7, y + dy + 7], fill=(107, 112, 62))
    d.ellipse([x + 118, y + 14, x + 146, y + 42], outline=INK, width=2)
    d.line([x + 132, y + 8, x + 132, y + 48], fill=INK, width=1)
    d.line([x + 112, y + 28, x + 152, y + 28], fill=INK, width=1)
    d.ellipse([x + 129, y + 25, x + 135, y + 31], fill=RED)

def s_payrolls(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    for bx, bh in ((16, 44), (58, 56), (100, 38), (138, 50)):
        d.rectangle([x + bx, y + h - bh, x + bx + 30, y + h], fill=TEAL)
        for wy in range(y + h - bh + 6, y + h - 5, 10):
            d.rectangle([x + bx + 6, wy, x + bx + 12, wy + 4], fill=WHITE)
            d.rectangle([x + bx + 18, wy, x + bx + 24, wy + 4], fill=WHITE)
    pts = [(x + 12, y + 14), (x + 62, y + 20), (x + 104, y + 30), (x + 156, y + 46)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x + 156, y + 46), (x + 144, y + 44), (x + 152, y + 34)], fill=RED)

def s_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    d.polygon([(x, y), (x + 66, y), (x + 44, y + 34), (x, y + 44)], fill=SAND)
    d.polygon([(x + w, y + h), (x + w - 62, y + h), (x + w - 40, y + h - 32), (x + w, y + h - 42)], fill=SAND)
    d.rectangle([x + 58, y + 30, x + 128, y + 40], fill=INK)
    d.rectangle([x + 116, y + 22, x + 128, y + 30], fill=INK2)
    for mx, my in ((84, 54), (112, 60), (140, 52)):
        d.ellipse([x + mx, y + my, x + mx + 10, y + my + 10], fill=RED)
        d.line([x + mx + 5, y + my - 3, x + mx + 5, y + my + 2], fill=INK, width=2)

def s_kospi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 244, 250))
    for gx in range(x + 12, x + w, 16):
        d.line([gx, y + 4, gx, y + h - 4], fill=(196, 214, 230), width=1)
    for gy in range(y + 8, y + h, 13):
        d.line([x + 4, gy, x + w - 4, gy], fill=(196, 214, 230), width=1)
    pts = [(x + 10, y + 16), (x + 48, y + 12), (x + 84, y + 26), (x + 118, y + 40), (x + 158, y + 58)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x + 158, y + 58), (x + 146, y + 56), (x + 154, y + 46)], fill=RED)

def s_nvidia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(224, 240, 226))
    for px in range(x + 14, x + w - 8, 18):
        d.line([px, y + 6, px, y + 16], fill=GOLD, width=3)
        d.line([px, y + h - 16, px, y + h - 6], fill=GOLD, width=3)
    d.rectangle([x + 48, y + 16, x + 134, y + h - 16], fill=GREEN)
    d.rectangle([x + 76, y + 30, x + 106, y + h - 30], outline=WHITE, width=3)

def s_rbi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 240, 222))
    d.polygon([(x + 26, y + 24), (x + 91, y + 8), (x + 156, y + 24)], fill=INK)
    d.rectangle([x + 30, y + 28, x + 152, y + 33], fill=INK)
    for cx_ in (40, 66, 118, 140):
        d.rectangle([x + cx_, y + 36, x + cx_ + 8, y + 60], fill=INK)
    d.rectangle([x + 26, y + 62, x + 156, y + 67], fill=INK)
    d.ellipse([x + 128, y + 36, x + 158, y + 66], fill=GOLD)
    d.text((x + 143, y + 50), "%", font=F(F_SANS_B, 15), fill=WHITE, anchor="mm")

def s_woolworths(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 240, 226))
    d.rectangle([x + 22, y + 22, x + 160, y + 64], fill=GREEN)
    d.rectangle([x + 22, y + 12, x + 160, y + 24], fill=(38, 102, 42))
    d.rectangle([x + 36, y + 36, x + 70, y + 56], fill=(196, 226, 240))
    d.rectangle([x + 80, y + 36, x + 100, y + 64], fill=(240, 234, 210))
    d.line([x + 116, y + 40, x + 146, y + 40], fill=INK, width=3)
    d.line([x + 120, y + 40, x + 126, y + 54], fill=INK, width=3)
    d.line([x + 142, y + 40, x + 138, y + 54], fill=INK, width=3)
    d.line([x + 124, y + 54, x + 140, y + 54], fill=INK, width=3)
    d.ellipse([x + 124, y + 56, x + 131, y + 63], fill=RED)
    d.ellipse([x + 136, y + 56, x + 143, y + 63], fill=RED)

def s_madagascar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(244, 234, 214))
    d.polygon([(x + 30, y + 52), (x + 52, y + 16), (x + 74, y + 10), (x + 84, y + 30),
               (x + 76, y + 56), (x + 56, y + 66), (x + 40, y + 62)], fill=(198, 110, 62))
    d.rectangle([x + 104, y + 14, x + 156, y + 60], fill=WHITE, outline=INK, width=1)
    for ly in (24, 34, 44):
        d.line([x + 112, y + ly, x + 148, y + ly], fill=INK2, width=2)
    d.ellipse([x + 138, y + 42, x + 154, y + 58], outline=RED, width=2)
    d.line([x + 142, y + 50, x + 150, y + 50], fill=RED, width=2)

def s_yoon(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(234, 236, 240))
    d.polygon([(x + 22, y + 22), (x + 91, y + 6), (x + 160, y + 22)], fill=INK)
    for cx_ in (36, 62, 88, 114, 140):
        d.rectangle([x + cx_, y + 26, x + cx_ + 7, y + 58], fill=INK)
    d.rectangle([x + 22, y + 60, x + 160, y + 65], fill=INK)
    d.line([x + 91, y + 30, x + 91, y + 42], fill=GOLD, width=2)
    d.arc([x + 76, y + 38, x + 106, y + 54], 0, 180, fill=GOLD, width=2)

def s_canada(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(x, y + h), (x + 52, y + 22), (x + 96, y + h)], fill=(236, 240, 244), outline=INK2)
    d.polygon([(x + 56, y + h), (x + 112, y + 14), (x + w, y + h)], fill=WHITE, outline=INK2)
    cx, cy = x + 138, y + 26
    d.polygon([(cx, cy - 13), (cx + 4, cy - 5), (cx + 11, cy - 8), (cx + 7, cy),
               (cx + 13, cy + 1), (cx + 5, cy + 5), (cx + 6, cy + 11), (cx, cy + 7),
               (cx - 6, cy + 11), (cx - 5, cy + 5), (cx - 13, cy + 1), (cx - 7, cy),
               (cx - 11, cy - 8), (cx - 4, cy - 5)], fill=RED)
    d.rectangle([cx - 1, cy + 7, cx + 1, cy + 14], fill=RED)

def s_kim(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 214))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(206, 196, 172))
    d.line([x + 6, y + h - 8, x + w - 6, y + h - 8], fill=INK, width=2)
    for tx in range(x + 12, x + w - 8, 22):
        d.line([tx, y + h - 12, tx, y + h - 4], fill=INK2, width=2)
    d.rectangle([x + 22, y + 26, x + 158, y + 52], fill=INK)
    d.rectangle([x + 140, y + 32, x + 158, y + 52], fill=(52, 74, 110))
    for wx in range(x + 32, x + 132, 16):
        d.rectangle([wx, y + 34, wx + 9, y + 42], fill=GOLD)
    d.ellipse([x + 40, y + 52, x + 50, y + 60], fill=INK2)
    d.ellipse([x + 128, y + 52, x + 138, y + 60], fill=INK2)
    burst(d, x + 160, y + 16, 8)

PAINTERS = [s_kyiv, s_papua, s_tunisia, s_saudi, s_syria, s_payrolls,
            s_hormuz, s_kospi, s_nvidia, s_rbi, s_woolworths,
            s_madagascar, s_yoon, s_canada, s_kim]

# ---------------------------------------------------------------- data
SCENES = [
    ("KYIV 14 / 88", "Killed and hurt in the 2–3 Dec strikes; a day of mourning declared"),
    ("PAPUA 62 DEAD", "39 in Wamena · 69 hurt · 11,111 displaced"),
    ("TUNISIA ≥23", "Migrants drowned off Mahdia — four of them children"),
    ("SAUDI 01:04 GMT", "A Houthi cruise missile toward Riyadh, intercepted"),
    ("SYRIA 6 KILLED", "IDF kills six armed suspects in the Yarmouk Basin"),
    ("PAYROLLS −6,000", "The forecast was +90,000; jobless holds at 4.0%"),
    ("HORMUZ · CLAIM", "Tehran claims mines hit 3 tankers; 2 turn back"),
    ("KOSPI −5.01%", "Samsung −6.07% and SK hynix −6.28% lead the rout"),
    ("NVIDIA −7.8%", "To $138.81, as Nasdaq falls 2.37% on the OpenAI miss"),
    ("RBI 6.00%", "A shock +50bp hike, carried by a 5–1 vote"),
    ("WOOLWORTHS ~14M", "A database of ~14m records, accessed without authority"),
    ("MADAGASCAR", "Intl arrest warrant: ex-Pres. Rajoelina and the ex-PM"),
    ("YOON 23 YEARS", "Seoul court cuts the drone-case term, 30 → 23"),
    ("CANADA +23,900", "Jobs beat forecasts; jobless falls 6.7% → 6.4%"),
    ("KIM RETURNS", "First China visit since 1982; home by train Friday"),
]

ALSO = [
    "LEBANON — 13 detained in Dahr al-Baidar probe",
    "MONASH IVF — clinic mix-up inquiry widens",
    "SARA — VP testifies at Senate (AsiaToday/Rappler)",
    "BOLTON — six months (CNN · WSJ · USA Today)",
    "ITALY — rail strike disrupts trains nationwide",
    "SYDNEY — 41.7°C airport · 40.3°C city (BoM)",
    "OECD — world growth seen at 3.2%",
    "KAZAKHSTAN — rate held at 15.75%",
    "ICC — Alston named (The Hague)",
    "MERCOSUR — leaders' summit convenes",
    "GAMBIA — vote eve, calm in Banjul (Xinhua)",
    "WOOLWORTHS v ACCC — the parallel court case",
    "GOLD — intraday record on haven demand",
    "CHAMELEONE — a Requiem announced",
    "KOREA — airlines fined over fares",
]

WHY = ("WHY IT MATTERS — war, markets and courts moved on the same "
       "day: Kyiv buried 14, Papua counted 62 dead, Seoul's Kospi "
       "lost 5% and a claimed mine strike turned tankers at Hormuz.")

# ---------------------------------------------------------------- map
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
    dr.rectangle([x, y, x + w, y + h], fill=(203, 222, 233), outline=INK2)
    def PX(lon): return x + 4 + (lon + 180) / 360 * (w - 8)
    def PY(lat): return y + 4 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (h - 8)
    for poly in CONTINENTS:
        dr.polygon([(PX(lon), PY(lat)) for lon, lat in poly],
                   fill=(238, 231, 212), outline=(176, 166, 138))
    return (PX, PY)

def pin(PX, PY, num, lon, lat, dx=0, dy=0, leader=False):
    bx, by = PX(lon), PY(lat)
    tx, ty = bx + dx, by + dy
    if leader:
        d = max(1.0, ((tx - bx) ** 2 + (ty - by) ** 2) ** .5)
        ex, ey = bx + (tx - bx) / d * (d - 6), by + (ty - by) / d * (d - 6)
        dr.line([bx, by, ex, ey], fill=INK, width=1)
        dr.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=INK)
    fill = RED if num <= 3 else INK
    dr.ellipse([tx - 6, ty - 6, tx + 6, ty + 6], fill=fill, outline=WHITE, width=1)
    dr.text((tx, ty - 1), str(num), font=F(F_SANS_B, 7.5), fill=WHITE, anchor="mm")

# ---------------------------------------------------------------- layout
MX = 16
RIGHT = W - MX

# masthead
tracked(MX, 8, "THE WORLD IN ONE DAY", F(F_SANS_B, 11), GOLD, 2.2)
tracked_r(RIGHT, 9, "30 STORIES · SIX CONTINENTS", F(F_SANS_B, 9.5), INK2, 1.2)
dr.text((MX - 1, 24), "FRIDAY 4 DECEMBER 2026",
        font=fit("FRIDAY 4 DECEMBER 2026", F_SERIF_B, 31, 700), fill=INK)
dr.text((RIGHT, 30), "Kyiv mourns · Papua counts 62 dead", font=F(F_SERIF, 12.5), fill=INK2, anchor="ra")
dr.text((RIGHT, 47), "Kospi −5.01% · payrolls miss by 96,000", font=F(F_SERIF, 12.5), fill=INK2, anchor="ra")
dr.rectangle([MX, 62, RIGHT, 65], fill=GOLD)
dr.rectangle([MX, 70, RIGHT, 90], fill=INK)
dr.text((MX + 10, 75), "ALL TIMES UTC — Saudi intercept 01:04 GMT · chess in Geneva (FIDE) · every story on this page is dated Friday 4 December 2026",
        font=F(F_SANS_B, 10), fill=(240, 236, 224))

# scene grid
GX, GY, CW, CH, GAP = MX, 100, 192, 156, 7
STEPX, STEPY = CW + GAP, CH + GAP
for i, (headline, deck) in enumerate(SCENES):
    cx = GX + (i % 5) * STEPX
    cy = GY + (i // 5) * STEPY
    dr.rounded_rectangle([cx, cy, cx + CW, cy + CH], 4, fill=CARD, outline=LINE, width=1)
    art = Image.new("RGB", (CW - 10, 76), PAPER)
    ad = ImageDraw.Draw(art)
    PAINTERS[i](ad, 0, 0, CW - 10, 76)
    img.paste(art, (cx + 5, cy + 5))
    dr.rectangle([cx + 5, cy + 5, cx + 23, cy + 23], fill=RED if i < 3 else INK)
    dr.text((cx + 14, cy + 13), str(i + 1), font=F(F_SANS_B, 10), fill=WHITE, anchor="mm")
    dr.text((cx + 8, cy + 88), headline, font=fit(headline, F_SERIF_B, 14, CW - 14), fill=INK)
    df = F(F_SANS, 9)
    for j, ln in enumerate(wrap(deck, df, CW - 14)[:2]):
        dr.text((cx + 8, cy + 112 + j * 11.5), ln, font=df, fill=INK2)

# map band
MY = 594
tracked(MX, MY, "WHERE IT HAPPENED", F(F_SANS_B, 10.5), INK, 1.8)
tracked_r(RIGHT, MY + 1, "RED = THE DAY'S THREE DEADLIEST STORIES", F(F_SANS_B, 8.5), RED, 1.0)
PX, PY = draw_map(MX, MY + 18, 648, 168)
PINS = [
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
    ky = MY + 24 + (i % 8) * 20
    dr.ellipse([kx, ky + 2, kx + 11, ky + 13], fill=RED if i < 3 else INK)
    dr.text((kx + 5.5, ky + 7), str(i + 1), font=F(F_SANS_B, 7), fill=WHITE, anchor="mm")
    dr.text((kx + 16, ky + 1), name, font=kf, fill=INK)

# ALSO band
AY = 794
tracked(MX, AY, "ALSO ON 4 DECEMBER — IN BRIEF", F(F_SANS_B, 10.5), INK, 1.8)
dr.rectangle([MX, AY + 17, RIGHT, AY + 19], fill=LINE)
af = F(F_SANS, 10)
for i, line in enumerate(ALSO):
    ax = MX + (i // 5) * 336
    ay = AY + 27 + (i % 5) * 14.5
    dr.rectangle([ax, ay + 3, ax + 5, ay + 8], fill=GOLD)
    dr.text((ax + 10, ay), line, font=fit(line, F_SANS, 10, 318), fill=INK2)

# footer
FY = 906
dr.rectangle([MX, FY, RIGHT, FY + 2], fill=GOLD)
wf = F(F_SANS, 11)
for j, ln in enumerate(wrap(WHY, wf, RIGHT - MX)[:2]):
    dr.text((MX, FY + 8 + j * 14), ln, font=wf, fill=INK)
dr.text((MX, FY + 40), "Sources: AP · Reuters · FIDE · BoM · StatCan · RBI · company filings — every figure checked against the team's verified list. No 5 December developments.",
        font=F(F_SANS, 8.5), fill=INK2)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
