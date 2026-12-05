# BUILD REPORT — News Image 4 Dec 2026, candidate v1

- **File:** `entry.png` — 1024×1024 PNG, **216,842 bytes** (gate ≤ 1 MiB ✓)
- **sha256:** `e196f58fce3e4d2ec98051d8b02c53ace5dcf053a87ef6d8ee0bcefd86df1110`
- **Deterministic:** rendered twice in a row, identical sha256 both times. Pure PIL primitives, fixed data, no randomness, no clock, no network.
- **Builder:** `draw.py` (run: `python3 draw.py`). Layout engine modelled on the proven 3 Dec front-page system (candidate-v18/v21), visual system modelled on this edition's current #1 (bjh33396fan-hash): navy masthead + ALSO, giant serif date, red ticker, superscript numbers strip, UTC strip, DATE CHECK strip.
- **Status:** BUILD ONLY — not submitted, not posted, not pushed.

## Story list (26 = 13 scenes + 13 briefs), all Friday 4 Dec 2026

### Leads (body + WHY IT MATTERS + verdict chip)
1. **Kyiv Day of Mourning** — revised toll 14 killed (5 at the Oazis mall), 88 injured; prosecutor's 4 Dec revision. Chip OFFICIAL. Sources: Prosecutor · Kyiv Post.
2. **India RBI shock hike** — repo 5.50% → 6.00%, MPC 5–1, FY27 GDP forecast up to 7.5%. Chip OFFICIAL. Sources: RBI · MPC.
3. **US payrolls shock** — −6,000 vs +90,000 forecast, unemployment 4.0%. Chip OFFICIAL. Source: BLS.

### Grid scenes 4–13 (deck + chip)
4. IRGC Hormuz mine claim, 3 tankers — CLAIM chip (unverified; CENTCOM: lanes clear). Sources: IRGC · CENTCOM.
5. Kim home by armoured train at dawn. CONFIRMED. KCNA · Reuters.
6. Sara Duterte testifies, Day 49, ₱817.87m allegation. CONFIRMED. Senate · Inquirer.
7. Saudi downs Houthi cruise missile toward Riyadh, no casualties. OFFICIAL. Saudi MOD · SPA.
8. Italy 24-hour general strike. CONFIRMED. CGIL · ANSA.
9. Sydney heatwave 41.7°C. OFFICIAL. BOM · ABC.
10. OpenAI revenue ~20% below internal outlook, AI stocks slide. CONFIRMED. WSJ.
11. Kospi +21% intraday peak, −5.01% close. CONFIRMED. KRX · Yonhap.
12. Bolton sentenced: 6 months + $2.25m. OFFICIAL. Court · AP.
13. Chess: Sindarov leads 5½–3½, Game 9 drawn. OFFICIAL. FIDE.

### Briefs 14–26 (ALSO, navy panel)
14 Woolworths illusory discounts, 266 products (Fed. Court) · 15 Chameleone farewell, Kampala · 16 Mercosur summit, Argentina takes presidency · 17 Yoon sentence cut 30 → 23 years · 18 Monash IVF hack disclosed · 19 ICC Duterte trial Day 5, Alston testifies · 20 Falcon 9 CHORUS launch 12:55 UTC · 21 Europe shadow-fleet moves, ~670 ships sanctioned (tally as of 1 Dec) · 22 South Korea fines 15 airlines · 23 Gambia votes tomorrow, 1,146,474 voters · 24 Hanukkah first candle · 25 Japan 2–1 Colombia U-17 · 26 CENTCOM blockade: 163 vessels turned back (announced 4 Dec).

### Strips
- **Numbers (6):** 14 Kyiv killed (revised) · 6.00% India repo · −6,000 US payrolls · 41.7°C Sydney · ~20% OpenAI gap · 5½–3½ chess — each with superscript story ref.
- **UTC (8 verified stamps):** 02:16 Sara sworn · 04:30 RBI hike · 07:45 Riyadh missile · 10:57 Hormuz claim · 12:55 Falcon 9 CHORUS · 13:30 payrolls −6K · 14:00 chess Game 9 · 14:30 Bolton sentenced.
- **DATE CHECK (NOT 4 DEC):** ECB weather study 3 Dec · England flu figures 3 Dec · UN Nyala condemnation 3 Dec · González lands 3 Dec · Boko Haram attack 2 Dec · UNDP report 1 Dec · Buffett dies 1 Dec.
- **Masthead count line:** "26 SOURCED STORIES · 13 DRAWN SCENES · 13 IN BRIEF" — matches the page exactly.

## Layout notes
- Masthead navy 0–102 with gold-standard count line right; red ticker band 102–126 (auto-fit tracked caps); numbers strip; leads 288 tall (scene 126); grid 5×2 at 152 (scene 74); bottom zone = map left (300×104, filled-silhouette continents, pins 1–13) + ALSO navy panel right (2 columns × 7/6 rows); UTC strip on ink; DATE CHECK box; footer with chip legend.
- **Containment:** every scene renders on its own layer and is pasted clipped to its exact box (`draw_scene`) — 0 px spill by construction, confirmed visually per scene.
- Scene art: mall, parliament and train compositions carried over from the 3 Dec engine (parliament gains a 5.50 → 6.00 rate-step chart; train repainted in dawn colours); payrolls, Hormuz, hearing, intercept, strike, heat, OpenAI, Kospi, gavel and chess scenes are new for this edition.
- Crowded pins are nudged a few px and the nudge is disclosed in the map caption: 3/12 share Washington DC, 5/11 are Pyongyang/Seoul, 4/7 are Hormuz/Riyadh. Pin 13 (chess) sits on Tashkent, Sindarov's home base — the verified list gives no venue.

## QA results
- Full-page + native-resolution crops read visually (top, leads, grid, cards 6, map, ALSO, strips): no text overflow, no overlap, no clipped glyphs; ₱, ½ and − render correctly in Liberation/Noto fonts.
- Programmatic guards in the render log: no brief truncations, no head/deck line overflows (grid heads/decks ≤ 2 lines each), lead text ends at 448 of a 456 limit, UTC last item ends at x=996 of 996 available.
- Counts consistent everywhere: 26 stories = 13 scenes + 13 briefs; briefs numbered 14–26; masthead, ALSO header ("13 MORE STORIES") and numbers strip all agree.
- File 216,842 B ≤ 1 MiB ✓ · exactly 1024×1024 ✓ · deterministic ✓.

## Rewordings (no stories dropped)
- Brief 14: dropped the "Court:" prefix (the FED. COURT source tag carries it) so the line fits without truncation; wording follows the verified item ("illusory discounts … 266 products").
- Grid decks 5, 6 and 12 shortened to fit the two-line deck budget — wording only, every figure unchanged (₱817.87m, $2.25m, dawn crossing all kept).
- Scene 13's deck says "stretching Sindarov's lead over the champion" for the plan's "leads 5–3, Game 9 drawn → 5½–3½"; the score itself is in the headline, ribbon and numbers strip.
