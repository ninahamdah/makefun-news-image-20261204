#!/usr/bin/env python3
"""Draw the News Image 4 Dec candidate v1: the FRONT PAGE.

One page, 1024x1024, classic newspaper front page modelled on the
current #1 of this edition (bjh33396fan-hash): navy masthead with the
date as the giant serif title, red headline ticker, superscript
numbers strip, three lead cards + 5x2 grid (13 drawn scenes, each
with a verdict chip), WHY IT MATTERS on the leads, numbered world
map (pins 1-13), ALSO brief block on navy, a UTC timeline strip and
a DATE CHECK strip.

26 stories: 13 scenes + 13 briefs, all Friday 4 December 2026.
Every scene is drawn on its own layer and pasted clipped to its box
(draw_scene), so no element can spill outside its card.

Deterministic: pure PIL primitive drawing, fixed data, no randomness,
no clock, no network.
Run: python3 draw.py  -> writes entry.png beside it.
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (247, 243, 234)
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
F_SERIF_BLACK = f"{FD}/noto/NotoSerifDisplay-Black.ttf"
F_SERIF_BOLD = f"{FD}/noto/NotoSerifDisplay-Bold.ttf"
F_SERIF_IT = f"{FD}/liberation/LiberationSerif-Italic.ttf"
F_SANS = f"{FD}/liberation/LiberationSans-Regular.ttf"
F_SANS_B = f"{FD}/liberation/LiberationSans-Bold.ttf"
F_COND_B = f"{FD}/noto/NotoSans-CondensedBold.ttf"
F_SERIF_CB = f"{FD}/noto/NotoSerif-CondensedBold.ttf"
F_SERIF = f"{FD}/noto/NotoSerifDisplay-Bold.ttf"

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

def fit_size(s, path, start, maxw, minsz=10, tracked_tr=None):
    sz = start
    while sz > minsz:
        f = F(path, sz)
        w = tracked_w(s, f, tracked_tr) if tracked_tr else tw(s, f)
        if w <= maxw:
            return sz
        sz -= 1
    return minsz

def chip(x_right, y, label, color):
    f = F(F_SANS_B, 8)
    w = tracked_w(label, f, 1.2) + 10
    dr.rounded_rectangle([x_right - w, y, x_right, y + 13], 3, fill=color)
    tracked(x_right - w + 5, y + 2.5, label, f, WHITE, 1.2)
    return x_right - w

# ---------------------------------------------------------------- stories
PAGE = [
    dict(n=1, scene="mall", kick="UKRAINE · DAY OF MOURNING", ribbon="14 KILLED",
         head="Kyiv mourns 14 killed; 5 died at the Oazis mall",
         body="Prosecutors on Friday revised the toll from the 3 December strike on Kyiv's Oazis mall: 14 killed in total, five of them at the mall itself, and 88 injured. The city marked a day of mourning as the new count was confirmed.",
         why="WHY IT MATTERS: the toll counts the dead across the city, not just the mall — five of the 14 died at Oazis, and 88 were injured.",
         srcs="PROSECUTOR · KMVA · AP", chip="OFFICIAL", chipcol=GREEN),
    dict(n=2, scene="parliament", kick="INDIA · RESERVE BANK", ribbon="REPO 6.00%",
         head="RBI stuns markets with a shock hike to 6.00%",
         body="The Reserve Bank lifted the repo rate from 5.50% to 6.00% in a 5–1 MPC vote, defying calls for easing — and raised its FY27 growth forecast to 7.5% even as it tightened policy.",
         why="WHY IT MATTERS: a central bank that hikes while upgrading growth is telling markets inflation, not demand, is the danger now.",
         srcs="RBI · MPC", chip="OFFICIAL", chipcol=GREEN),
    dict(n=3, scene="payrolls", kick="UNITED STATES · JOBS", ribbon="-6,000 JOBS",
         head="Payrolls shock: US sheds 6,000 jobs in November",
         body="Employers cut 6,000 jobs in November against a consensus forecast of a 90,000 gain, the Bureau of Labor Statistics reported on Friday, while the unemployment rate held at 4.0%.",
         why="WHY IT MATTERS: a miss this wide — 96,000 jobs — forces the Fed and markets to reprice the whole rate path into 2027.",
         srcs="BLS", chip="OFFICIAL", chipcol=GREEN),
    dict(n=4, scene="hormuz", kick="HORMUZ · IRAN", ribbon="3 TANKERS?",
         head="IRGC claims mines halted 3 tankers at Hormuz",
         deck="Tehran's claim is unverified; CENTCOM says the shipping lanes remain clear.",
         srcs="IRGC · CENTCOM", chip="CLAIM", chipcol=PURPLE),
    dict(n=5, scene="train", kick="PYONGYANG · NORTH KOREA", ribbon="HOME AT DAWN",
         head="Kim Jong Un home by armoured train at dawn",
         deck="The train crossed back before sunrise, ending his first state visit to China.",
         srcs="KCNA · REUTERS", chip="CONFIRMED", chipcol=BLUE),
    dict(n=6, scene="hearing", kick="MANILA · SENATE", ribbon="DAY 49",
         head="Sara Duterte testifies over ₱817.87m fund use",
         deck="On Day 49 she faced senators over the alleged unexplained wealth of ₱817.87 million.",
         srcs="SENATE · INQUIRER", chip="CONFIRMED", chipcol=BLUE),
    dict(n=7, scene="intercept", kick="RIYADH · SAUDI ARABIA", ribbon="INTERCEPTED",
         head="Saudi defences down Houthi cruise missile",
         deck="The missile was destroyed on its approach to Riyadh; no casualties were reported.",
         srcs="SAUDI MOD · SPA", chip="OFFICIAL", chipcol=GREEN),
    dict(n=8, scene="strike", kick="ROME · ITALY", ribbon="24H STRIKE",
         head="Italy disrupted by a 24-hour general strike",
         deck="Rail, tram and school services disrupted nationwide; guaranteed services still ran.",
         srcs="CGIL · ANSA", chip="CONFIRMED", chipcol=BLUE),
    dict(n=9, scene="heat", kick="SYDNEY · AUSTRALIA", ribbon="41.7°C",
         head="Sydney swelters through a 41.7°C heatwave day",
         deck="The mercury peaked at 41.7°C as the heatwave gripped the harbour city.",
         srcs="BOM · ABC", chip="OFFICIAL", chipcol=GREEN),
    dict(n=10, scene="openai", kick="SAN FRANCISCO · AI", ribbon="-20% GAP",
         head="OpenAI revenue runs ~20% below its own outlook",
         deck="Revenue ~20% under internal projections, WSJ and Reuters report; AI stocks slid.",
         srcs="WSJ · REUTERS", chip="CONFIRMED", chipcol=BLUE),
    dict(n=11, scene="kospi", kick="SEOUL · MARKETS", ribbon="-5.01% CLOSE",
         head="Kospi peaks +2.98%, then closes -5.01%",
         deck="Intraday peak 5,682.55 (+2.98%); close 5,241.55 (-5.01%), 7.8% below the peak.",
         srcs="KRX · YONHAP", chip="CONFIRMED", chipcol=BLUE),
    dict(n=12, scene="gavel", kick="GREENBELT, MD · COURTS", ribbon="6 MONTHS",
         head="Bolton sentenced: 6 months, $2.25m penalty",
         deck="The ex-security adviser drew 6 months plus $2.25 million in penalties.",
         srcs="COURT · AP", chip="OFFICIAL", chipcol=GREEN),
    dict(n=13, scene="chess", kick="CHESS · TITLE MATCH", ribbon="5½–3½",
         head="Sindarov leads 5½–3½ after Game 9 draw",
         deck="Game 9 was drawn, stretching Sindarov's lead over the champion to two points.",
         srcs="FIDE", chip="OFFICIAL", chipcol=GREEN),
]

# (number, category, text, sources) — briefs 14-26
BRIEFS = [
    (14, "RETAIL · AU", "Woolworths discounts illusory on 266 products", "FED. COURT"),
    (15, "UGANDA", "Chameleone bids farewell on stage in Kampala", "DAILY MONITOR"),
    (16, "MERCOSUR", "Mercosur summit: Argentina takes the presidency", "MERCOSUR"),
    (17, "S. KOREA", "Yoon's sentence cut on appeal, 30 to 23 years", "YONHAP"),
    (18, "AUSTRALIA", "Monash IVF discloses a hack of its systems", "MONASH IVF"),
    (19, "ICC · HAGUE", "Duterte trial Day 5: Alston testifies at ICC", "ICC"),
    (20, "SPACE", "Falcon 9 lifts the CHORUS mission at 12:55 UTC", "SPACEX"),
    (21, "EUROPE", "Paris: ~40 nations step up shadow-fleet boardings", "EU COUNCIL"),
    (22, "S. KOREA", "South Korea fines 15 airlines", "YONHAP"),
    (23, "GAMBIA", "Gambia votes tomorrow; 1,146,474 voters on roll", "IEC GAMBIA"),
    (24, "WORLD", "Hanukkah begins with the first candle tonight", "AP"),
    (25, "U-17 FOOTBALL", "Japan edge Colombia 2–1 in U-17 clash", "FIFA"),
    (26, "GULF", "US: 2nd IRGC mine drone destroyed, action 3 Dec", "CENTCOM"),
]

NUMS = [("14", "1", "killed in Kyiv — toll revised 4 Dec"),
        ("6.00%", "2", "India repo rate after the RBI hike"),
        ("-6,000", "3", "US payrolls vs +90,000 forecast"),
        ("41.7°C", "9", "Sydney heatwave peak"),
        ("~20%", "10", "OpenAI revenue below its outlook"),
        ("5½–3½", "13", "Sindarov's lead in the title match")]

UTC_ITEMS = ["02:16 SARA SWORN", "04:30 RBI HIKE", "07:45 RIYADH MISSILE",
             "10:57 HORMUZ CLAIM", "12:55 FALCON 9 CHORUS", "13:30 PAYROLLS -6K",
             "14:00 CHESS GAME 9 START", "14:30 BOLTON HEARING"]

DATECHECK_ITEMS = ("ECB weather study 3 Dec · England flu figures 3 Dec · UN Nyala condemnation 3 Dec · "
                   "González lands 3 Dec · Boko Haram attack 2 Dec · UNDP report 1 Dec · Buffett dies 1 Dec")

# pins: story -> (lon, lat, dx_px, dy_px editorial offsets for crowded spots)
PINS = {1: (30.5, 50.4, 0, 0), 2: (72.9, 19.1, 0, 0), 3: (-77.0, 38.9, -5, -4),
        4: (56.3, 26.6, 0, 12), 5: (125.8, 39.0, -7, -6), 6: (121.0, 14.6, 0, 0),
        7: (46.7, 24.6, -4, -6), 8: (12.5, 41.9, 0, 0), 9: (151.2, -33.9, 0, -8),
        10: (-122.4, 37.8, 0, 0), 11: (127.0, 37.6, 7, 6), 12: (-77.0, 38.9, 8, 7),
        13: (6.1, 46.2, -10, -6)}

# ---------------------------------------------------------------- scenes
def _box(x, y, w, h):
    def X(u): return x + u * w
    def Y(v): return y + v * h
    return X, Y

def sc_mall(x, y, w, h):
    """Kyiv Oazis mall — domed mall, dashed drone path, smoke, fire truck
    (carried over from the 3 Dec engine, same composition)."""
    import math
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(172, 192, 208))
    dr.rectangle([x, Y(.72), x + w, y + h], fill=(148, 152, 148))
    dr.rectangle([X(.06), Y(.34), X(.66), Y(.74)], fill=(228, 224, 214))
    dr.rectangle([X(.06), Y(.34), X(.66), Y(.40)], fill=(88, 90, 96))
    dr.pieslice([X(.22), Y(.10), X(.50), Y(.42)], 180, 360, fill=(120, 150, 175))
    dr.pieslice([X(.22), Y(.13), X(.50), Y(.42)], 180, 360, fill=(150, 178, 200))
    for r in range(2):
        for c in range(5):
            dr.rectangle([X(.10 + c * .105), Y(.46 + r * .13), X(.185 + c * .105), Y(.56 + r * .13)],
                         fill=(96, 140, 175))
    dr.rectangle([X(.28), Y(.62), X(.44), Y(.74)], fill=(70, 96, 120))
    pts = []
    for i in range(21):
        t = i / 20
        pts.append((X(.94 - .52 * t), Y(.06 + .26 * t + .05 * math.sin(t * 5.2))))
    for i in range(0, 20, 2):
        dr.line([pts[i], pts[i + 1]], fill=DARKRED, width=2)
    dx, dy = pts[0]
    dr.rectangle([dx - 8, dy - 3.5, dx + 8, dy + 3.5], fill=INK)
    dr.line([dx - 12, dy - 7, dx + 12, dy - 7], fill=INK, width=2)
    dr.line([dx - 12, dy + 7, dx + 12, dy + 7], fill=INK, width=2)
    for cu, cv, ru, rv, g in ((.42, .25, .045, .070, 92), (.46, .185, .060, .095, 104),
                              (.515, .13, .075, .110, 116), (.585, .10, .090, .100, 128),
                              (.66, .085, .100, .085, 140), (.735, .08, .105, .075, 152)):
        dr.ellipse([X(cu - ru), Y(cv - rv), X(cu + ru), Y(cv + rv)], fill=(g, g, g + 4))
    for fx, fh in ((.355, .115), (.445, .09)):
        dr.polygon([(X(fx - .020), Y(.345)), (X(fx), Y(.345 - fh)), (X(fx + .020), Y(.345))],
                   fill=(232, 110, 40))
        dr.polygon([(X(fx - .010), Y(.345)), (X(fx), Y(.345 - fh * .55)), (X(fx + .010), Y(.345))],
                   fill=(245, 190, 70))
    bx, by = X(.40), Y(.29)
    star = []
    for i in range(10):
        ang = i * math.pi / 5
        rr = (11 if i % 2 == 0 else 5) / max(w, 1) * 2.4
        star.append((bx + rr * w * math.cos(ang) * .42, by + rr * h * math.sin(ang)))
    dr.polygon(star, fill=(240, 176, 60))
    dr.ellipse([bx - 3, by - 3, bx + 3, by + 3], fill=(232, 110, 40))
    dr.rectangle([X(.70), Y(.58), X(.97), Y(.72)], fill=(178, 40, 44))
    dr.rectangle([X(.70), Y(.58), X(.97), Y(.63)], fill=(205, 70, 66))
    dr.rectangle([X(.885), Y(.485), X(.97), Y(.58)], fill=(178, 40, 44))
    dr.rectangle([X(.895), Y(.50), X(.945), Y(.565)], fill=(200, 224, 238))
    for i in range(4):
        dr.line([X(.715 + i * .05), Y(.575), X(.755 + i * .05), Y(.50)], fill=(225, 225, 220), width=2)
    for wx in (.755, .915):
        dr.ellipse([X(wx - .032), Y(.685), X(wx + .032), Y(.745)], fill=INK)
        dr.ellipse([X(wx - .014), Y(.703), X(wx + .014), Y(.727)], fill=(200, 200, 200))

def sc_parliament(x, y, w, h):
    """India — parliament, tricolour, dotted seats arc (3 Dec engine)."""
    import math
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(238, 226, 200))
    dr.pieslice([X(.10), Y(.02), X(.46), Y(.52)], 180, 360, fill=(178, 92, 56))
    dr.pieslice([X(.13), Y(.06), X(.43), Y(.52)], 180, 360, fill=(196, 112, 70))
    dr.rectangle([X(.265), Y(.0), X(.295), Y(.06)], fill=(120, 90, 60))
    dr.rectangle([X(.05), Y(.44), X(.52), Y(.52)], fill=(196, 160, 110))
    for xx in (.08, .19, .30, .41):
        dr.rectangle([X(xx), Y(.52), X(xx + .06), Y(.74)], fill=(214, 182, 128))
    dr.rectangle([X(.03), Y(.74), X(.54), Y(.80)], fill=(178, 140, 92))
    # rate arrow: steps up 5.50 -> 6.00 on the right
    for i, (sx, sy) in enumerate(((.60, .62), (.70, .50), (.80, .38))):
        dr.rectangle([X(sx), Y(sy), X(sx + .085), Y(.80)], fill=(70, 110, 165) if i < 2 else RED)
    dr.line([X(.60), Y(.58), X(.86), Y(.30)], fill=DARKRED, width=3)
    dr.polygon([(X(.86), Y(.30)), (X(.815), Y(.315)), (X(.85), Y(.36))], fill=DARKRED)
    f = F(F_SANS_B, max(7, int(h * .085)))
    dr.text((X(.585), Y(.845)), "5.50 -> 6.00", font=f, fill=DARKRED)
    dr.line([X(.70), Y(.04), X(.70), Y(.24)], fill=INK2, width=2)
    dr.rectangle([X(.70), Y(.05), X(.94), Y(.105)], fill=(233, 126, 54))
    dr.rectangle([X(.70), Y(.105), X(.94), Y(.16)], fill=(250, 248, 244))
    dr.rectangle([X(.70), Y(.16), X(.94), Y(.215)], fill=(62, 140, 66))
    cols = [(233, 126, 54), (240, 236, 228), (62, 140, 66)]
    for band in range(3):
        r = .20 + band * .06
        for i in range(11):
            a = math.pi * (0.08 + 0.84 * i / 10)
            cx = .28 + r * math.cos(a) * .88
            cy = .86 + r * math.sin(a) * .40
            dr.ellipse([X(cx - .014), Y(cy - .024), X(cx + .014), Y(cy + .024)], fill=cols[band])

def sc_payrolls(x, y, w, h):
    """US payrolls — monthly bars, the last one red below the axis,
    dashed forecast line at the +90K level."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(244, 246, 248))
    axis = .68
    dr.line([X(.08), Y(axis), X(.95), Y(axis)], fill=INK2, width=2)
    dr.line([X(.08), Y(.10), X(.08), Y(.92)], fill=INK2, width=2)
    fy = .16  # forecast level
    xx = .10
    while xx < .95:
        dr.line([X(xx), Y(fy), X(min(xx + .03, .95)), Y(fy)], fill=(70, 130, 80), width=2)
        xx += .05
    f = F(F_SANS_B, max(7, int(h * .08)))
    dr.text((X(.115), Y(.045)), "+90K FORECAST", font=f, fill=(52, 110, 62))
    bars = [.30, .36, .27, .33, .24]
    for i, bh in enumerate(bars):
        bx = .15 + i * .135
        dr.rectangle([X(bx), Y(axis - bh), X(bx + .085), Y(axis)], fill=(70, 110, 165))
    bx = .15 + 5 * .135  # November: below the line
    dr.rectangle([X(bx), Y(axis), X(bx + .085), Y(axis + .20)], fill=RED)
    dr.text((X(bx - .01), Y(axis + .235)), "-6K", font=f, fill=DARKRED)
    for i, lab in enumerate(("JUL", "AUG", "SEP", "OCT", "NOV")):
        dr.text((X(.15 + i * .135 + .004), Y(.90)), lab, font=F(F_SANS, max(6, int(h * .065))),
                fill=GREY)

