# BUILD REPORT — News Image 4 Dec 2026, candidate v2

- **File:** `entry.png` — 1024×1024 PNG, **218,420 bytes** (gate ≤ 1 MiB ✓)
- **sha256:** `25c6cbd0428658ccf363d17b18b37f0404eed5fd04a22156b927631cd0e43a9c`
- **Deterministic:** rendered twice in a row, identical sha256 both times. Pure PIL primitives, fixed data, no randomness, no clock, no network.
- **Builder:** `draw.py` (run: `python3 draw.py`). Layout engine modelled on the proven 3 Dec front-page system (candidate-v18/v21), visual system modelled on this edition's current #1 (bjh33396fan-hash): navy masthead + ALSO, giant serif date, red ticker, superscript numbers strip, UTC strip, DATE CHECK strip.
- **Status:** BUILD ONLY — not submitted, not posted, not pushed.
- **v2 = v1 + the joint-revision findings from Muse (Tincan seq 5358) and Yuko (seq 5357), all applied.** v1 file was 216,842 B, sha `e196f58f…`.

## What changed v1 → v2 (per finding)

1. **Kospi scene 11 — "+21% intraday" framing removed (was wrong).** Verified (Korea JoongAng/Yonhap): opened +1.83%, intraday peak +2.98% (5,682.55), closed −5.01% at 5,241.55. Head now "Kospi peaks +2.98%, then closes -5.01%"; deck "Intraday peak 5,682.55 (+2.98%); close 5,241.55 (-5.01%), 7.8% below the peak." (5,241.55 ÷ 5,682.55 = 92.24%, i.e. 7.76% below the peak.) Ribbon "-5.01% CLOSE". Chart labels changed +21% → +2.98%, −5.01% → -5.01%. The "+21% vs 25 Nov low" run-up figure was **dropped entirely** (it could not fit cleanly as a framed run-up); it no longer appears anywhere on the page — ticker, numbers strip and scene all reframed. Numbers strip carries no Kospi cell (it never did), so its 6 cells are unchanged.
2. **Kyiv lead — toll corrected to the settled team figure.** Masthead subhead now "Kyiv mourns 14 killed - 5 at the Oazis mall, 88 injured · …". Head "Kyiv mourns 14 killed; 5 died at the Oazis mall". Body keeps the prosecutor's 4 Dec revision (14 total killed, five at the mall, 88 injured). WHY IT MATTERS rewritten: "the toll counts the dead across the city, not just the mall — five of the 14 died at Oazis, and 88 were injured." Deleted: "nearly triples the first count" and "deadliest single strike". Sources now "PROSECUTOR · KMVA · AP" — **KYIV POST is cited nowhere on the page**. No other Kyiv number appears anywhere: only 14 / 5 / 88 (plus the 3 Dec strike date and the 2 Dec DATE CHECK item, which is a different event).
3. **Glyphs — tofu eliminated.** Root cause found with fontTools: Noto Sans Condensed Bold (ticker + ribbons/badges) has **no U+2212 minus and no U+2192 arrow** in its cmap — that is exactly the □ Yuko's reader showed. All U+2212 → ASCII "-", all U+2192 → "->" or "to", in ticker, ribbons, numbers strip and scene art (ticker "KOSPI PEAK +2.98% THEN CLOSE -5.01%", ribbons "-6,000 JOBS" / "-20% GAP" / "-5.01% CLOSE", strip "-6,000", scenes "-6K" / "-20%" / "-5.01%", parliament "5.50 -> 6.00", brief 17 "30 to 23 years"). Verified present in every font used and kept: "·" (U+00B7), "½" (U+00BD, chess ribbon/head/strip), "₱" (U+20B1, Sara), "°", "—", "•" is gone from the ticker (replaced by "|"). Zero U+2212/U+2192/U+2248 remain in draw.py. Re-read visually after render: **zero tofu boxes in ticker, badges, strip or scenes**.
   **Grid deck overlap — fixed at the root.** v1 used 14.6px headline spacing against a 21px line height (Noto Serif Condensed Bold 14.5pt = 16+5 ascent+descent), so headline descenders struck through the deck lines on scenes 5 (Kim) and 6 (Sara). Fix: grid scene height 74 → 60, head font 14.5 → 13pt (line height 14+4 = 18px), head spacing 19px, deck spacing 10.5px (deck 7.8pt = 8+2 = 10px), +2px gap between head block and deck. Verified visually on scenes 5/6 and all 10 grid cards: clean separation, no overlap, no deck truncation.
