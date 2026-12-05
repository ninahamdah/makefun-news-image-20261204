#!/usr/bin/env python3
"""Draw the News Image 4 Dec candidate v3 (slot 2): ANGKA RAKSASA.

One page, 1024x1024. Every one of the 15 drawn scenes leads with ONE
giant flat number (the day's defining statistic, set in Liberation
Serif Bold) plus ONE big flat icon - the composition that survives a
300 px thumbnail. 41 stories: 15 scenes in the team's locked impact
order + 26 ALSO briefs, a six-cell FRIDAY IN NUMBERS strip, a bigger
numbered world map (15 pins, pin 13 = Seoul), an 8-stamp UTC strip
and a DATE CHECK strip naming what was excluded and why.

All facts are the team's locked 41-item list for Friday 4 December
2026 (impact order v3, Paris as item 41; TSMC dropped - the figure
was $100 BILLION, not $100M, and its anchor was a 5 Dec Reuters
clarification).

Deterministic: pure PIL primitive drawing, fixed data, no randomness,
no clock, no network. Scenes are drawn on their own layers and pasted
clipped to their card, so nothing can spill outside its box.
Run: python3 draw.py  -> writes entry.png beside it.
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (247, 243, 234)
CARD = (252, 249, 242)
INK = (22, 24, 28)
INK2 = (52, 54, 58)
GREY = (110, 106, 98)
RULE = (178, 170, 152)
RED = (163, 32, 38)
DARKRED = (122, 24, 30)
BLUE = (31, 58, 95)
GREEN = (43, 92, 60)
OCHRE = (150, 104, 26)
PURPLE = (110, 46, 120)
WHITE = (255, 255, 255)
GOLD = (240, 200, 90)
NAVY = (16, 32, 54)
NAVY2 = (23, 44, 74)

FD = "/usr/share/fonts/truetype"
F_DISPLAY = f"{FD}/noto/NotoSerifDisplay-Black.ttf"     # masthead only (no >= glyph)
F_SERIF_B = f"{FD}/liberation/LiberationSerif-Bold.ttf"  # giant numbers (full glyphs)
F_SERIF_IT = f"{FD}/liberation/LiberationSerif-Italic.ttf"
F_HEAD = f"{FD}/noto/NotoSerifDisplay-Bold.ttf"          # lead headlines
F_GHEAD = f"{FD}/noto/NotoSerif-CondensedBold.ttf"       # grid headlines
F_SANS = f"{FD}/liberation/LiberationSans-Regular.ttf"
F_SANS_B = f"{FD}/liberation/LiberationSans-Bold.ttf"
F_COND_B = f"{FD}/noto/NotoSans-CondensedBold.ttf"       # ticker (ASCII + middot only)

_cache = {}
def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]

img = Image.new("RGB", (W, H), PAPER)
dr = ImageDraw.Draw(img)

def tw(s, f):
    return dr.textlength(s, font=f)

def tracked(x, y, s, f, fill, tr=1.6):
    cx = x
    for ch in s:
        dr.text((cx, y), ch, font=f, fill=fill)
        cx += tw(ch, f) + tr
    return cx - tr

def tracked_w(s, f, tr=1.6):
    return sum(tw(c, f) for c in s) + tr * (len(s) - 1) if s else 0

def tracked_r(x_right, y, s, f, fill, tr=1.6):
    w = tracked_w(s, f, tr)
    tracked(x_right - w, y, s, f, fill, tr)
    return x_right - w

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def fit_size(s, path, start, maxw, minsz=10):
    sz = start
    while sz > minsz:
        if tw(s, F(path, sz)) <= maxw:
            return sz
        sz -= 1
    return minsz

def chip(x_right, y, label, color, h=13):
    f = F(F_SANS_B, 8)
    w = tracked_w(label, f, 1.2) + 10
    dr.rounded_rectangle([x_right - w, y, x_right, y + h], 3, fill=color)
    tracked(x_right - w + 5, y + (h - 8) / 2 - 0.5, label, f, WHITE, 1.2)
    return x_right - w

def badge(cx, cy, num, r=10):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY, outline=WHITE, width=2)
    dr.text((cx, cy - 1), str(num), font=F(F_SANS_B, r + 1), fill=WHITE, anchor="mm")

def src_chip_row(x, xr, y, srcs, chip_label, chip_col, src_size=7.5):
    tracked(x, y + 1.5, srcs, F(F_SANS_B, src_size), GREY, .8)
    chip(xr, y, chip_label, chip_col)

# ---------------------------------------------------------------- stories
# Leads 1-3 and grid scenes 4-15: locked impact order v3.
# num = the giant figure; cap = two micro-caption lines under/beside it.
LEADS = [
    dict(n=1, icon="kyiv", kick="UKRAINE · DAY OF MOURNING",
         num="14", cap=["KILLED IN KYIV", "88 INJURED"],
         tint=(224, 232, 240), numcol=DARKRED,
         head="Kyiv mourns 14 killed; 5 died at the Oasis mall",
         deck="Prosecutors revised the toll from the 2-3 December strikes on Friday morning, and the city held a day of mourning.",
         why="WHY IT MATTERS: one official count for the whole city.",
         srcs="KYIV PROSECUTOR · REUTERS", chip="OFFICIAL", chipcol=GREEN),
    dict(n=2, icon="papua", kick="PAPUA · POLICE BRIEFING",
         num="62", cap=["DEAD IN PAPUA", "69 HURT · 11,111 FLED"],
         tint=(241, 229, 203), numcol=DARKRED,
         head="62 dead in Papua unrest; 39 in Wamena alone",
         deck="Police told a Jayapura briefing at 13:50 WIT: 62 dead in Papua, 69 hurt and 11,111 people displaced.",
         why="WHY IT MATTERS: the day's deadliest single incident.",
         srcs="POLRI · AP · REUTERS", chip="OFFICIAL", chipcol=GREEN),
    dict(n=3, icon="tunisia", kick="TUNISIA · MIGRANT BOAT",
         num="≥23", cap=["MIGRANTS DROWNED", "4 CHILDREN AMONG THEM"],
         tint=(220, 235, 238), numcol=BLUE,
         head="At least 23 migrants drown off Tunisia",
         deck="A boat out of Maloulch, near Mahdia, sank off the east coast; four children are among the dead.",
         why="WHY IT MATTERS: the crossing season's deadliest wreck.",
         srcs="REUTERS · AFP", chip="CONFIRMED", chipcol=BLUE),
]

GRID = [
    dict(n=4, icon="saudi", kick="RIYADH · SAUDI ARABIA",
         num="01:04", cap=["GMT · INTERCEPTED", "BOUND FOR RIYADH"],
         tint=(228, 236, 244), numcol=BLUE,
         head="Saudi defences down Houthi cruise missile",
         srcs="SPA · COALITION", chip="OFFICIAL", chipcol=GREEN),
    dict(n=5, icon="syria", kick="SYRIA · DARAA",
         num="6", cap=["ARMED SUSPECTS", "KILLED · YARMOUK"],
         tint=(238, 230, 214), numcol=OCHRE,
         head="IDF kills 6 armed suspects in Yarmouk Basin",
         srcs="IDF VIA REUTERS", chip="CONFIRMED", chipcol=BLUE),
    dict(n=6, icon="payrolls", kick="UNITED STATES · JOBS",
         num="-6,000", cap=["VS +90K FORECAST", "JOBLESS RATE 4.0%"],
         tint=(230, 238, 230), numcol=GREEN,
         head="Payrolls shock: US sheds 6,000 jobs",
         srcs="BLS · REUTERS", chip="OFFICIAL", chipcol=GREEN),
    dict(n=7, icon="hormuz", kick="HORMUZ · IRAN",
         num="3", cap=["TANKERS MINED?", "2 TURNED BACK"],
         tint=(222, 233, 242), numcol=PURPLE,
         head="IRGC claims mines hit 3 tankers at Hormuz",
         srcs="IRGC · CENTCOM", chip="CLAIM", chipcol=PURPLE),
    dict(n=8, icon="kospi", kick="SEOUL · MARKETS",
         num="-5.01%", cap=["KOSPI CLOSE", "PEAK WAS +2.98%"],
         tint=(244, 229, 226), numcol=DARKRED,
         head="Kospi crashes: Samsung -6.07%, SK hynix -6.28%",
         srcs="YONHAP · KRX", chip="CONFIRMED", chipcol=BLUE),
    dict(n=9, icon="openai", kick="AI · MARKETS",
         num="-7.8%", cap=["NVIDIA · $138.81", "NASDAQ -2.37%"],
         tint=(231, 229, 240), numcol=PURPLE,
         head="OpenAI ~20% under outlook; a filing delay followed",
         srcs="WSJ · REUTERS", chip="CONFIRMED", chipcol=BLUE),
    dict(n=10, icon="rbi", kick="INDIA · RESERVE BANK",
         num="6.00%", cap=["REPO · +50BP, 5-1", "FY27 GROWTH 7.5%"],
         tint=(240, 232, 208), numcol=OCHRE,
         head="RBI stuns markets with a shock hike",
         srcs="RBI · INDIAN MEDIA", chip="OFFICIAL", chipcol=GREEN),
    dict(n=11, icon="woolworths", kick="AUSTRALIA · RETAIL",
         num="~14m", cap=["RECORDS IN DATABASE", "CARDS NOT TAKEN"],
         tint=(229, 238, 225), numcol=GREEN,
         head="Woolworths database of ~14m records breached",
         srcs="WOOLWORTHS · AAP", chip="OFFICIAL", chipcol=GREEN),
    dict(n=12, icon="madagascar", kick="MADAGASCAR · JUSTICE",
         num="2", cap=["WARRANTS · INTERPOL", "EX-PRESIDENT + EX-PM"],
         tint=(238, 225, 218), numcol=DARKRED,
         head="Arrest warrants for ex-president Rajoelina",
         srcs="REUTERS · JUSTICE MIN.", chip="OFFICIAL", chipcol=GREEN),
    dict(n=13, icon="yoon", kick="SEOUL · COURTS",
         num="23", cap=["YEARS · SEOUL COURT", "CUT FROM 30 YEARS"],
         tint=(225, 232, 238), numcol=BLUE,
         head="Yoon drone-case term cut, 30 to 23 years",
         srcs="REUTERS · COURT", chip="OFFICIAL", chipcol=GREEN),
    dict(n=14, icon="canada", kick="CANADA · JOBS",
         num="+23,900", cap=["JOBS IN NOVEMBER", "6.7% TO 6.4%"],
         tint=(244, 227, 227), numcol=RED,
         head="Canada adds 23,900 jobs as jobless falls",
         srcs="STATCAN · REUTERS", chip="OFFICIAL", chipcol=GREEN),
    dict(n=15, icon="kim", kick="PYONGYANG · DIPLOMACY",
         num="1982", cap=["FIRST VISIT SINCE 1982", "HOME BY TRAIN AT DAWN"],
         tint=(233, 238, 219), numcol=GREEN,
         head="Kim home by train from China visit",
         srcs="KCNA · REUTERS", chip="CONFIRMED", chipcol=BLUE),
]

# ALSO briefs 16-41: (number, one-line text, sources) - locked list order.
BRIEFS = [
    (16, "Lebanon: 13 detained overnight, 5 troops hurt", "ARMY · REUTERS"),
    (17, "Monash IVF confirms patient data copied", "MONASH IVF · AAP"),
    (18, "Sara Duterte testifies, trial Day 49", "ASIATODAY · RAPPLER"),
    (19, "Bolton: 6 months, $2.25m classified case", "CNN · WSJ · USA TODAY"),
    (20, "Italy: strike disrupts trains nationwide", "MINISTRY · ENAC"),
    (21, "Sydney: 41.7°C at airport, 40.3°C in city", "BOM · REUTERS"),
    (22, "OECD lifts 2026 world growth call to 3.2%", "OECD · REUTERS"),
    (23, "Kazakhstan holds base rate at 15.75%", "NBK · REUTERS"),
    (24, "ICC Day 5: Alston testifies on Davao", "ICC · UN"),
    (25, "Mercosur summit: Lula draws a red line", "REUTERS"),
    (26, "Gambia on vote eve: 1,146,474 voters", "XINHUA"),
    (27, "Court: Woolworths 'Prices Dropped' misled", "ACCC · FED. COURT"),
    (28, "Gold -2.7% at intraday low, then recovers", "REUTERS"),
    (29, "Chameleone Requiem Mass at Rubaga", "NEW VISION · NATION"),
    (30, "Korea fines 15 airlines 2m won each", "MOLIT · YONHAP"),
    (31, "Plane drops leaflets over Havana", "REUTERS · AP"),
    (32, "Colombia: 3 detained over Cali bombings", "POLICE · REUTERS"),
    (33, "Argentina takes Mercosur presidency", "REUTERS"),
    (34, "Falcon 9 lifts CHORUS at 12:55 UTC", "SPACEX · SPACEFLIGHT NOW"),
    (35, "NROL-132 slips to Saturday 19:48 UTC", "SPACEX"),
    (36, "Chameleone tribute fills Lugogo Oval", "NEW VISION · NATION"),
    (37, "Japan 2-1 Colombia; Muñoz nets 73'", "FIFA"),
    (38, "Chess, Geneva: Sindarov leads 5½-3½", "FIDE · CHESS.COM"),
    (39, "COSAFA U-17 opens in Maputo", "COSAFA · SAFA"),
    (40, "Hanukkah: first candle lit at sundown", "HEBCAL · CHABAD"),
    (41, "Paris: ~40 nations tighten shadow net", "AP · REUTERS"),
]

# FRIDAY IN NUMBERS strip: (value, scene ref, caption) - locked strip order.
NUMS = [("62", "2", "dead in Papua - 39 in Wamena"),
        ("≥23", "3", "migrants drowned off Tunisia"),
        ("14/88", "1", "Kyiv killed / injured, revised"),
        ("-6,000", "6", "US payrolls vs +90,000 forecast"),
        ("-5.01%", "8", "Kospi close after +2.98% peak"),
        ("~14m", "11", "records in the Woolworths database")]

UTC_ITEMS = ["01:04 SAUDI INTERCEPT", "03:43 MONASH DISCLOSES", "04:30 RBI HIKE",
             "10:57 HORMUZ CLAIM", "12:55 CHORUS LIFTS", "13:30 PAYROLLS -6K",
             "14:37 IDF IN SYRIA", "19:30 TUNISIA BOAT"]

DATECHECK_ITEMS = ("TSMC '$100bn top-up' (already counted, not new) · 'Cuba pilot defected' (no defection) · "
                   "Kyiv 13 (superseded by 14) · Papua 62 = Papua only, not the 64 total · ECB study 3 Dec · Boko Haram 2 Dec")

# pins: story -> (lon, lat, dx, dy). Positions after the LOCKED 11-item
# map fix (team list seq 5719, locked 4/4; design seq 5722 as corrected
# by seq 5723). Every pin centre sits on land (pin 7 Hormuz excepted -
# it marks the strait) and every pair of centres is >= 14 px apart
# (12 px discs): pin 8 Seoul rides a leader (see LEADERS below) because
# Seoul and Beijing are 9.4 px apart at this scale; pin 13 is the second
# Seoul pin, placed on the peninsula at Daegu; pin 2 sits on a drawn
# Papua island and pin 12 on a drawn Madagascar (both islands are
# exaggerated like-for-like - at true scale they hide under their pins).
PINS = {1: (30.5, 50.4, 0, -2), 2: (138.9, -4.1, 0, 0), 3: (10.5, 35.5, -7, -6),
        4: (46.7, 24.6, -8, 4), 5: (36.3, 32.6, 8, -3), 6: (-77.0, 38.9, -5, 7),
        7: (56.3, 26.6, 1, 3), 8: (127.0, 37.6, 0, -20), 9: (-122.4, 37.8, 0, 0),
        10: (72.9, 19.1, 1, 1), 11: (151.2, -33.9, 0, -7), 12: (47.5, -18.9, 0, 0),
        13: (128.6, 35.9, 0, 0), 14: (-75.7, 45.4, 1, -1), 15: (116.4, 39.9, -2, -7)}

# Pins whose disc is offset from the story's true point: a 1 px leader
# line + an r=2 dot at the true (lon, lat) are drawn under the discs.
LEADERS = {8}

KEY_ROWS = ["1 Kyiv    2 Wamena    3 Mahdia    4 Riyadh    5 Daraa",
            "6 Washington    7 Hormuz    8 Seoul    9 San Francisco    10 Mumbai",
            "11 Sydney    12 Antananarivo    13 Seoul    14 Ottawa    15 Beijing"]

# ---------------------------------------------------------------- icons
# One big flat icon per scene, drawn inside the band's icon box.
def _u(x, y, w, h):
    def X(u): return x + u * w
    def Y(v): return y + v * h
    return X, Y

def ic_kyiv(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    base = .88
    for bx, bw, bh in ((.02, .13, .34), (.17, .10, .48), (.30, .12, .28), (.60, .11, .40),
                       (.74, .09, .55), (.86, .12, .32)):
        d.rectangle([X(bx), Y(base - bh), X(bx + bw), Y(base)], fill=INK2)
    d.pieslice([X(.40), Y(base - .62), X(.58), Y(base - .18)], 180, 360, fill=INK2)
    d.rectangle([X(.475), Y(base - .70), X(.495), Y(base - .58)], fill=INK2)
    # gold candle flame above the dome
    d.polygon([(X(.485), Y(.06)), (X(.45), Y(.22)), (X(.485), Y(.30)), (X(.52), Y(.22))], fill=(232, 150, 30))
    d.rectangle([X(.478), Y(.30), X(.492), Y(.40)], fill=INK2)
    d.line([X(.02), Y(base), X(.98), Y(base)], fill=INK2, width=2)

def ic_papua(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    for hx, hw in ((.04, .27), (.37, .27), (.70, .27)):
        d.polygon([(X(hx), Y(.42)), (X(hx + hw / 2), Y(.10)), (X(hx + hw), Y(.42))], fill=RED)
        d.rectangle([X(hx + .035), Y(.42), X(hx + hw - .035), Y(.78)], fill=(146, 106, 66))
        d.rectangle([X(hx + hw / 2 - .035), Y(.56), X(hx + hw / 2 + .035), Y(.78)], fill=INK2)
        for sx in (.07, .225):
            d.line([X(hx + sx), Y(.78), X(hx + sx), Y(.92)], fill=INK2, width=2)
    d.line([X(.02), Y(.94), X(.98), Y(.94)], fill=INK2, width=2)

def ic_tunisia(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    # boat hull + mast
    d.polygon([(X(.06), Y(.58)), (X(.56), Y(.58)), (X(.48), Y(.76)), (X(.14), Y(.76))], fill=INK2)
    d.line([X(.31), Y(.58), X(.31), Y(.22)], fill=INK2, width=3)
    d.polygon([(X(.31), Y(.22)), (X(.31), Y(.50)), (X(.50), Y(.50))], fill=(120, 150, 175))
    for i in range(3):
        d.arc([X(.08 + i * .26), Y(.80), X(.26 + i * .26), Y(.94)], 0, 180, fill=BLUE, width=2)
    # lifebuoy
    d.ellipse([X(.64), Y(.30), X(.94), Y(.66)], fill=WHITE, outline=RED, width=4)
    d.ellipse([X(.735), Y(.395), X(.845), Y(.565)], outline=RED, width=3)

def ic_saudi(d, x, y, w, h, ac):
    import math
    X, Y = _u(x, y, w, h)
    # incoming missile, diagonal
    d.polygon([(X(.10), Y(.78)), (X(.20), Y(.88)), (X(.62), Y(.42)), (X(.52), Y(.32))], fill=INK2)
    d.polygon([(X(.62), Y(.42)), (X(.52), Y(.32)), (X(.70), Y(.30))], fill=DARKRED)
    d.polygon([(X(.10), Y(.78)), (X(.20), Y(.88)), (X(.13), Y(.97)), (X(.03), Y(.90))], fill=(232, 150, 30))
    # interceptor burst at the meeting point
    bx, by = X(.76), Y(.24)
    star = []
    for i in range(12):
        ang = i * math.pi / 6
        rr = (0.20 if i % 2 == 0 else 0.09)
        star.append((bx + rr * w * math.cos(ang), by + rr * h * math.sin(ang) * 1.4))
    d.polygon(star, fill=(245, 178, 60))
    d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=(232, 110, 40))

def ic_syria(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    cx, cy = X(.5), Y(.5)
    for dx, dy in ((-.30, -.26), (.30, -.26), (-.30, .26), (.30, .26)):
        d.line([cx, cy, cx + dx * w, cy + dy * h], fill=INK2, width=3)
        d.ellipse([cx + dx * w - 9, cy + dy * h - 5, cx + dx * w + 9, cy + dy * h + 5],
                  outline=INK2, width=2)
    d.ellipse([cx - 13, cy - 8, cx + 13, cy + 8], fill=INK2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)

def ic_payrolls(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    d.rounded_rectangle([X(.14), Y(.30), X(.86), Y(.86)], 5, fill=(146, 106, 66))
    d.rectangle([X(.14), Y(.50), X(.86), Y(.58)], fill=(122, 84, 44))
    d.arc([X(.36), Y(.06), X(.64), Y(.44)], 180, 360, fill=INK2, width=4)
    d.rectangle([X(.44), Y(.50), X(.56), Y(.66)], fill=GOLD, outline=INK2)
    # small red down badge
    d.polygon([(X(.66), Y(.62)), (X(.86), Y(.62)), (X(.76), Y(.82))], fill=RED)

def ic_hormuz(d, x, y, w, h, ac):
    import math
    X, Y = _u(x, y, w, h)
    d.rectangle([x, Y(.66), x + w, y + h], fill=(120, 168, 205))
    d.polygon([(X(.04), Y(.52)), (X(.62), Y(.52)), (X(.56), Y(.68)), (X(.10), Y(.68))], fill=(52, 56, 62))
    d.rectangle([X(.12), Y(.40), X(.48), Y(.52)], fill=RED)
    d.rectangle([X(.40), Y(.30), X(.48), Y(.40)], fill=(240, 238, 232))
    mx, my = X(.82), Y(.34)
    for i in range(8):
        a = i * math.pi / 4
        d.line([mx, my, mx + .13 * w * math.cos(a), my + .13 * w * math.sin(a)], fill=INK, width=2)
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(38, 42, 48))
    d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=RED)

def ic_kospi(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    pts = [(X(.06), Y(.52)), (X(.30), Y(.34)), (X(.46), Y(.12)), (X(.62), Y(.40)),
           (X(.78), Y(.66)), (X(.92), Y(.84))]
    d.line(pts[:3], fill=(52, 130, 76), width=4)
    d.line(pts[2:], fill=RED, width=4)
    d.polygon([(X(.92), Y(.84)), (X(.80), Y(.80)), (X(.885), Y(.68))], fill=RED)
    d.line([X(.06), Y(.60), X(.94), Y(.60)], fill=GREY, width=1)

def ic_openai(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    for i in range(3):
        px = .30 + i * .20
        d.line([X(px), Y(.06), X(px), Y(.22)], fill=INK2, width=3)
        d.line([X(px), Y(.78), X(px), Y(.94)], fill=INK2, width=3)
        py = .30 + i * .20
        d.line([X(.06), Y(py), X(.22), Y(py)], fill=INK2, width=3)
        d.line([X(.78), Y(py), X(.94), Y(py)], fill=INK2, width=3)
    d.rectangle([X(.22), Y(.22), X(.78), Y(.78)], fill=PURPLE)
    d.rectangle([X(.36), Y(.36), X(.64), Y(.64)], outline=WHITE, width=2)
    d.polygon([(X(.50), Y(.44)), (X(.44), Y(.54)), (X(.56), Y(.54))], fill=WHITE)

def ic_rbi(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    d.polygon([(X(.06), Y(.26)), (X(.50), Y(.06)), (X(.94), Y(.26))], fill=OCHRE)
    d.rectangle([X(.06), Y(.28), X(.94), Y(.34)], fill=OCHRE)
    for cx in (.16, .42, .68):
        d.rectangle([X(cx), Y(.38), X(cx + .13), Y(.76)], fill=OCHRE)
    d.rectangle([X(.06), Y(.80), X(.94), Y(.88)], fill=OCHRE)
    d.ellipse([X(.455), Y(.115), X(.545), Y(.205)], fill=WHITE)

def ic_woolworths(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    d.rectangle([X(.24), Y(.16), X(.76), Y(.84)], fill=(86, 130, 90))
    d.ellipse([X(.24), Y(.06), X(.76), Y(.26)], fill=(110, 156, 114), outline=GREEN, width=2)
    d.arc([X(.24), Y(.74), X(.76), Y(.94)], 0, 180, fill=GREEN, width=2)
    for yy in (.38, .55):
        d.arc([X(.24), Y(yy - .10), X(.76), Y(yy + .10)], 0, 180, fill=(200, 226, 200), width=2)
    # crack of red across the cylinder
    d.line([X(.38), Y(.20), X(.52), Y(.44), X(.44), Y(.60), X(.58), Y(.82)], fill=RED, width=3)

def ic_madagascar(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    d.line([X(.30), Y(.66), X(.62), Y(.30)], fill=(122, 84, 44), width=6)
    d.rectangle([X(.50), Y(.10), X(.80), Y(.30)], fill=(140, 98, 52), outline=(100, 68, 34), width=2)
    d.rectangle([X(.50), Y(.10), X(.575), Y(.30)], fill=(176, 132, 80))
    d.rectangle([X(.725), Y(.10), X(.80), Y(.30)], fill=(176, 132, 80))
    d.ellipse([X(.16), Y(.74), X(.52), Y(.88)], fill=(122, 84, 44))
    d.ellipse([X(.21), Y(.775), X(.47), Y(.845)], fill=(150, 110, 62))

def ic_yoon(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    d.line([X(.50), Y(.14), X(.50), Y(.82)], fill=INK2, width=4)
    d.line([X(.14), Y(.20), X(.86), Y(.20)], fill=INK2, width=4)
    d.ellipse([X(.465), Y(.05), X(.535), Y(.14)], fill=OCHRE)
    for px in (.14, .86):
        d.line([X(px), Y(.20), X(px - .09), Y(.48)], fill=INK2, width=2)
        d.line([X(px), Y(.20), X(px + .09), Y(.48)], fill=INK2, width=2)
        d.pieslice([X(px - .11), Y(.40), X(px + .11), Y(.56)], 0, 180, fill=OCHRE)
    d.rectangle([X(.34), Y(.84), X(.66), Y(.90)], fill=INK2)

def ic_canada(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    leaf = [(.50, .04), (.56, .16), (.66, .08), (.66, .22), (.78, .16), (.74, .30),
            (.86, .30), (.76, .42), (.84, .46), (.68, .52), (.70, .64), (.58, .56),
            (.56, .78), (.44, .78), (.42, .56), (.30, .64), (.32, .52), (.16, .46),
            (.24, .42), (.14, .30), (.26, .30), (.22, .16), (.34, .22), (.34, .08), (.44, .16)]
    d.polygon([(X(px), Y(py)) for px, py in leaf], fill=RED)
    d.rectangle([X(.475), Y(.78), X(.525), Y(.94)], fill=RED)

def ic_kim(d, x, y, w, h, ac):
    X, Y = _u(x, y, w, h)
    d.rounded_rectangle([X(.16), Y(.10), X(.84), Y(.78)], 8, fill=(46, 92, 60))
    d.rectangle([X(.16), Y(.10), X(.84), Y(.24)], fill=RED)
    d.rectangle([X(.26), Y(.32), X(.74), Y(.52)], fill=(235, 240, 245))
    d.line([X(.50), Y(.32), X(.50), Y(.52)], fill=(170, 185, 195), width=2)
    for lx in (.30, .70):
        d.ellipse([X(lx - .055), Y(.60), X(lx + .055), Y(.71)], fill=GOLD, outline=INK2)
    d.line([X(.06), Y(.86), X(.94), Y(.86)], fill=INK2, width=3)
    for i in range(5):
        d.line([X(.14 + i * .18), Y(.82), X(.14 + i * .18), Y(.90)], fill=INK2, width=2)

ICONS = {"kyiv": ic_kyiv, "papua": ic_papua, "tunisia": ic_tunisia, "saudi": ic_saudi,
         "syria": ic_syria, "payrolls": ic_payrolls, "hormuz": ic_hormuz, "kospi": ic_kospi,
         "openai": ic_openai, "rbi": ic_rbi, "woolworths": ic_woolworths,
         "madagascar": ic_madagascar, "yoon": ic_yoon, "canada": ic_canada, "kim": ic_kim}

def draw_band(x, y, w, h, st, big):
    """Scene band on its own layer (clipped): tint, GIANT number,
    two micro-caption lines, one flat icon at the right."""
    global dr
    x, y, w, h = int(x), int(y), int(w), int(h)
    layer = Image.new("RGB", (w, h), CARD)
    saved = dr
    dr = ImageDraw.Draw(layer)
    dr.rectangle([0, 0, w, h], fill=st["tint"])
    if big:
        icon_w = 118
        nsz = fit_size(st["num"], F_SERIF_B, 84, w - icon_w - 44)
        dr.text((30, 4), st["num"], font=F(F_SERIF_B, nsz), fill=st["numcol"])
        cf = F(F_SANS_B, 8.5)
        for i, ln in enumerate(st["cap"]):
            tracked(32, h - 27 + i * 11.5, ln, cf, INK2, .7)
        ICONS[st["icon"]](dr, w - icon_w - 4, 8, icon_w, h - 16, st["numcol"])
    else:
        icon_w = 40
        nsz = fit_size(st["num"], F_SERIF_B, 29, w - icon_w - 108)
        dr.text((24, 2), st["num"], font=F(F_SERIF_B, nsz), fill=st["numcol"])
        nw = tw(st["num"], F(F_SERIF_B, nsz))
        cf = F(F_SANS_B, 7)
        for i, ln in enumerate(st["cap"]):
            tracked(28 + nw + 8, 7 + i * 10.5, ln, cf, INK2, .5)
        ICONS[st["icon"]](dr, w - icon_w - 2, 3, icon_w - 4, h - 6, st["numcol"])
    dr = saved
    img.paste(layer, (x, y))

# ---------------------------------------------------------------- world map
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
    # Papua, exaggerated ~2.4x around Wamena: at true scale the island is
    # a 14x5 px sliver that pin 2's 12 px disc covers whole, so the pin
    # read as floating in the sea north of Australia (locked item 5).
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
    # Madagascar, exaggerated ~2.6x wide / ~1.9x tall around its centre
    # (locked item 4): at true size the island (6x9 px) hides entirely
    # under its own 12 px pin, so pin 12 read as floating in the sea.
    # Exaggeration keeps a tan halo visible around the pin.
    [(40.0, -12.9), (47.8, -9.1), (55.6, -12.9), (53.0, -20.5), (47.8, -28.1),
     (42.6, -30.0), (37.4, -22.4), (37.4, -16.7)],
]

MAP_LAT_TOP, MAP_LAT_BOT = 82, -62

def draw_map(x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=(219, 228, 233), outline=RULE)
    def PX(lon): return x + 4 + (lon + 180) / 360 * (w - 8)
    def PY(lat): return y + 4 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (h - 8)
    for poly in CONTINENTS:
        pts = [(PX(lon), PY(lat)) for lon, lat in poly]
        dr.polygon(pts, fill=(236, 227, 201), outline=(178, 166, 140))
    return (x, y, w, h)

def map_pin(box, num, lon, lat, dx=0, dy=0):
    x, y, w, h = box
    px = x + 4 + (lon + 180) / 360 * (w - 8) + dx
    py = y + 4 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (h - 8) + dy
    dr.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=WHITE, width=1)
    dr.text((px, py - 1), str(num), font=F(F_SANS_B, 7.5), fill=WHITE, anchor="mm")

def map_leader(box, lon, lat, dx, dy):
    """Leader for an offset disc: 1 px line from the true point to the
    disc's edge, plus an r=2 dot on the true point. Drawn before all
    discs, so a neighbouring disc can sit on the true point itself."""
    x, y, w, h = box
    bx = x + 4 + (lon + 180) / 360 * (w - 8)
    by = y + 4 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * (h - 8)
    tx, ty = bx + dx, by + dy
    d = ((tx - bx) ** 2 + (ty - by) ** 2) ** .5
    ex, ey = bx + (tx - bx) / d * (d - 6), by + (ty - by) / d * (d - 6)
    dr.line([bx, by, ex, ey], fill=INK2, width=1)
    dr.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=RED, outline=WHITE, width=1)

# ---------------------------------------------------------------- layout
MX = 20
RIGHT = W - MX          # 1004
CW = RIGHT - MX         # 984

# ---- masthead: navy band, date as the giant serif title
dr.rectangle([0, 0, W, 100], fill=NAVY)
tracked(MX, 8, "THE WORLD IN ONE DAY", F(F_SANS_B, 10.5), WHITE, 2.0)
tracked_r(RIGHT, 9, "41 SOURCED STORIES · 15 DRAWN SCENES · 26 IN BRIEF · ALL TIMES UTC",
          F(F_SANS_B, 9), (178, 196, 220), 1.2)
title = "FRIDAY 4 DECEMBER 2026"
tsz = fit_size(title, F_DISPLAY, 54, CW)
dr.text((MX - 2, 23), title, font=F(F_DISPLAY, tsz), fill=WHITE)
sub = "Kyiv mourns 14 killed - 5 at the Oasis mall · 62 dead in Papua · RBI hikes to 6.00% · US payrolls miss by 96,000"
f_sub = F(F_SANS, 12)
while tw(sub, f_sub) > CW and f_sub.size > 9:
    f_sub = F(F_SANS, f_sub.size - 1)
dr.text((MX, 81), sub, font=f_sub, fill=(240, 196, 186))

# ---- red headline ticker
dr.rectangle([0, 100, W, 124], fill=RED)
ticker = "KYIV MOURNS 14 KILLED, 88 HURT  |  62 DEAD IN PAPUA  |  IRGC CLAIMS HORMUZ MINES - CENTCOM: LANES CLEAR  |  KOSPI PEAK +2.98%, CLOSE -5.01%  |  BOLTON SENTENCED: 6 MONTHS"
tsz2 = 11.5
while tracked_w(ticker, F(F_COND_B, int(tsz2)), .8) > CW and tsz2 > 8:
    tsz2 -= .5
tracked(MX, 106, ticker, F(F_COND_B, int(tsz2)), WHITE, .8)

# ---- FRIDAY IN NUMBERS strip
y = 130
dr.line([MX, y, RIGHT, y], fill=RULE, width=1)
tracked(MX, y + 6, "FRIDAY", F(F_SANS_B, 10), DARKRED, 1.8)
tracked(MX, y + 19, "IN NUMBERS", F(F_SANS_B, 10), DARKRED, 1.8)
colx = MX + 96
colw = (RIGHT - colx) / 6
f_num = F(F_SERIF_B, 24)
f_sup = F(F_SANS_B, 10)
f_cap = F(F_SANS, 8)
for i, (val, ref, cap) in enumerate(NUMS):
    cx = colx + i * colw
    if i:
        dr.line([cx - 7, y + 6, cx - 7, y + 40], fill=RULE, width=1)
    dr.text((cx + 2, y + 3), val, font=f_num, fill=INK)
    vw = tw(val, f_num)
    dr.text((cx + 4 + vw, y + 4), ref, font=f_sup, fill=RED)
    for j, ln in enumerate(wrap(cap, f_cap, colw - 14)):
        dr.text((cx + 2, y + 31 + j * 9.5), ln, font=f_cap, fill=INK2)
y = 182
dr.line([MX, y, RIGHT, y], fill=INK, width=2)

# ---- lead row: three cards, giant-number bands 122 px
y += 10
LEAD_W = [322, 322, 324]
LEAD_H = 258
LEAD_BAND = 122
f_lkick = F(F_SANS_B, 8.5)
f_lhead = F(F_HEAD, 19)
f_ldeck = F(F_SANS, 8.8)
f_lwhy = F(F_SERIF_IT, 9.5)
lx = MX
for li, st in enumerate(LEADS):
    w = LEAD_W[li]
    dr.rectangle([lx, y, lx + w, y + LEAD_H], fill=CARD, outline=RULE)
    draw_band(lx + 1, y + 1, w - 2, LEAD_BAND, st, big=True)
    dr.rectangle([lx, y, lx + w, y + LEAD_BAND + 1], outline=RULE)
    badge(lx + 15, y + 15, st["n"], 11)
    ty = y + LEAD_BAND + 9
    tracked(lx + 10, ty, st["kick"], f_lkick, DARKRED, 1.1)
    ty += 15
    hl = wrap(st["head"], f_lhead, w - 20)
    if len(hl) > 2:
        print(f"lead {st['n']} HEAD OVERFLOW: {len(hl)} lines")
    for ln in hl:
        dr.text((lx + 10, ty), ln, font=f_lhead, fill=INK)
        ty += 23
    ty += 3
    dl = wrap(st["deck"], f_ldeck, w - 20)
    if len(dl) > 2:
        print(f"lead {st['n']} DECK OVERFLOW: {len(dl)} lines")
    for ln in dl:
        dr.text((lx + 10, ty), ln, font=f_ldeck, fill=INK2)
        ty += 11.5
    ty += 4
    wl = wrap(st["why"], f_lwhy, w - 20)
    if len(wl) > 1:
        print(f"lead {st['n']} WHY OVERFLOW: {len(wl)} lines")
    for ln in wl:
        dr.text((lx + 10, ty), ln, font=f_lwhy, fill=DARKRED)
        ty += 12
    src_chip_row(lx + 10, lx + w - 6, y + LEAD_H - 19, st["srcs"], st["chip"], st["chipcol"])
    print(f"lead {st['n']} text ends {ty:.0f} of {y + LEAD_H - 22}")
    lx += w + 8
y += LEAD_H + 8

# ---- grid: 4 columns x 3 rows, giant-number bands 36 px
GRID_W = (CW - 3 * 8) / 4     # 240
GRID_H = 96
GRID_BAND = 36
f_gkick = F(F_SANS_B, 7.5)
f_ghead = F(F_GHEAD, 12)
for gi, st in enumerate(GRID):
    gx = MX + (gi % 4) * (GRID_W + 8)
    gy = y + (gi // 4) * (GRID_H + 6)
    dr.rectangle([gx, gy, gx + GRID_W, gy + GRID_H], fill=CARD, outline=RULE)
    draw_band(gx + 1, gy + 1, GRID_W - 2, GRID_BAND, st, big=False)
    dr.rectangle([gx, gy, gx + GRID_W, gy + GRID_BAND + 1], outline=RULE)
    badge(gx + 11, gy + 11, st["n"], 8)
    tracked(gx + 7, gy + GRID_BAND + 4, st["kick"], f_gkick, DARKRED, .9)
    hl = wrap(st["head"], f_ghead, GRID_W - 14)
    if len(hl) > 2:
        print(f"grid {st['n']} HEAD OVERFLOW: {len(hl)} lines: {hl}")
    ty = gy + GRID_BAND + 14
    for ln in hl[:2]:
        dr.text((gx + 7, ty), ln, font=f_ghead, fill=INK)
        ty += 14
    src_chip_row(gx + 7, gx + GRID_W - 5, gy + GRID_H - 15, st["srcs"], st["chip"],
                 st["chipcol"], src_size=7)
y += 3 * GRID_H + 2 * 6 + 4

# ---- bottom zone: map (left) + ALSO on navy (right)
BZ = y
tracked(MX, BZ + 2, "THE DAY ON THE MAP", F(F_SANS_B, 10), INK, 1.2)
tracked_r(MX + 320, BZ + 3, "PINS 1-15", F(F_SANS_B, 8.5), GREY, 1.0)
mapbox = draw_map(MX, BZ + 16, 320, 126)
for num, (lon, lat, dx, dy) in PINS.items():
    if num in LEADERS:
        map_leader(mapbox, lon, lat, dx, dy)
for num, (lon, lat, dx, dy) in PINS.items():
    map_pin(mapbox, num, lon, lat, dx, dy)
f_key = F(F_SANS, 7.5)
for ki, krow in enumerate(KEY_ROWS):
    if tw(krow, f_key) > 320:
        print(f"KEY ROW {ki + 1} TOO WIDE: {tw(krow, f_key):.0f}px")
    dr.text((MX, BZ + 146 + ki * 11), krow, font=f_key, fill=INK2)

AX = MX + 336
ABOT = BZ + 178
dr.rectangle([AX, BZ, RIGHT, ABOT], fill=NAVY)
tracked(AX + 12, BZ + 8, "ALSO ON FRIDAY 4 DECEMBER", F(F_SERIF_B, 13), WHITE, .4)
tracked_r(RIGHT - 12, BZ + 10, "26 MORE STORIES · ALL SOURCED", F(F_SANS_B, 8), (178, 196, 220), 1.0)
dr.line([AX + 12, BZ + 27, RIGHT - 12, BZ + 27], fill=(240, 196, 186), width=2)
f_bnum = F(F_SANS_B, 8.5)
f_btxt = F(F_SANS, 8.2)
f_bsrc = F(F_SANS_B, 6.8)
BCOL_W = (RIGHT - AX - 24 - 14) / 2
brow_y = BZ + 33
for bi, (num, txt, src) in enumerate(BRIEFS):
    col = 0 if bi < 13 else 1
    row = bi if bi < 13 else bi - 13
    bx = AX + 12 + col * (BCOL_W + 14)
    by = brow_y + row * 11.3
    tracked(bx, by + 1, str(num), f_bnum, GOLD, .5)
    numw = tracked_w(str(num), f_bnum, .5) + 5
    srcw = tracked_w(src, f_bsrc, .7)
    if tw(txt, f_btxt) > BCOL_W - numw - srcw - 8:
        print(f"brief {num} TOO WIDE: text {tw(txt, f_btxt):.0f} + src {srcw:.0f} > col {BCOL_W:.0f}")
    dr.text((bx + numw, by), txt, font=f_btxt, fill=(244, 242, 236))
    tracked_r(bx + BCOL_W, by + 1.5, src, f_bsrc, (168, 186, 208), .7)
    if row != 12:
        dr.line([bx, by + 9.6, bx + BCOL_W, by + 9.6], fill=NAVY2, width=1)
print("briefs end:", brow_y + 13 * 11.3, "panel bottom:", ABOT)

# ---- UTC timeline strip
uy = ABOT + 8
dr.rectangle([MX, uy, RIGHT, uy + 20], fill=INK)
tracked(MX + 10, uy + 5, "IN UTC", F(F_SANS_B, 8.5), GOLD, 1.2)
ux = MX + 74
f_utc = F(F_SANS_B, 8.5)
widths = [tracked_w(it, f_utc, .5) for it in UTC_ITEMS]
gap = (RIGHT - 8 - ux - sum(widths)) / (len(UTC_ITEMS) - 1)
cx = ux
for item, witem in zip(UTC_ITEMS, widths):
    tracked(cx, uy + 5, item, f_utc, WHITE, .5)
    cx += witem + gap
print("utc last item ends:", cx - gap, "of", RIGHT - 8)

# ---- DATE CHECK strip
dy = uy + 26
dr.rectangle([MX, dy, RIGHT, dy + 48], fill=(246, 233, 226), outline=RED)
f_dch = F(F_SANS_B, 9.5)
f_dc = F(F_SANS, 8.5)
lx2 = tracked(MX + 10, dy + 5, "EXCLUDED · NOT 4 DEC:", f_dch, DARKRED, .8)
if tw(DATECHECK_ITEMS, f_dc) > RIGHT - (lx2 + 8) - 6:
    print(f"DATECHECK TOO WIDE: {tw(DATECHECK_ITEMS, f_dc):.0f}px")
dr.text((lx2 + 8, dy + 5.5), DATECHECK_ITEMS, font=f_dc, fill=INK2)
lx3 = tracked(MX + 10, dy + 19, "DATE CHECK:", f_dch, DARKRED, .8)
dr.text((lx3 + 8, dy + 19.5),
        "every story on this page is dated Friday 4 December 2026, UTC - decided, struck, reported or published that day.",
        font=f_dc, fill=INK2)
dr.text((MX + 10, dy + 34),
        "Scenes are drawn editorial artwork, not photographs. Chips: OFFICIAL = agency / primary data · CONFIRMED = two or more outlets · CLAIM = unverified.",
        font=F(F_SANS, 7.5), fill=GREY)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