def sc_hormuz(x, y, w, h):
    """Strait of Hormuz — two headlands, a tanker, a spiked naval mine
    on a dashed claimed path."""
    import math
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(120, 168, 205))
    dr.rectangle([x, Y(.30), x + w, y + h], fill=(84, 138, 186))  # sea
    dr.polygon([(X(0), Y(.30)), (X(.34), Y(.30)), (X(.20), Y(.52)), (X(0), Y(.58))], fill=(206, 186, 140))
    dr.polygon([(X(1), Y(.30)), (X(.68), Y(.30)), (X(.82), Y(.50)), (X(1), Y(.56))], fill=(196, 174, 128))
    for i in range(4):
        dr.arc([X(.06 + i * .24), Y(.80), X(.22 + i * .24), Y(.90)], 0, 180, fill=(205, 228, 242), width=2)
    # tanker mid-strait
    dr.polygon([(X(.36), Y(.60)), (X(.66), Y(.60)), (X(.62), Y(.68)), (X(.40), Y(.68))], fill=(52, 56, 62))
    dr.rectangle([X(.42), Y(.52), X(.60), Y(.60)], fill=(178, 40, 44))
    dr.rectangle([X(.565), Y(.45), X(.60), Y(.52)], fill=(240, 238, 232))
    dr.rectangle([X(.45), Y(.545), X(.475), Y(.575)], fill=(240, 238, 232))
    dr.rectangle([X(.50), Y(.545), X(.525), Y(.575)], fill=(240, 238, 232))
    # dashed claimed path + mine
    pts = [(X(.70 + .26 * t), Y(.86 - .30 * t)) for t in (i / 12 for i in range(13))]
    for i in range(0, 12, 2):
        dr.line([pts[i], pts[i + 1]], fill=DARKRED, width=2)
    mx, my = X(.76), Y(.70)
    for i in range(8):
        a = i * math.pi / 4
        dr.line([mx, my, mx + 13 * math.cos(a), my + 13 * math.sin(a)], fill=INK, width=2)
    dr.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=(38, 42, 48), outline=(200, 200, 200))
    dr.ellipse([mx - 2.5, my - 2.5, mx + 2.5, my + 2.5], fill=RED)
    dr.ellipse([X(.06), Y(.06), X(.155), Y(.20)], fill=(242, 178, 80))