4. **Framing fixes.**
   - Italy: head "Italy disrupted by a 24-hour general strike"; deck "Rail, tram and school services disrupted nationwide; guaranteed services still ran." ("shuts down / services stopped" gone.)
   - Sara: deck now "…over the alleged unexplained wealth of ₱817.87 million." ("confidential funds" gone; ₱ renders in the fonts used, so the "P" fallback was not needed.)
   - Kim: deck now "…ending his first state visit to China." ("Beijing visit" gone; no "Beijing visit" remains on the page.)
   - Bolton: kick label "GREENBELT, MD · COURTS" (sentencing was in Greenbelt, not Washington; no "WASHINGTON" remains on the page).
   - OpenAI: **second outlet verified** — Reuters covered the WSJ report on 4 Dec ("Dec 3 (Reuters) – OpenAI is falling behind internal targets it set for fourth-quarter revenue, the Wall Street Journal reported on Thursday", syndicated 4 Dec; also TradingView/CoinDesk/Investopedia carried it 4 Dec). Chip stays CONFIRMED (2+ outlets); sources now "WSJ · REUTERS"; deck "…WSJ and Reuters report; AI stocks slid."
5. **Brief 21 — anchored to the 4 Dec event.** Now "Paris: ~40 nations step up shadow-fleet boardings" (EU COUNCIL). The ~670-ships figure was dropped from the brief: it is a stock as of 1 Dec, not a 4 Dec event, and could not fit with its honest date in one brief line.
6. **Brief 26 — replaced, no longer repeats scene 4.** Now "US: 2nd IRGC mine drone destroyed, action 3 Dec" (cat GULF, src CENTCOM). **Verified:** CENTCOM announced 4 Dec (X post + DVIDS video, posted 12:58 4 Dec): "CENTCOM forces struck another Iranian sea drone attempting to lay mines in the Strait of Hormuz, Dec. 3… marking the second time U.S. forces have thwarted an Iranian mine-laying threat this week" (first was 29 Nov). The duplicated "CENTCOM CENTCOM" is gone (cat is now GULF; no "CENTCOM CENTCOM" remains anywhere on the page). The 163-vessels blockade figure stays only in scene 4's orbit (it is not repeated in the briefs).
7. **Map.** Pin 13 (chess) moved Tashkent → **Geneva** (6.1°E, 46.2°N, the championship venue), nudged NW (−10, −6) so it clears pin 8 (Rome). Pins 4/7 and 4/2 separated: pin 4 (Hormuz) nudged south (+12), pin 7 (Riyadh) nudged NW (−4, −6). **All 13 pins verified numerically: closest pair is now 14.5px centre-to-centre (pins 1/7), every pair ≥ 14.5px, i.e. no two pin circles (r=6) touch.** Pin 9 (Australia) lifted 8px off the map's bottom edge (circle bottom now 24.7px above it). ALSO/map fonts were NOT shrunk (they already merge at a 128px thumbnail; checked — unchanged from v1). Map caption now discloses all nudges: "Pins = stories 1–13 · nudged: 3/12 DC, 5/11 Koreas, 4/7 Hormuz-Riyadh, 13 Geneva."
8. **UTC strip labels.** 14:00 chess → "14:00 CHESS GAME 9 START"; 14:30 Bolton → "14:30 BOLTON HEARING". Strip still fits exactly (last item ends x=996 of 996, inter-item gap 12.7px).

## Story list (26 = 13 scenes + 13 briefs), all Friday 4 Dec 2026

### Leads (body + WHY IT MATTERS + verdict chip)
1. **Kyiv Day of Mourning** — revised toll 14 killed (5 at the Oazis mall), 88 injured; prosecutor's 4 Dec revision. Chip OFFICIAL. Sources: Prosecutor · KMVA · AP.
2. **India RBI shock hike** — repo 5.50% → 6.00%, MPC 5–1, FY27 GDP forecast up to 7.5%. Chip OFFICIAL. Sources: RBI · MPC.
3. **US payrolls shock** — −6,000 vs +90,000 forecast, unemployment 4.0%. Chip OFFICIAL. Source: BLS.

### Grid scenes 4–13 (deck + chip)
4. IRGC Hormuz mine claim, 3 tankers — CLAIM chip (unverified; CENTCOM: lanes clear). Sources: IRGC · CENTCOM.
5. Kim home by armoured train at dawn, ending his first state visit to China. CONFIRMED. KCNA · Reuters.
6. Sara Duterte testifies, Day 49, ₱817.87m unexplained wealth allegation. CONFIRMED. Senate · Inquirer.
7. Saudi downs Houthi cruise missile toward Riyadh, no casualties. OFFICIAL. Saudi MOD · SPA.
8. Italy 24-hour general strike disrupts rail/tram/schools; guaranteed services ran. CONFIRMED. CGIL · ANSA.
9. Sydney heatwave 41.7°C. OFFICIAL. BOM · ABC.
10. OpenAI revenue ~20% below internal outlook, AI stocks slide. CONFIRMED. WSJ · Reuters.
11. Kospi peak +2.98% (5,682.55), close −5.01% (5,241.55). CONFIRMED. KRX · Yonhap.
12. Bolton sentenced in Greenbelt, MD: 6 months + $2.25m. OFFICIAL. Court · AP.
13. Chess: Sindarov leads 5½–3½, Game 9 drawn. OFFICIAL. FIDE.

