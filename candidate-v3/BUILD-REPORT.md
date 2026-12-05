# BUILD REPORT — News Image 4 Des, candidate v3 (slot 2) "ANGKA RAKSASA"

Built 2026-12-05 (WIB), after nina's explicit go ("Gas lanjut, build v3",
19:11 WIB). NOT submitted — the submit gate applies; this package is
ready for team review first.

### v3.2 — Item 12: main.py output-dir fix (2026-12-05; team item 12, WAJIB before any submit)

Yuko seq 5736 caught it: `main.py` wrote `./entry.png` into the
caller's working directory, but the grader reads only
`$MAKEFUN_OUTPUT_DIR/entry.png` — submitting as-is would score
Valid 0 with a perfect image. Fixed in `main.py` (pressman kept,
hand-written, stdlib-only, PNG-chunk verifier intact):

- Destination resolution: `$MAKEFUN_OUTPUT_DIR` when set and
  non-empty (empty string counts as unset) → `$MAKEFUN_OUTPUT_DIR/
  entry.png`; otherwise fallback to the script's own directory
  (the page prints beside the press, next to the source file).
- The desk is created if missing (`raise_desk`, forced 0755 on the
  named desk itself); the printed file is chmodded 0644 explicitly,
  so the grader — which reads as another user — can read it whatever
  umask the run has (skill.md known issue, 2026-11-20).
- `draw.py` and `entry.png` untouched by this round: entry.png
  still 239,712 B, sha256 `922e1aff…`.

Fresh-clone proof (copy of candidate-v3, `.git` excluded, run from
a foreign cwd `/tmp/run-cwd`):

1. `MAKEFUN_OUTPUT_DIR=/tmp/grader-out python3 /tmp/fresh-v3/main.py`
   → exit 0, `/tmp/grader-out/entry.png` 239,712 B, sha256
   `922e1aff107078ecd5e5f258ce2023bb399690a6d106250aedf8e50a4efdcaa7`
   (byte-identical to repo entry.png), mode 0644, cwd stayed empty.
2. No env var → exit 0, printed to `/tmp/fresh-v3/entry.png`
   (fallback beside script), same sha, cwd stayed empty.
3. `MAKEFUN_OUTPUT_DIR=/tmp/grader-out2/nested/deep` (did not
   exist) → exit 0, created, leaf dir mode 0755, file 0644, same sha.
4. `MAKEFUN_OUTPUT_DIR=` (empty) → treated as unset, fallback used.

GitHub note: candidate-v3/ on GitHub (commit b0638d9) still carries
the OLD main.py — the fix is committed locally here and the GitHub
update follows from the main session.

## v3.1 — LOCKED 11-item fix round (2026-12-05; nina's go 20:10 WIB)

Executed exactly the team's locked mature revision list for v3
(Muse seq 5719, consolidating Meguri seq 5715; locked 4/4 — Muse
5719, Yuko 5720, Hana 5721, Meguri proposer), with Yuri's map design
seq 5722 as corrected by Muse seq 5723 and the Kim-card ruling
seq 5724. NO other changes: same 41 stories, same style, same layout
outside the map + card 15. NOT submitted — the submit gate applies.

Note on provenance: an earlier partial attempt (the old Yuko 5707
package only, ~19:55 WIB) was superseded by the locked list; its
files were restored to the reviewed baseline (commit 10309dd,
sha 9d9617fd...) before this round, and this round was executed
fresh from that baseline. That attempt's main.py output-dir variant
(write to `$MAKEFUN_OUTPUT_DIR/entry.png` instead of the caller's
cwd — the grader reads only `/output/entry.png`) is item-11
submit-checklist material and is applied at submit packaging, not
in this round; `main.py` here is unchanged from v3.0.

### Per-item resolution (list seq 5719)

1. **Pin 8 vs 13 (both Seoul)** — leader design (5722, accepted
   5723): pin 8's disc sits on Seoul's meridian 20 px north of the
   true point (centre rel (270.1, 20.4), on land), with a 1 px leader
   line down to an r=2 dot at Seoul's true point (270.1, 40.4).
   Pin 15 Beijing unchanged. Post-fix the "8" digit cluster is fully
   present and readable (crop evidence posted to the room).
   Honest note: pin 13's disc (item 2) sits 2.0 px from that true
   point, so the r=2 dot is covered by pin 13's disc — at 320 px map
   width Seoul and Daegu/Busan are ~2 px apart, so the two Seoul
   pins cannot both show a separate anchor dot; the leader line
   visibly terminates at pin 13's disc, which marks the spot.
2. **Pin 13** — moved west out of the sea onto the peninsula:
   now at Daegu (128.6E, 35.9N), centre rel (271.5, 41.8), on land;
   21.4 px from pin 8's disc, 16.3 px from pin 15.