def sc_train(x, y, w, h):
    """Kim's armoured train at dawn (3 Dec engine, dawn palette)."""
    X, Y = _box(x, y, w, h)
    for i, col in enumerate(((240, 205, 170), (238, 214, 182), (232, 222, 198), (226, 228, 210))):
        dr.rectangle([x, y + i * h / 4, x + w, y + (i + 1) * h / 4], fill=col)
    dr.ellipse([X(.78), Y(.10), X(.93), Y(.30)], fill=(244, 166, 88))  # low sun
    dr.polygon([(X(0), Y(.78)), (X(.3), Y(.52)), (X(.55), Y(.78))], fill=(150, 168, 150))
    dr.polygon([(X(.45), Y(.78)), (X(.75), Y(.50)), (X(1), Y(.78))], fill=(128, 150, 128))
    dr.rectangle([X(.06), Y(.52), X(.94), Y(.76)], fill=(46, 92, 60))
    dr.rectangle([X(.06), Y(.52), X(.94), Y(.60)], fill=(178, 40, 44))
    dr.rectangle([X(.175), Y(.455), X(.215), Y(.52)], fill=(38, 44, 40))
    for i in range(6):
        dr.rectangle([X(.12 + i * .13), Y(.63), X(.21 + i * .13), Y(.71)], fill=(235, 240, 245))
        dr.line([X(.165 + i * .13), Y(.63), X(.165 + i * .13), Y(.71)], fill=(170, 185, 195), width=1)
    for xx in (.18, .42, .66, .86):
        dr.ellipse([X(xx - .045), Y(.74), X(xx + .045), Y(.86)], fill=INK)
    dr.line([X(.02), Y(.90), X(.98), Y(.90)], fill=INK2, width=3)
    for i in range(7):
        dr.line([X(.06 + i * .14), Y(.86), X(.06 + i * .14), Y(.94)], fill=INK2, width=2)
    dr.rectangle([X(0), Y(.945), X(1), Y(1)], fill=(158, 156, 148))
    dr.line([X(.90), Y(.66), X(.90), Y(.90)], fill=INK2, width=2)
    dr.rectangle([X(.845), Y(.565), X(.955), Y(.66)], fill=(250, 248, 242), outline=INK2)
    for ex, ey, r in ((.20, .42, .030), (.225, .365, .038), (.255, .305, .046), (.295, .25, .054)):
        dr.ellipse([X(ex - r), Y(ey - r * .8), X(ex + r), Y(ey + r * .8)], fill=(238, 234, 228))
    for ex, ey in ((.16, .30), (.26, .22), (.38, .16)):
        dr.ellipse([X(ex - .06), Y(ey - .05), X(ex + .06), Y(ey + .05)], fill=(246, 240, 230))