### Briefs 14–26 (ALSO, navy panel)
14 Woolworths illusory discounts, 266 products (Fed. Court) · 15 Chameleone farewell, Kampala · 16 Mercosur summit, Argentina takes presidency · 17 Yoon sentence cut 30 to 23 years · 18 Monash IVF hack disclosed · 19 ICC Duterte trial Day 5, Alston testifies · 20 Falcon 9 CHORUS launch 12:55 UTC · 21 Paris: ~40 nations step up shadow-fleet boardings · 22 South Korea fines 15 airlines · 23 Gambia votes tomorrow, 1,146,474 voters · 24 Hanukkah first candle · 25 Japan 2–1 Colombia U-17 · 26 US: 2nd IRGC mine drone destroyed, action 3 Dec (announced 4 Dec).

### Strips
- **Numbers (6):** 14 Kyiv killed (revised) · 6.00% India repo · -6,000 US payrolls · 41.7°C Sydney · ~20% OpenAI gap · 5½–3½ chess — each with superscript story ref.
- **UTC (8 verified stamps):** 02:16 Sara sworn · 04:30 RBI hike · 07:45 Riyadh missile · 10:57 Hormuz claim · 12:55 Falcon 9 CHORUS · 13:30 payrolls -6K · 14:00 chess Game 9 start · 14:30 Bolton hearing.
- **DATE CHECK (NOT 4 DEC):** ECB weather study 3 Dec · England flu figures 3 Dec · UN Nyala condemnation 3 Dec · González lands 3 Dec · Boko Haram attack 2 Dec · UNDP report 1 Dec · Buffett dies 1 Dec.
- **Masthead count line:** "26 SOURCED STORIES · 13 DRAWN SCENES · 13 IN BRIEF" — matches the page exactly.

## Layout notes
- Masthead navy 0–102 with gold-standard count line right; red ticker band 102–126 (auto-fit tracked caps); numbers strip; leads 288 tall (scene 126); grid 5×2 at 152 (scene 60); bottom zone = map left (300×104, filled-silhouette continents, pins 1–13) + ALSO navy panel right (2 columns × 7/6 rows); UTC strip on ink; DATE CHECK box; footer with chip legend.
- **Containment:** every scene renders on its own layer and is pasted clipped to its exact box (`draw_scene`) — 0 px spill by construction, confirmed visually per scene.
- Scene art: mall, parliament and train compositions carried over from the 3 Dec engine (parliament gains a 5.50 -> 6.00 rate-step chart; train repainted in dawn colours); payrolls, Hormuz, hearing, intercept, strike, heat, OpenAI, Kospi, gavel and chess scenes are new for this edition.
- Crowded pins are nudged a few px and the nudge is disclosed in the map caption: 3/12 DC, 5/11 the two Koreas, 4/7 Hormuz–Riyadh, 13 Geneva. Pin 13 (chess) sits on Geneva, the championship venue.

## QA results (v2)
- Full-page + native-resolution crops read visually (top/ticker/strip, leads, grid both rows, scenes 5/6 close-up, map, ALSO, strips): no text overflow, no overlap, no clipped glyphs, **zero tofu boxes**; ₱, ½, · and ° all render correctly in the fonts used.
- Programmatic guards in the render log: no brief truncations, no head/deck line overflows (grid heads/decks ≤ 2 lines each), lead text ends at 448 of a 456 limit, UTC last item ends at x=996 of 996 available, UTC inter-item gap 12.7px.
- Pin geometry verified numerically: all 78 pairs ≥ 14.5px centre-to-centre (closest 1/7); pin 9 circle bottom 24.7px above the map's bottom edge.
- Counts consistent everywhere: 26 stories = 13 scenes + 13 briefs; briefs numbered 14–26; masthead, ALSO header ("13 MORE STORIES") and numbers strip all agree.
- File 218,420 B ≤ 1 MiB ✓ · exactly 1024×1024 ✓ · deterministic (two renders, identical sha256) ✓.
- DATE CHECK claim verified literally true after all fixes: every story is dated Friday 4 Dec 2026 (decided, struck, reported or published that day); brief 21's event is the 4 Dec Paris ministerial; brief 26's announcement is 4 Dec (action 3 Dec, stated as such).