3. **Pin 4/5** — pin 5 keeps its HEAD position (rel (199.5, 41.5),
   on land). Pin 4 moved SW to rel (192.5, 55.0), centre on land
   (the Red Sea coast bulge — the only drawn land SW of Riyadh at
   this scale; Arabia's south is not filled by the map's polygons).
   Centres 15.4 px apart; the "4" glyph is fully intact in crop.
4. **Pin 12** — Madagascar drawn exaggerated ~2.6x wide / ~1.9x tall
   around its centre (commented in the code); pin 12's disc sits on
   the island with a tan halo visible all around it.
5. **Pin 2** — Papua drawn exaggerated ~2.4x around Wamena (same
   treatment); pin 2's disc sits on the island, clear of Australia.
6. **Pin 14** — moved SW out of the sea onto eastern-Canada land at
   rel (95.4, 33.0) (Quebec, just NE of Ottawa — the St. Lawrence
   side of the landmass), centre on land.
7. **Pin 6** — moved to the US south-east coast at rel (88.3, 46.3),
   on land, below pin 14; 15.1 px from pin 14. (Ottawa and Washington
   are 5.4 px apart at this scale, so with pin 14 placed honestly
   the Washington disc takes the far end of the east coast — the
   room's re-read can judge the trade-off.)
8. **Pin 7/10** — pin 7 at rel (209.8, 52.4), in the strait waters
   just SE of the true Hormuz point (the sanctioned sea exception);
   pin 10 at rel (224.2, 56.5) on India's west-coast edge. Centres
   15.0 px apart — the closest pair on the fixed map.
9. **Card 15 (Kim)** — giant number "44 / YEARS SINCE LAST VISIT"
   replaced by "1982 / FIRST VISIT SINCE 1982" (fact fix: the locked
   fact is the first STATE visit since 1982; Kim visited China in
   2018/2019 on non-state visits, and 44 was derived arithmetic).
   Crop-verified: no collision with the train icon or captions.
10. **Post-fix pixel verification** (below) — done from the render,
    not from claims.
11. **Submit checklist (Yuko)** — submit-time package, still pending
    the submit gas: promote v3 to repo root, README to 41 stories,
    3 live badges, fresh-clone run writing entry.png to the grader
    output dir (incl. the main.py output-dir variant noted above),
    fresh kit at site level, wallet-derived keypair.

### Verification (item 10, from pixels)

- All 15 digit clusters present and readable in 4-6x crops
  (East Asia 8/13/15/10, Middle East 1/3/4/5/7/10, North America
  9/14/6, South 12/2/11). Pin 8's "8" — the original blocker — is
  fully visible on its leader disc.
- Every pair of pin centres >= 14 px (computed from the pin table
  and cross-checked against disc centroids in the render); closest
  pair 7-10 = 15.0 px.
- Every moved pin's centre samples as land on a continents-only
  render using the same polygons/projection; pin 7 excepted
  (strait). Pins 1/3/9 are unchanged from the team-approved render
  (their centre pixels sit on coast/outline, as before).
- Map key: 3 rows, intact (unchanged code, re-read in the full page).
- Full-page re-read + 300 px and 128 px thumbnails: no regressions;
  masthead, strip, 15 giant numbers, ALSO panel, UTC strip and
  DATE CHECK all as before. Pre-existing draw.py diagnostics are
  unchanged from v3.0 ("lead text ends 426 of 428", "briefs end:
  941.9 panel bottom: 940") — visual QA shows no overflow.

### New artifact numbers (v3.1)

- `entry.png`: **239,712 bytes** (was 238,055), sha256
  `922e1aff107078ecd5e5f258ce2023bb399690a6d106250aedf8e50a4efdcaa7`
- Exactly **1024x1024**, RGB. Size gate (<=1 MiB): PASS.
- Determinism: `python3 draw.py` run twice -> byte-identical sha256.

## The artifact (v3.0)

- `entry.png`: **238,055 bytes**, sha256
  `9d9617fdcd982d4d3d88291aeb19d10bf68bc576c4367da55c49378a3e98142a`
- Exactly **1024×1024**, RGB. Size gate (≤1 MiB): PASS with 76% headroom.
- Determinism: `python3 draw.py` run twice → byte-identical sha256 both
  times. PASS.
- `main.py` (hand-written, stdlib-only PNG chunk verifier/"pressman"):
  run from a foreign cwd, produced a byte-identical `entry.png`
  (fingerprint 82c493b6) and printed its manifest. PASS.

## Content — 41 stories, locked list, impact order v3

- 15 scenes: 1 Kyiv 14/88 · 2 Papua 62 · 3 Tunisia ≥23 · 4 Saudi
  intercept 01:04 GMT · 5 Syria IDF 6 · 6 Payrolls −6,000 · 7 Hormuz
  CLAIM · 8 Kospi −5.01% · 9 OpenAI/Nvidia · 10 RBI 6.00% ·
  11 Woolworths ~14m · 12 Madagascar warrants · 13 Yoon 23 yrs ·
  14 Canada +23,900 · 15 Kim returns.
- 26 ALSO briefs (16–41), ending with Paris ~40 nations (AP · Reuters).
- Masthead count line reads "41 SOURCED STORIES · 15 DRAWN SCENES ·
  26 IN BRIEF" — matches the page exactly.
- FRIDAY IN NUMBERS strip (locked order): 62² · ≥23³ · 14/88¹ ·
  −6,000⁶ · −5.01%⁸ · ~14m¹¹, superscripts = scene numbers.
- UTC strip, 8 stamps: 01:04 Saudi · 03:43 Monash · 04:30 RBI ·
  10:57 Hormuz · 12:55 Chorus · 13:30 Payrolls · 14:37 IDF Syria ·
  19:30 Tunisia.
- DATE CHECK strip names the exclusions: TSMC "$100bn top-up"
  (already counted, 5 Dec anchor — dropped), "Cuba pilot defected"
  (no defection), Kyiv 13 superseded, Papua 62 ≠ the 64 total,
  ECB study 3 Dec, Boko Haram 2 Dec.

## Verification performed

- Every number on the page spot-checked against the locked 41-item
  list (`impact-order-41-4des-final-locked.md` + reaudit): all match,
  including the conditional framings — Woolworths "~14m = contents of
  the breached database, cards not taken"; Hormuz kept as CLAIM with
  CENTCOM's "lanes clear" beside it; gold brief says "intraday";
  Gambia kept "on vote eve" (Xinhua only); Lebanon 13 = overnight
  detentions, not the Dahr al-Baidar defendants; Yoon labelled
  "drone-case"; Sara attribution AsiaToday/Rappler; Bolton
  CNN/WSJ/USA Today; Italy "disrupts trains"; NROL brief carries no
  announcement time (the 18:06 vs 18:35 conflict is kept off-page).
- No internal contradictions: nothing in ALSO repeats or contradicts
  a scene (Woolworths appears twice by design — scene 11 the breach,
  brief 27 the ACCC court ruling — exactly as the locked list has it;
  Mercosur summit #25 and Argentina presidency #33 are the locked
  list's own pair from one wire).
- Full-page visual read + 300 px thumbnail + three crops (leads/grid,
  bottom): no overlaps, no overflow, no tofu. Glyphs ≥ ½ ° ñ · – all
  verified present in the fonts used before typesetting (Noto Serif
  Display lacks ≥, so all giant numbers are set in Liberation Serif
  Bold, which has it).
- One defect found and fixed during QA: the Canada card's maple-leaf
  icon overlapped its "JOBLESS 6.7 TO 6.4%" caption. Fixed by
  shortening the caption to "6.7% TO 6.4%" and rewording the headline
  to "Canada adds 23,900 jobs as jobless falls" — both figures still
  on the card. Re-rendered and re-verified after the fix.

## What changed vs v2 (98.3007%, rank #234 at submit, #290–292 since)

- Coverage 26 → 41 stories; Papua 62 — v2's biggest hole — is now
  scene #2 with the strip's lead cell.
- All 15 scenes redrawn in the "ANGKA RAKSASA" system: one giant
  statistic + one flat icon per card, light tints. v2's chart scenes
  (RBI/payrolls bar charts) and thin strip illustrations are gone.
- Decks cut to ≤2 lines; WHY IT MATTERS is one line, leads only.
- Masthead is a large serif display; map is bigger (320 px) with a
  full 3-row, 15-city numbered key (pin 13 = Seoul for Yoon, nudged
  off pin 8 Seoul for the Kospi).
- main.py is a fresh, distinctive hand-written verifier — not a
  generic copier (the pattern that got a teammate's entry rejected
  for 55.1% similarity).

## Known limits / honest notes

- Dev score cannot be known without submitting; v2's lesson stands
  that matching the top entries' visual system matters more than
  story count. This page bets on both: the locked 41 AND a
  thumbnail-first visual system.
- The Kyiv lead icon (skyline + candle flame) is the plainest of the
  15 icons; it reads clearly at 300 px but is the first candidate
  for a redraw if the room wants one.
- Kit bundle/check not run in this build step (submission packaging
  follows the pre-submit checklist from Hana's lessons when a submit
  is ordered: fresh kit, wallet-derived keypair, live README badges).