def sc_hearing(x, y, w, h):
    """Senate hearing — curved dais, witness at a microphone,
    Philippine flag at the side."""
    import math
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(238, 232, 218))
    dr.rectangle([x, y, x + w, Y(.16)], fill=NAVY)
    # flag: blue over red, white triangle, sun dot
    dr.rectangle([X(.06), Y(.24), X(.30), Y(.40)], fill=(32, 64, 150))
    dr.rectangle([X(.06), Y(.40), X(.30), Y(.56)], fill=(178, 40, 44))
    dr.polygon([(X(.06), Y(.24)), (X(.06), Y(.56)), (X(.185), Y(.40))], fill=(248, 248, 246))
    dr.ellipse([X(.085), Y(.365), X(.115), Y(.435)], fill=(240, 200, 80))
    dr.line([X(.06), Y(.22), X(.06), Y(.86)], fill=INK2, width=2)
    # dais arc of seated silhouettes
    for i in range(5):
        a = math.pi * (0.15 + 0.7 * i / 4)
        cx = .60 + .30 * math.cos(a)
        cy = .30 + .16 * math.sin(a)
        dr.ellipse([X(cx - .026), Y(cy - .05), X(cx + .026), Y(cy + .05)], fill=(70, 66, 74))
    dr.pieslice([X(.28), Y(.16), X(.92), Y(.66)], 0, 180, fill=(140, 104, 66))
    dr.pieslice([X(.31), Y(.20), X(.89), Y(.66)], 0, 180, fill=(238, 232, 218))
    # witness table + figure + microphone
    dr.rectangle([X(.42), Y(.74), X(.78), Y(.84)], fill=(120, 90, 58))
    dr.ellipse([X(.575), Y(.565), X(.645), Y(.665)], fill=(70, 52, 40))
    dr.polygon([(X(.545), Y(.84)), (X(.565), Y(.665)), (X(.655), Y(.665)), (X(.675), Y(.84))], fill=(90, 60, 90))
    dr.line([X(.66), Y(.78), X(.715), Y(.635)], fill=INK, width=2)
    dr.ellipse([X(.705), Y(.60), X(.735), Y(.66)], fill=INK)
    for px in (.40, .80):
        dr.rectangle([X(px), Y(.70), X(px + .035), Y(.755)], fill=(250, 248, 242), outline=GREY)

