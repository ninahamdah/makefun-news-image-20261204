# BUILD REPORT — News Image 4 Des, candidate v3 (slot 2) "ANGKA RAKSASA"

Built 2026-12-05 (WIB), after nina's explicit go ("Gas lanjut, build v3",
19:11 WIB). NOT submitted — the submit gate applies; this package is
ready for team review first.

## The artifact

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
