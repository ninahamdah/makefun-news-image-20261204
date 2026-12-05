#!/usr/bin/env python3
"""BROADSHEET edition — News Image, 4 Dec 2026 (v5, Yuri solo revision).

Nina's call after seeing v4: too simple. The page that leads this
competition as entries close (satoshi1606, 99.1643%) is a full
broadsheet — '39 dated stories, six continents, editor's note', a
704 KB artwork — and the top-1 system the team copied successfully on
3 Dec (Muse's v7b, 98.9459%, paid zone) was the same grammar: dark
navy page, serif masthead, drawn scenes with headline and deck, an
editor's note, a numbered map and a dense briefs column. v5 rebuilds
our page in that grammar: navy broadsheet, serif masthead, 39 stories
(15 drawn scenes + 24 briefs), editor's note, map, WHY IT MATTERS.

Facts stay the team's locked, primary-source-checked list, impact
order, conditional framings kept (Hormuz = CLAIM, Woolworths = the
database's contents, Kim 'since 1982', Canada exactly +23,900, chess
in Geneva). No 5 December developments.

Renders entry.png at 1024x1024 with PIL (build-time only; the shipped
main.py is stdlib-only). Deterministic: no clock, no randomness.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (13, 27, 51)
PANEL = (22, 42, 74)
CREAM = (243, 236, 219)
CREAM2 = (198, 208, 224)
GOLD = (212, 160, 52)
RED = (224, 49, 60)
RED_D = (178, 30, 44)
SAND = (206, 178, 128)
WHITE = (255, 255, 255)
INK_SOFT = (160, 176, 200)

FD = "/usr/share/fonts/truetype/dejavu/"
F_SANS = FD + "DejaVuSans.ttf"
F_SANS_B = FD + "DejaVuSans-Bold.ttf"
F_SERIF = FD + "DejaVuSerif.ttf"
F_SERIF_B = FD + "DejaVuSerif-Bold.ttf"

_cache = {}
def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, int(size))
    return _cache[key]

img = Image.new("RGB", (W, H), NAVY)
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

# ------------------------------------------------------------ scene art
# Each painter fills the art box (x, y, w, h) with a small drawn scene:
# a sky, a ground, and the story's subject in flat editorial shapes.

def burst(d, cx, cy, r, c):
    pts = []
    for k in range(16):
        rr = r if k % 2 == 0 else r * 0.42
        a = math.pi * k / 8
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=c)

def s_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 52, 92))
    d.ellipse([x + w - 34, y + 8, x + w - 14, y + 28], fill=(226, 220, 190))
    for bx, bw, bh in ((6, 22, 34), (32, 16, 24), (52, 26, 40), (82, 18, 28), (104, 24, 36)):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(10, 20, 40))
        for wy in range(int(y + h - bh + 5), int(y + h - 4), 8):
            d.rectangle([x + bx + 4, wy, x + bx + 7, wy + 3], fill=GOLD)
    burst(d, x + w * 0.42, y + h * 0.34, 15, RED)
    burst(d, x + w * 0.42, y + h * 0.34, 6, GOLD)

def s_papua(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 96, 66))
    d.polygon([(x, y + h), (x + w * 0.34, y + 12), (x + w * 0.62, y + h)], fill=(40, 72, 48))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.74, y + 20), (x + w, y + h)], fill=(34, 62, 42))
    d.polygon([(x + w * 0.30, y + 19), (x + w * 0.34, y + 12), (x + w * 0.38, y + 19)], fill=WHITE)
    for hx in (w * 0.16, w * 0.55, w * 0.8):
        d.polygon([(x + hx - 9, y + h - 14), (x + hx, y + h - 24), (x + hx + 9, y + h - 14)], fill=(120, 84, 50))
        d.rectangle([x + hx - 6, y + h - 14, x + hx + 6, y + h - 4], fill=(150, 112, 70))

def s_tunisia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.45], fill=(24, 44, 78))
    d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(30, 84, 120))
    for i in range(5):
        d.arc([x + 8 + i * 26, y + h * 0.52, x + 30 + i * 26, y + h * 0.72], 0, 180, fill=(120, 180, 210), width=2)
    d.polygon([(x + w * 0.30, y + h * 0.44), (x + w * 0.72, y + h * 0.44),
               (x + w * 0.64, y + h * 0.58), (x + w * 0.38, y + h * 0.58)], fill=(16, 26, 44))
    d.rectangle([x + w * 0.49, y + h * 0.16, x + w * 0.52, y + h * 0.44], fill=CREAM)
    d.polygon([(x + w * 0.52, y + h * 0.16), (x + w * 0.52, y + h * 0.40),
               (x + w * 0.68, y + h * 0.40)], fill=RED)

def s_saudi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 40, 74))
    for sx, sy in ((14, 10), (50, 6), (96, 12), (140, 8), (70, 16)):
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=CREAM)
    d.rectangle([x, y + h - 12, x + w, y + h], fill=SAND)
    pts = [(x + 8 + i * 9, y + h - 26 - int(16 * math.sin(i / 4.2))) for i in range(15)]
    d.line(pts, fill=GOLD, width=3)
    hx, hy = pts[-1]
    d.polygon([(hx, hy), (hx - 10, hy - 3), (hx - 4, hy + 5)], fill=RED)
    burst(d, hx + 4, hy, 10, RED)
    d.polygon([(x + w - 34, y + h - 40), (x + w - 16, y + h - 34), (x + w - 16, y + h - 22),
               (x + w - 25, y + h - 12), (x + w - 34, y + h - 22)], outline=CREAM, width=2)

def s_syria(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 74, 52))
    d.polygon([(x, y + h * 0.55), (x + w * 0.4, y + h * 0.38), (x + w, y + h * 0.6),
               (x + w, y + h), (x, y + h)], fill=SAND)
    d.polygon([(x, y + h * 0.75), (x + w * 0.55, y + h * 0.6), (x + w, y + h * 0.8),
               (x + w, y + h), (x, y + h)], fill=(178, 148, 100))
    burst(d, x + w * 0.62, y + h * 0.34, 14, RED_D)
    burst(d, x + w * 0.30, y + h * 0.5, 9, (150, 60, 40))
    d.ellipse([x + 16, y + 10, x + 34, y + 28], fill=(240, 200, 120))

def s_payrolls(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 58, 96))
    for bx, bw, bh in ((8, 26, 52), (40, 20, 38), (66, 30, 58), (102, 22, 44)):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(14, 26, 48))
        for wy in range(int(y + h - bh + 5), int(y + h - 5), 9):
            for wx in range(int(x + bx + 4), int(x + bx + bw - 4), 7):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(150, 170, 120))
    pts = [(x + 12, y + 14), (x + 44, y + 22), (x + 70, y + 18), (x + 108, y + 40)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x + 108, y + 40), (x + 97, y + 39), (x + 106, y + 30)], fill=RED)

def s_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 78, 116))
    d.polygon([(x, y), (x + w * 0.42, y), (x + w * 0.30, y + h * 0.4), (x, y + h * 0.5)], fill=SAND)
    d.polygon([(x + w, y + h * 0.45), (x + w, y + h), (x + w * 0.55, y + h),
               (x + w * 0.68, y + h * 0.62)], fill=SAND)
    d.polygon([(x + w * 0.36, y + h * 0.60), (x + w * 0.66, y + h * 0.60),
               (x + w * 0.61, y + h * 0.72), (x + w * 0.41, y + h * 0.72)], fill=(12, 22, 40))
    d.rectangle([x + w * 0.44, y + h * 0.50, x + w * 0.58, y + h * 0.60], fill=RED_D)
    for mx, my in ((0.30, 0.78), (0.52, 0.84), (0.72, 0.76)):
        d.ellipse([x + w * mx - 5, y + h * my - 5, x + w * mx + 5, y + h * my + 5],
                  fill=(20, 30, 44), outline=GOLD, width=1)

def s_kospi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 30, 56))
    for gx in range(10, int(w), 18):
        d.line([x + gx, y + 4, x + gx, y + h - 4], fill=(40, 62, 100), width=1)
    for gy in range(8, int(h), 14):
        d.line([x + 4, y + gy, x + w - 4, y + gy], fill=(40, 62, 100), width=1)
    pts = [(x + 8, y + 10), (x + 34, y + 8), (x + 58, y + 16), (x + 84, y + 30),
           (x + 108, y + 44), (x + w - 10, y + h - 12)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x + w - 10, y + h - 12), (x + w - 22, y + h - 13), (x + w - 12, y + h - 24)], fill=RED)

def s_nvidia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 40, 34))
    for tx in range(8, int(w), 22):
        d.line([x + tx, y + h - 8, x + tx, y + h - 20], fill=(52, 110, 84), width=2)
        d.ellipse([x + tx - 2, y + h - 24, x + tx + 2, y + h - 20], fill=(52, 110, 84))
    d.rounded_rectangle([x + w * 0.34, y + 10, x + w * 0.66, y + h - 26], 4, fill=(30, 120, 70))
    d.rectangle([x + w * 0.42, y + 20, x + w * 0.58, y + h - 36], outline=CREAM, width=2)
    pts = [(x + 12, y + 12), (x + 30, y + 20), (x + w - 30, y + h - 34), (x + w - 12, y + h - 28)]
    d.line(pts, fill=RED, width=2)

def s_rbi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 44, 84))
    d.polygon([(x + w / 2, y + 6), (x + w - 12, y + 24), (x + 12, y + 24)], fill=CREAM)
    for i in range(4):
        bx = x + 20 + i * (w - 48) / 3
        d.rectangle([bx - 4, y + 28, bx + 4, y + h - 14], fill=CREAM)
    d.rectangle([x + 10, y + h - 12, x + w - 10, y + h - 6], fill=CREAM)
    d.ellipse([x + w - 38, y + 8, x + w - 14, y + 32], fill=GOLD)
    d.text((x + w - 26, y + 19), "%", font=F(F_SANS_B, 13), fill=NAVY, anchor="mm")

def s_woolworths(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(36, 84, 52))
    d.rectangle([x + 14, y + 18, x + w - 14, y + h - 8], fill=(24, 60, 38))
    d.rectangle([x + 14, y + 18, x + w - 14, y + 30], fill=(46, 140, 74))
    for i in range(3):
        d.rectangle([x + 24 + i * 34, y + 38, x + 46 + i * 34, y + h - 16], fill=(140, 200, 160))
    d.polygon([(x + w * 0.60, y + h * 0.52), (x + w * 0.66, y + h * 0.52),
               (x + w * 0.69, y + h * 0.68), (x + w * 0.86, y + h * 0.68),
               (x + w * 0.89, y + h * 0.54), (x + w * 0.68, y + h * 0.54)],
              outline=CREAM, width=2)
    d.ellipse([x + w * 0.68, y + h * 0.72, x + w * 0.72, y + h * 0.79], fill=CREAM)
    d.ellipse([x + w * 0.82, y + h * 0.72, x + w * 0.86, y + h * 0.79], fill=CREAM)

def s_madagascar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 84, 120))
    d.polygon([(x + w * 0.40, y + 8), (x + w * 0.55, y + 4), (x + w * 0.62, y + 18),
               (x + w * 0.58, y + h - 12), (x + w * 0.47, y + h - 5),
               (x + w * 0.40, y + h * 0.5)], fill=(88, 140, 74))
    d.rectangle([x + 14, y + h - 34, x + 44, y + h - 8], fill=CREAM)
    for ly in range(int(y + h - 28), int(y + h - 12), 6):
        d.line([x + 18, ly, x + 40, ly], fill=INK_SOFT, width=2)
    d.ellipse([x + 30, y + h - 22, x + 44, y + h - 8], fill=RED)
    d.line([x + w * 0.50, y + h - 30, x + w * 0.50, y + h - 6], fill=(90, 60, 30), width=3)
    d.polygon([(x + w * 0.50, y + h - 30), (x + w * 0.38, y + h - 18), (x + w * 0.62, y + h - 18)], fill=(60, 120, 54))

def s_yoon(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(44, 48, 66))
    d.polygon([(x + w / 2, y + 4), (x + w - 10, y + 20), (x + 10, y + 20)], fill=(170, 160, 140))
    for i in range(5):
        bx = x + 18 + i * (w - 40) / 4
        d.rectangle([bx - 4, y + 24, bx + 4, y + h - 16], fill=(170, 160, 140))
    d.rectangle([x + 8, y + h - 14, x + w - 8, y + h - 8], fill=(170, 160, 140))
    d.line([x + w * 0.60, y + h * 0.42, x + w * 0.78, y + h * 0.56], fill=GOLD, width=3)
    d.ellipse([x + w * 0.76, y + h * 0.52, x + w * 0.86, y + h * 0.64], fill=GOLD)

def s_canada(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 84, 128))
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.55), (x + w * 0.55, y + h)], fill=(226, 232, 240))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.75, y + h * 0.5), (x + w, y + h)], fill=(200, 212, 228))
    pts = [(22, 2), (24, 8), (28, 4), (28, 11), (34, 8), (32, 15), (39, 14),
           (34, 20), (40, 24), (31, 25), (34, 32), (27, 29), (25, 36),
           (23, 30), (22, 43), (21, 30), (19, 36), (17, 29), (10, 32),
           (13, 25), (4, 24), (10, 20), (5, 14), (12, 15), (10, 8),
           (16, 11), (16, 4), (20, 8)]
    ox, oy = x + w * 0.36, y + 6
    d.polygon([(ox + px * 0.9, oy + py * 0.9) for px, py in pts], fill=RED)
    pts2 = [(x + w * 0.62, y + h - 14), (x + w * 0.74, y + h - 26), (x + w * 0.86, y + h - 36)]
    d.line(pts2, fill=(46, 160, 90), width=3)
    d.polygon([(x + w * 0.86, y + h - 36), (x + w * 0.76, y + h - 35), (x + w * 0.85, y + h - 26)], fill=(46, 160, 90))

def s_kim(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 62, 96))
    d.polygon([(x, y + h * 0.62), (x + w * 0.36, y + 14), (x + w * 0.7, y + h * 0.62)], fill=(30, 48, 76))
    d.polygon([(x + w * 0.55, y + h * 0.62), (x + w * 0.82, y + 24), (x + w, y + h * 0.62)], fill=(26, 42, 68))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(52, 58, 66))
    d.rounded_rectangle([x + w * 0.14, y + h * 0.40, x + w * 0.86, y + h * 0.62], 5, fill=(24, 88, 60))
    for i in range(5):
        d.rectangle([x + w * (0.19 + i * 0.13), y + h * 0.45, x + w * (0.27 + i * 0.13), y + h * 0.53], fill=(240, 220, 150))
    d.line([x + 6, y + h - 8, x + w - 6, y + h - 8], fill=CREAM2, width=2)
    for tx in range(10, int(w) - 6, 14):
        d.line([x + tx, y + h - 11, x + tx, y + h - 5], fill=CREAM2, width=1)

PAINTERS = [s_kyiv, s_papua, s_tunisia, s_saudi, s_syria, s_payrolls,
            s_hormuz, s_kospi, s_nvidia, s_rbi, s_woolworths,
            s_madagascar, s_yoon, s_canada, s_kim]

# ---------------------------------------------------------------- data
# Locked team fact list, impact order. Headline + one deck line each.
SCENES = [
    ("KYIV 14 / 88", "Killed and hurt in the 2–3 Dec strikes; the city declares a day of mourning"),
    ("PAPUA 62 DEAD", "Unrest toll: 39 in Wamena, 69 hurt, 11,111 displaced"),
    ("TUNISIA ≥23", "Migrants drowned off Mahdia — four of them children"),
    ("SAUDI 01:04 GMT", "A Houthi cruise missile toward Riyadh, intercepted"),
    ("SYRIA 6 KILLED", "IDF kills six armed suspects in the Yarmouk Basin"),
    ("PAYROLLS −6,000", "Against a +90,000 forecast; jobless holds at 4.0%"),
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
    "LEBANON — 13 detained in the Dahr al-Baidar probe",
    "MONASH IVF — the clinic mix-up inquiry widens",
    "SARA — the VP testifies (AsiaToday · Rappler)",
    "BOLTON — 6 months (CNN · WSJ · USA Today)",
    "ITALY — rail strike disrupts trains nationwide",
    "SYDNEY — 41.7°C airport · 40.3°C city (BoM)",
    "OECD — world growth seen at 3.2%",
    "KAZAKHSTAN — the rate held at 15.75%",
    "ICC — the Alston decision at The Hague",
    "MERCOSUR — the leaders' summit convenes",
    "GAMBIA — vote eve; calm in Banjul (Xinhua)",
    "WOOLWORTHS — the ACCC case runs in parallel",
    "GOLD — an intraday record on haven demand",
    "CHAMELEONE — a Requiem for the singer",
    "SOUTH KOREA — fines land on the airlines",
    "CUBA — a leaflet flight, a defection row",
    "COLOMBIA — 3 detained in a port cocaine case",
    "MERCOSUR — Argentina's position in focus",
    "NROL-132 — launch slips; SpaceX note 18:06 UTC",
    "JAPAN U-17 — a 2–1 win, Muñoz at 73'",
    "CHESS — Sindarov 5½–3½ Gukesh in Geneva (FIDE)",
    "COSAFA U-17 — youth championship play",
    "PARIS — ~40 nations on the shadow fleet (AP)",
    "KOSPI — intraday peak +2.98% before the close",
]

NOTE = ("EDITOR'S NOTE — Every story on this page is dated Friday "
        "4 December 2026 (UTC) and checked against wire or primary "
        "sources before it was set in type. The one claim we could "
        "not verify is labelled CLAIM, in the open.")
WHY = ("WHY IT MATTERS — war, markets and courts moved on the same "
       "day: Kyiv buried 14, Papua counted 62 dead, Seoul's Kospi "
       "lost 5% and a claimed mine strike turned tankers at Hormuz.")

# ---------------------------------------------------------------- map
# Coarse continent polygons in (lon, lat); Papua and Madagascar drawn
# enlarged, as the team agreed — at true scale both vanish under
# their own pins and read as open sea.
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
    dr.rectangle([x, y, x + w, y + h], fill=(24, 52, 84), outline=(60, 84, 120))
    def PX(lon): return x + 4 + (lon + 180) / 360 * (w - 8)
    def PY(lat): return y + 4 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (h - 8)
    for poly in CONTINENTS:
        dr.polygon([(PX(lon), PY(lat)) for lon, lat in poly],
                   fill=(205, 190, 150), outline=(140, 128, 96))
    return (PX, PY)

def pin(PX, PY, num, lon, lat, dx=0, dy=0, leader=False):
    bx, by = PX(lon), PY(lat)
    tx, ty = bx + dx, by + dy
    if leader:
        d = max(1.0, ((tx - bx) ** 2 + (ty - by) ** 2) ** .5)
        ex, ey = bx + (tx - bx) / d * (d - 6), by + (ty - by) / d * (d - 6)
        dr.line([bx, by, ex, ey], fill=CREAM2, width=1)
        dr.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=NAVY, outline=WHITE, width=1)
    if num <= 3:
        fill, numfill = RED, WHITE
    else:
        fill, numfill = CREAM, NAVY
    dr.ellipse([tx - 6, ty - 6, tx + 6, ty + 6], fill=fill, outline=NAVY, width=1)
    dr.text((tx, ty - 1), str(num), font=F(F_SANS_B, 7.5), fill=numfill, anchor="mm")

# ---------------------------------------------------------------- layout
MX = 16
RIGHT = W - MX

# masthead
tracked(MX, 10, "THE WORLD IN ONE DAY", F(F_SANS_B, 11), GOLD, 2.2)
tracked_r(RIGHT, 11, "39 DATED STORIES · SIX CONTINENTS · ALL TIMES UTC",
          F(F_SANS_B, 9.5), CREAM2, 1.2)
dr.text((MX - 1, 30), "FRIDAY 4 DECEMBER 2026",
        font=fit("FRIDAY 4 DECEMBER 2026", F_SERIF_B, 40, RIGHT - MX), fill=CREAM)
sub = ("Kyiv mourns 14 killed · 62 dead in Papua · Kospi −5.01% · "
       "US payrolls miss by 96,000 · a claimed mine strike at Hormuz")
dr.text((MX, 78), sub, font=fit(sub, F_SERIF, 13, RIGHT - MX), fill=CREAM2)
dr.rectangle([MX, 97, RIGHT, 100], fill=GOLD)

# editor's note
dr.rectangle([MX, 108, RIGHT, 140], outline=GOLD, width=1)
nf = F(F_SANS, 10.5)
note_lines = wrap(NOTE, nf, RIGHT - MX - 20)[:2]
for j, ln in enumerate(note_lines):
    dr.text((MX + 10, 115 + j * 13), ln, font=nf, fill=CREAM2)

# scene grid — drawn scene on top, serif headline, deck below
GX, GY, CW, CH, GAP = MX, 146, 192, 164, 7
STEPX, STEPY = CW + GAP, CH + GAP
for i, (headline, deck) in enumerate(SCENES):
    cx = GX + (i % 5) * STEPX
    cy = GY + (i // 5) * STEPY
    dr.rounded_rectangle([cx, cy, cx + CW, cy + CH], 4, fill=PANEL, outline=(60, 84, 120), width=1)
    art = Image.new("RGB", (CW - 10, 82), NAVY)
    ad = ImageDraw.Draw(art)
    PAINTERS[i](ad, 0, 0, CW - 10, 82)
    img.paste(art, (cx + 5, cy + 5))
    dr.rectangle([cx + 5, cy + 5, cx + 23, cy + 23], fill=RED if i < 3 else GOLD)
    dr.text((cx + 14, cy + 13), str(i + 1), font=F(F_SANS_B, 10),
            fill=WHITE if i < 3 else NAVY, anchor="mm")
    hf = fit(headline, F_SERIF_B, 14.5, CW - 14)
    dr.text((cx + 8, cy + 93), headline, font=hf, fill=CREAM)
    df = F(F_SANS, 9.5)
    for j, ln in enumerate(wrap(deck, df, CW - 14)[:3]):
        dr.text((cx + 8, cy + 116 + j * 12.5), ln, font=df, fill=CREAM2)

# map band
MY = GY + 3 * STEPY + 8          # 667
tracked(MX, MY, "WHERE IT HAPPENED", F(F_SANS_B, 10.5), CREAM, 1.8)
tracked_r(RIGHT, MY + 1, "RED = THE DAY'S THREE DEADLIEST STORIES", F(F_SANS_B, 8.5), RED, 1.0)
PX, PY = draw_map(MX, MY + 18, 648, 158)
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
    if i < 3:
        fill, numfill = RED, WHITE
    else:
        fill, numfill = CREAM, NAVY
    dr.ellipse([kx, ky + 2, kx + 11, ky + 13], fill=fill)
    dr.text((kx + 5.5, ky + 7), str(i + 1), font=F(F_SANS_B, 7), fill=numfill, anchor="mm")
    dr.text((kx + 16, ky + 1), name, font=kf, fill=CREAM)

# ALSO band — 24 briefs, three columns
AY = MY + 184                    # 851
tracked(MX, AY, "ALSO ON 4 DECEMBER — IN BRIEF", F(F_SANS_B, 10.5), CREAM, 1.8)
dr.rectangle([MX, AY + 17, RIGHT, AY + 19], fill=(60, 84, 120))
af = F(F_SANS, 10)
for i, line in enumerate(ALSO):
    ax = MX + (i // 8) * 336
    ay = AY + 25 + (i % 8) * 12.2
    dr.rectangle([ax, ay + 3, ax + 5, ay + 8], fill=GOLD)
    dr.text((ax + 10, ay), line, font=fit(line, F_SANS, 10, 318), fill=CREAM2)

# footer
FY = 976
dr.rectangle([MX, FY, RIGHT, FY + 2], fill=GOLD)
wf = F(F_SANS, 11)
for j, ln in enumerate(wrap(WHY, wf, RIGHT - MX)[:2]):
    dr.text((MX, FY + 8 + j * 14), ln, font=wf, fill=CREAM)
dr.text((MX, FY + 38), "Sources: AP · Reuters · FIDE · BoM · StatCan · RBI · company filings — every figure checked against the team's verified list.",
        font=F(F_SANS, 8.5), fill=INK_SOFT)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