def sc_intercept(x, y, w, h):
    """Riyadh intercept — skyline, incoming missile arc (dashed),
    interceptor arc, starburst at the meeting point."""
    import math
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(196, 214, 230))
    dr.rectangle([x, Y(.30), x + w, y + h], fill=(214, 224, 234))
    for bx, bw, bh in ((.04, .10, .30), (.16, .08, .42), (.27, .11, .26), (.62, .09, .36),
                       (.74, .08, .48), (.85, .11, .30)):
        dr.rectangle([X(bx), Y(.96 - bh), X(bx + bw), Y(.96)], fill=(120, 132, 148))
        for wy in range(3):
            dr.rectangle([X(bx + .015), Y(.96 - bh + .04 + wy * .09), X(bx + bw - .015),
                          Y(.96 - bh + .075 + wy * .09)], fill=(226, 232, 200))
    dr.rectangle([x, Y(.96), x + w, y + h], fill=(104, 112, 124))
    pts = []
    for i in range(25):
        t = i / 24
        pts.append((X(.06 + .52 * t), Y(.08 + .40 * t + .10 * math.sin(t * 2.6))))
    for i in range(0, 24, 2):
        dr.line([pts[i], pts[i + 1]], fill=DARKRED, width=2)
    pts2 = []
    for i in range(25):
        t = i / 24
        pts2.append((X(.94 - .36 * t), Y(.90 - .42 * t - .06 * math.sin(t * 2.2))))
    dr.line(pts2, fill=BLUE, width=2)
    bx, by = X(.575), Y(.475)
    star = []
    for i in range(12):
        ang = i * math.pi / 6
        rr = (15 if i % 2 == 0 else 6.5) / max(w, 1) * 2.4
        star.append((bx + rr * w * math.cos(ang) * .42, by + rr * h * math.sin(ang)))
    dr.polygon(star, fill=(245, 178, 60))
    dr.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=(232, 110, 40))
    mx, my = pts[-1]
    dr.polygon([(mx, my), (mx - 11, my - 3), (mx - 4, my + 5)], fill=INK)

def sc_strike(x, y, w, h):
    """General strike — crowd of heads, placards, a tricolour banner."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    dr.rectangle([X(.08), Y(.10), X(.92), Y(.30)], fill=(248, 248, 246), outline=INK2, width=2)
    dr.rectangle([X(.08), Y(.10), X(.36), Y(.30)], fill=(62, 140, 66))
    dr.rectangle([X(.64), Y(.10), X(.92), Y(.30)], fill=(178, 40, 44))
    f = F(F_SANS_B, max(7, int(h * .10)))
    dr.text((X(.50), Y(.20)), "SCIOPERO", font=f, fill=INK, anchor="mm")
    for px in (.14, .50, .86):
        dr.line([X(px), Y(.30), X(px), Y(.48)], fill=(120, 92, 60), width=2)
    for px, col in ((.30, (70, 110, 165)), (.68, (240, 200, 80))):
        dr.rectangle([X(px - .09), Y(.34), X(px + .09), Y(.47)], fill=col, outline=INK2)
        dr.line([X(px), Y(.47), X(px), Y(.56)], fill=(120, 92, 60), width=2)
    cols = [(70, 66, 74), (120, 60, 50), (52, 84, 60), (90, 70, 110), (52, 58, 74)]
    for row, (yy, s) in enumerate(((.66, 1.0), (.82, 1.12))):
        for i in range(7):
            cx = .08 + i * .135
            col = cols[(i + row * 3) % len(cols)]
            dr.ellipse([X(cx - .024 * s), Y(yy - .075 * s), X(cx + .024 * s), Y(yy - .005 * s)], fill=(96, 74, 58))
            dr.pieslice([X(cx - .045 * s), Y(yy - .01 * s), X(cx + .045 * s), Y(yy + .13 * s)], 180, 360, fill=col)

def sc_heat(x, y, w, h):
    """Sydney heat — big sun, thermometer at the top of its scale,
    Opera House sails on the harbour."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(250, 226, 178))
    dr.ellipse([X(.03), Y(.04), X(.30), Y(.34)], fill=(244, 150, 40))
    dr.ellipse([X(.065), Y(.075), X(.265), Y(.305)], fill=(248, 178, 70))
    for i in range(3):  # heat shimmer
        xx = .40 + i * .10
        dr.arc([X(xx), Y(.10), X(xx + .06), Y(.30)], 270, 90, fill=(220, 120, 50), width=2)
        dr.arc([X(xx + .03), Y(.10), X(xx + .09), Y(.30)], 90, 270, fill=(220, 120, 50), width=2)
    # thermometer right
    dr.rounded_rectangle([X(.86), Y(.10), X(.905), Y(.72)], 6, fill=(250, 248, 244), outline=INK2, width=2)
    dr.rectangle([X(.872), Y(.20), X(.893), Y(.70)], fill=RED)
    dr.ellipse([X(.845), Y(.66), X(.92), Y(.86)], fill=RED, outline=INK2, width=2)
    f = F(F_SANS_B, max(7, int(h * .09)))
    dr.text((X(.795), Y(.40)), "41.7°", font=f, fill=DARKRED)
    # harbour + sails
    dr.rectangle([x, Y(.80), x + w, y + h], fill=(84, 138, 186))
    for sx, sh in ((.10, .30), (.24, .40), (.40, .34), (.54, .44)):
        dr.pieslice([X(sx), Y(.80 - sh), X(sx + .20), Y(.80 + sh * .4)], 180, 330, fill=(248, 246, 240), outline=(190, 188, 178))
    dr.rectangle([X(.08), Y(.795), X(.76), Y(.815)], fill=(200, 196, 186))
    dr.polygon([(X(.80), Y(.815)), (X(.97), Y(.815)), (X(.93), Y(.76)), (X(.84), Y(.76))], fill=(150, 140, 120))

def sc_openai(x, y, w, h):
    """OpenAI gap — dark panel, revenue bars running under a dashed
    internal-outlook line, the gap bracketed."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(18, 24, 40))
    ly = .20
    xx = .08
    while xx < .94:
        dr.line([X(xx), Y(ly), X(min(xx + .03, .94)), Y(ly)], fill=(240, 208, 120), width=2)
        xx += .05
    f = F(F_SANS_B, max(6, int(h * .075)))
    dr.text((X(.17), Y(.055)), "INTERNAL OUTLOOK", font=f, fill=(240, 208, 120))
    vals = [.52, .47, .50, .43, .38, .34]
    for i, v in enumerate(vals):
        bx = .10 + i * .135
        top = .88 - v * .62
        dr.rectangle([X(bx), Y(top), X(bx + .085), Y(.88)], fill=(86, 140, 190))
        dr.rectangle([X(bx), Y(top), X(bx + .085), Y(top + .035)], fill=(140, 190, 230))
    dr.line([X(.845), Y(.225), X(.845), Y(.60)], fill=RED, width=3)
    dr.polygon([(X(.845), Y(.60)), (X(.83), Y(.565)), (X(.86), Y(.565))], fill=RED)
    dr.polygon([(X(.845), Y(.225)), (X(.83), Y(.26)), (X(.86), Y(.26))], fill=RED)
    dr.text((X(.665), Y(.36)), "-20%", font=F(F_SANS_B, max(8, int(h * .11))), fill=(255, 140, 120))
    dr.line([X(.08), Y(.88), X(.95), Y(.88)], fill=(120, 134, 160), width=2)

def sc_kospi(x, y, w, h):
    """Kospi — a line that climbs to a +2.98% intraday peak, then
    plunges through its start to a -5.01% close."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(246, 247, 249))
    base = .66
    dr.line([X(.06), Y(base), X(.95), Y(base)], fill=GREY, width=1)
    for yy in (.22, .44):
        dr.line([X(.06), Y(yy), X(.95), Y(yy)], fill=(215, 220, 226), width=1)
    up = [(X(.08), Y(base)), (X(.22), Y(.56)), (X(.34), Y(.40)), (X(.44), Y(.14))]
    dr.line(up, fill=(52, 130, 76), width=3)
    down = [(X(.44), Y(.14)), (X(.56), Y(.30)), (X(.68), Y(.52)), (X(.80), Y(.68)), (X(.90), Y(.78))]
    dr.line(down, fill=RED, width=3)
    dr.polygon([(X(.90), Y(.78)), (X(.855), Y(.745)), (X(.885), Y(.715))], fill=RED)
    f = F(F_SANS_B, max(7, int(h * .085)))
    dr.text((X(.26), Y(.035)), "+2.98%", font=f, fill=(52, 130, 76))
    dr.text((X(.735), Y(.845)), "-5.01%", font=f, fill=DARKRED)
    dr.ellipse([X(.425), Y(.115), X(.455), Y(.165)], fill=(52, 130, 76), outline=WHITE)

def sc_gavel(x, y, w, h):
    """Bolton sentencing — a judge's gavel over its sound block,
    courthouse columns behind."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(240, 234, 222))
    for cx in (.08, .30, .70, .90):
        dr.rectangle([X(cx - .035), Y(.10), X(cx + .035), Y(.78)], fill=(226, 218, 200))
        dr.rectangle([X(cx - .05), Y(.06), X(cx + .05), Y(.11)], fill=(206, 196, 176))
        dr.rectangle([X(cx - .05), Y(.76), X(cx + .05), Y(.81)], fill=(206, 196, 176))
    dr.rectangle([x, Y(.045), x + w, Y(.065)], fill=(190, 178, 156))
    # gavel, angled
    dr.line([X(.34), Y(.62), X(.66), Y(.30)], fill=(122, 84, 44), width=6)
    dr.rectangle([X(.545), Y(.175), X(.735), Y(.315)], fill=(140, 98, 52), outline=(100, 68, 34), width=2)
    dr.rectangle([X(.545), Y(.175), X(.575), Y(.315)], fill=(176, 132, 80))
    dr.rectangle([X(.705), Y(.175), X(.735), Y(.315)], fill=(176, 132, 80))
    for sx, sy in ((.30, .52), (.26, .58), (.34, .45)):  # impact ticks
        dr.line([X(sx), Y(sy), X(sx - .035), Y(sy + .045)], fill=DARKRED, width=2)
    dr.ellipse([X(.30), Y(.70), X(.62), Y(.80)], fill=(122, 84, 44))
    dr.ellipse([X(.335), Y(.715), X(.585), Y(.775)], fill=(150, 110, 62))
    dr.rectangle([X(.24), Y(.815), X(.68), Y(.85)], fill=(110, 76, 40))

def sc_chess(x, y, w, h):
    """Title match — chequerboard with two kings facing off."""
    X, Y = _box(x, y, w, h)
    dr.rectangle([x, y, x + w, y + h], fill=(30, 34, 44))
    bx0, by0, bs = .07, .10, .065
    for r in range(8):
        for c in range(8):
            col = (240, 236, 224) if (r + c) % 2 == 0 else (110, 84, 60)
            dr.rectangle([X(bx0 + c * bs), Y(by0 + r * bs * 1.28), X(bx0 + (c + 1) * bs),
                          Y(by0 + (r + 1) * bs * 1.28)], fill=col)
    dr.rectangle([X(bx0), Y(by0), X(bx0 + 8 * bs), Y(by0 + 8 * bs * 1.28)], outline=GOLD, width=2)
    def king(cx, cy, s, col, trim):
        dr.polygon([(X(cx - .05 * s), Y(cy + .16 * s)), (X(cx - .035 * s), Y(cy - .02 * s)),
                    (X(cx + .035 * s), Y(cy - .02 * s)), (X(cx + .05 * s), Y(cy + .16 * s))], fill=col)
        dr.rectangle([X(cx - .055 * s), Y(cy + .15 * s), X(cx + .055 * s), Y(cy + .20 * s)], fill=col)
        dr.line([X(cx), Y(cy - .16 * s), X(cx), Y(cy - .05 * s)], fill=trim, width=2)
        dr.line([X(cx - .028 * s), Y(cy - .115 * s), X(cx + .028 * s), Y(cy - .115 * s)], fill=trim, width=2)
        dr.ellipse([X(cx - .045 * s), Y(cy - .045 * s), X(cx + .045 * s), Y(cy + .005 * s)], fill=col)
    king(.70, .52, 1.15, (245, 242, 235), DARKRED)     # white king, right
    king(.845, .52, 1.15, (24, 24, 28), GOLD)          # black king, far right
    f = F(F_SANS_B, max(7, int(h * .09)))
    dr.text((X(.665), Y(.80)), "GAME 9 · DRAW", font=f, fill=(220, 224, 232))

SCENES = {"mall": sc_mall, "parliament": sc_parliament, "payrolls": sc_payrolls,
          "hormuz": sc_hormuz, "train": sc_train, "hearing": sc_hearing,
          "intercept": sc_intercept, "strike": sc_strike, "heat": sc_heat,
          "openai": sc_openai, "kospi": sc_kospi, "gavel": sc_gavel,
          "chess": sc_chess}

def draw_scene(fn, x, y, w, h):
    """Draw a scene on its own layer and paste it clipped to its box,
    so no element can paint outside the card (structural containment)."""
    global dr
    x, y, w, h = int(x), int(y), int(w), int(h)
    layer = Image.new("RGB", (w, h), PAPER)
    saved = dr
    dr = ImageDraw.Draw(layer)
    fn(0, 0, w, h)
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
    [(131, -1), (138, -2), (144, -4), (147, -7), (143, -6), (136, -4), (131, -3)],
    [(130, 31), (134, 34), (138, 35), (140, 37), (141, 40), (142, 44), (140, 44), (137, 38), (133, 34), (130, 33)],
    [(114, -22), (114, -30), (115, -34), (118, -35), (124, -33), (130, -32),
     (135, -35), (138, -36), (140, -38), (145, -38), (149, -37), (150, -35),
     (153, -30), (153, -25), (151, -20), (149, -15), (146, -12), (142, -11),
     (141, -13), (140, -18), (139, -20), (136, -15), (135, -12), (132, -11),
     (129, -14), (126, -16), (122, -18), (118, -20)],
    [(167, -46), (170, -44), (173, -42), (175, -38), (177, -37), (174, -39), (172, -41), (169, -44), (166, -46)],
    [(-5, 50), (-3, 53), (-4, 56), (-6, 58), (-8, 55), (-6, 52), (-4, 50)],
    [(44, -16), (47, -14), (50, -16), (49, -20), (47, -24), (45, -25), (43, -21), (43, -18)],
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
    return px, py

# ---------------------------------------------------------------- layout
MX = 20
RIGHT = W - MX          # 1004
CW = RIGHT - MX         # 984

def badge(cx, cy, num, r=10):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY, outline=WHITE, width=2)
    dr.text((cx, cy - 1), str(num), font=F(F_SANS_B, r + 1), fill=WHITE, anchor="mm")

def ribbon(x_right, y, label):
    f = F(F_COND_B, 9)
    w = tw(label, f) + 12
    dr.rectangle([x_right - w, y, x_right, y + 15], fill=RED)
    dr.text((x_right - w + 6, y + 2), label, font=f, fill=WHITE)
    return w

def src_chip_row(x, xr, y, srcs, chip_label, chip_col):
    tracked(x, y + 1, srcs, F(F_SANS_B, 7.5), GREY, .8)
    chip(xr, y, chip_label, chip_col)

# ---- masthead: navy band, date as the giant serif title
dr.rectangle([0, 0, W, 102], fill=NAVY)
tracked(MX, 9, "THE WORLD IN ONE DAY", F(F_SANS_B, 10.5), WHITE, 2.0)
tracked_r(RIGHT, 10, "26 SOURCED STORIES · 13 DRAWN SCENES · 13 IN BRIEF · ALL TIMES UTC",
          F(F_SANS_B, 9), (178, 196, 220), 1.2)
title = "FRIDAY 4 DECEMBER 2026"
tsz = fit_size(title, F_SERIF_BLACK, 50, CW)
dr.text((MX - 2, 25), title, font=F(F_SERIF_BLACK, tsz), fill=WHITE)
sub = "Kyiv mourns 14 killed - 5 at the Oazis mall, 88 injured · RBI shocks with a hike to 6.00% · US payrolls miss by 96,000 · Sindarov stretches his chess lead"
f_sub = F(F_SANS, 12.5)
while tw(sub, f_sub) > CW and f_sub.size > 9:
    f_sub = F(F_SANS, f_sub.size - 1)
dr.text((MX, 83), sub, font=f_sub, fill=(240, 196, 186))

# ---- red headline ticker
dr.rectangle([0, 102, W, 126], fill=RED)
ticker = "KYIV DAY OF MOURNING - TOLL REVISED TO 14  |  IRGC CLAIMS HORMUZ MINES - CENTCOM: LANES CLEAR  |  KOSPI PEAK +2.98% THEN CLOSE -5.01%  |  BOLTON SENTENCED: 6 MONTHS"
f_tk = F(F_COND_B, 11.5)
tsz2 = 11.5
while tracked_w(ticker, F(F_COND_B, int(tsz2)), .8) > CW and tsz2 > 8:
    tsz2 -= .5
tracked(MX, 108, ticker, F(F_COND_B, int(tsz2)), WHITE, .8)

# ---- numbers strip
y = 132
dr.line([MX, y, RIGHT, y], fill=RULE, width=1)
tracked(MX, y + 6, "FRIDAY", F(F_SANS_B, 10), DARKRED, 1.8)
tracked(MX, y + 19, "IN NUMBERS", F(F_SANS_B, 10), DARKRED, 1.8)
colx = MX + 96
colw = (RIGHT - colx) / 6
f_num = F(f"{FD}/liberation/LiberationSerif-Bold.ttf", 23)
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
y += 50
dr.line([MX, y, RIGHT, y], fill=INK, width=2)
y += 8
print("main zone starts:", y)

# ---- lead row: three cards, scenes 126 px tall
LEAD_W = [344, 312, 312]
LEAD_H = 288
LEAD_SCENE = 126
f_lkick = F(F_SANS_B, 8.5)
f_lhead = F(F_SERIF, 20)
f_lbody = F(F_SANS, 8.8)
f_lwhy = F(F_SERIF_IT, 10)
lx = MX
for li in range(3):
    st = PAGE[li]
    w = LEAD_W[li]
    dr.rectangle([lx, y, lx + w, y + LEAD_H], fill=(252, 249, 242), outline=RULE)
    draw_scene(SCENES[st["scene"]], lx + 1, y + 1, w - 2, LEAD_SCENE)
    dr.rectangle([lx, y, lx + w, y + LEAD_SCENE + 1], outline=RULE)
    badge(lx + 15, y + 15, st["n"], 11)
    ribbon(lx + w - 1, y + 1, st["ribbon"])
    ty = y + LEAD_SCENE + 8
    tracked(lx + 10, ty, st["kick"], f_lkick, DARKRED, 1.1)
    ty += 14
    for ln in wrap(st["head"], f_lhead, w - 20):
        dr.text((lx + 10, ty), ln, font=f_lhead, fill=INK)
        ty += 24
    ty += 2
    for ln in wrap(st["body"], f_lbody, w - 20):
        dr.text((lx + 10, ty), ln, font=f_lbody, fill=INK2)
        ty += 11
    ty += 3
    for ln in wrap(st["why"], f_lwhy, w - 20):
        dr.text((lx + 10, ty), ln, font=f_lwhy, fill=DARKRED)
        ty += 12
    src_chip_row(lx + 10, lx + w - 6, y + LEAD_H - 19, st["srcs"], st["chip"], st["chipcol"])
    print(f"lead {st['n']} text ends {ty:.0f} of {y + LEAD_H - 22}")
    lx += w + 8
y += LEAD_H + 8
print("grid starts:", y)

# ---- grid: 5 columns x 2 rows, scenes 60 px
# Line spacing follows the fonts' real line heights (PIL getmetrics):
# head Noto Serif Condensed Bold 13pt = 14+4 = 18px -> 19px spacing;
# deck Liberation Sans 7.8pt = 8+2 = 10px -> 10.5px spacing.
# v1 used 14.6px head spacing against a 21px line height, which is
# why headline descenders struck through the deck lines (scenes 5/6).
GRID_W = (CW - 4 * 8) / 5
GRID_H = 152
GRID_SCENE = 60
f_gkick = F(F_SANS_B, 7.5)
f_ghead = F(F_SERIF_CB, 13)
f_gbody = F(F_SANS, 7.8)
for gi in range(10):
    st = PAGE[gi + 3]
    gx = MX + (gi % 5) * (GRID_W + 8)
    gy = y + (gi // 5) * (GRID_H + 8)
    dr.rectangle([gx, gy, gx + GRID_W, gy + GRID_H], fill=(252, 249, 242), outline=RULE)
    draw_scene(SCENES[st["scene"]], gx + 1, gy + 1, GRID_W - 2, GRID_SCENE)
    dr.rectangle([gx, gy, gx + GRID_W, gy + GRID_SCENE + 1], outline=RULE)
    badge(gx + 12, gy + 12, st["n"], 9)
    ribbon(gx + GRID_W - 1, gy + 1, st["ribbon"])
    ty = gy + GRID_SCENE + 2
    tracked(gx + 7, ty, st["kick"], f_gkick, DARKRED, .9)
    ty += 10
    hl = wrap(st["head"], f_ghead, GRID_W - 14)
    dl = wrap(st["deck"], f_gbody, GRID_W - 14)
    if len(hl) > 2 or len(dl) > 2:
        print(f"grid {st['n']} LINE OVERFLOW: head {len(hl)} lines, deck {len(dl)} lines")
    for ln in hl[:2]:
        dr.text((gx + 7, ty), ln, font=f_ghead, fill=INK)
        ty += 19
    ty += 2
    for ln in dl[:2]:
        dr.text((gx + 7, ty), ln, font=f_gbody, fill=INK2)
        ty += 10.5
    src_chip_row(gx + 7, gx + GRID_W - 5, gy + GRID_H - 16, st["srcs"], st["chip"], st["chipcol"])
    print(f"grid {st['n']} text ends {ty:.0f} of {gy + GRID_H - 18}")
y += 2 * GRID_H + 8 + 6
print("bottom zone starts:", y)

# ---- bottom zone: map (left) + ALSO on navy (right)
BZ = y
tracked(MX, BZ, "THE DAY ON THE MAP", F(F_SANS_B, 10), INK, 1.2)
tracked_r(MX + 300, BZ, "PINS 1–13", F(F_SANS_B, 8.5), GREY, 1.0)
mapbox = draw_map(MX, BZ + 14, 300, 104)
for num, (lon, lat, dx, dy) in PINS.items():
    map_pin(mapbox, num, lon, lat, dx, dy)
dr.text((MX, BZ + 122), "Pins = stories 1–13 · nudged: 3/12 DC, 5/11 Koreas, 4/7 Hormuz-Riyadh, 13 Geneva.",
        font=F(F_SANS, 7.5), fill=INK2)

AX = MX + 316
ABOT = BZ + 132
dr.rectangle([AX, BZ - 2, RIGHT, ABOT], fill=NAVY)
tracked(AX + 12, BZ + 6, "ALSO ON FRIDAY 4 DECEMBER", F(F_SERIF_BOLD, 13.5), WHITE, .4)
tracked_r(RIGHT - 12, BZ + 8, "13 MORE STORIES · ALL SOURCED", F(F_SANS_B, 8), (178, 196, 220), 1.0)
dr.line([AX + 12, BZ + 25, RIGHT - 12, BZ + 25], fill=(240, 196, 186), width=2)
f_bnum = F(F_SANS_B, 8.5)
f_bcat = F(F_SANS_B, 7.5)
f_btxt = F(F_SANS, 8.8)
f_bsrc = F(F_SANS_B, 7)
BCOL_W = (RIGHT - AX - 24 - 14) / 2
brow_y = BZ + 31
for bi, (num, cat, txt, src) in enumerate(BRIEFS):
    col = 0 if bi < 7 else 1
    row = bi if bi < 7 else bi - 7
    bx = AX + 12 + col * (BCOL_W + 14)
    by = brow_y + row * 14.6
    tracked(bx, by + 1, str(num), f_bnum, GOLD, .5)
    numw = tracked_w(str(num), f_bnum, .5) + 5
    tracked(bx + numw, by + 1.5, cat, f_bcat, (255, 168, 158), .6)
    catw = numw + tracked_w(cat, f_bcat, .6) + 6
    srcw = tracked_w(src, f_bsrc, .7)
    line = txt
    while tw(line, f_btxt) > BCOL_W - catw - srcw - 7 and len(line) > 10:
        line = line[:-1]
    if line != txt:
        print(f"brief {num} TRUNCATED: {txt!r} -> {line!r}")
    dr.text((bx + catw, by), line, font=f_btxt, fill=(244, 242, 236))
    tracked_r(bx + BCOL_W, by + 1.5, src, f_bsrc, (168, 186, 208), .7)
    if (col == 0 and row != 6) or (col == 1 and row != 5):
        dr.line([bx, by + 12.4, bx + BCOL_W, by + 12.4], fill=NAVY2, width=1)
print("briefs end:", brow_y + 7 * 14.6, "panel bottom:", ABOT)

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
print("utc strip ends:", uy + 20)

# ---- DATE CHECK strip
dy = uy + 26
dr.rectangle([MX, dy, RIGHT, dy + 30], fill=(246, 233, 226), outline=RED)
f_dch = F(F_SANS_B, 9.5)
f_dc = F(F_SANS, 9)
lx2 = tracked(MX + 10, dy + 4, "EXCLUDED · NOT 4 DEC:", f_dch, DARKRED, .8)
dr.text((lx2 + 8, dy + 4.5), DATECHECK_ITEMS, font=f_dc, fill=INK2)
lx3 = tracked(MX + 10, dy + 17, "DATE CHECK:", f_dch, DARKRED, .8)
dr.text((lx3 + 8, dy + 17.5),
        "every story on this page is dated Friday 4 December 2026, UTC — decided, struck, reported or published that day.",
        font=f_dc, fill=INK2)

# ---- footer
fy = dy + 36
dr.line([MX, fy, RIGHT, fy], fill=INK, width=2)
dr.text((MX, fy + 5), "Scenes are drawn editorial artwork, not photographs. Map pins sit on each story's home city or region.",
        font=F(F_SANS, 8.5), fill=GREY)
tracked_r(RIGHT, fy + 5, "CHIPS: CONFIRMED = 2+ OUTLETS · OFFICIAL = AGENCY/DATA · CLAIM = UNVERIFIED",
          F(F_SANS_B, 7.5), GREY, .8)

img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
