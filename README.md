# The World in One Day — Friday 4 December 2026 (ANGKA RAKSASA edition)

One front page for Friday 4 December 2026, built for make.fun's
"Sum up 4 December's world news in one image" bounty
(`news-image-20261204`).

**41 sourced stories**: 15 drawn scenes in impact order + 26 one-line
briefs. Every scene leads with one giant number — the day's defining
statistic — and one big flat icon, so the page still reads at
thumbnail size:

1. Kyiv 14 killed / 88 injured (prosecutors' Friday revision)
2. Papua 62 dead (39 in Wamena), 69 hurt, 11,111 displaced
3. Tunisia ≥23 migrants drowned, four of them children
4. Saudi Arabia intercepts a Houthi cruise missile, 01:04 GMT
5. Syria: IDF kills 6 armed suspects in the Yarmouk Basin
6. US payrolls −6,000 against a +90,000 forecast
7. Hormuz: IRGC mine claim (labelled CLAIM — unverified)
8. Kospi −5.01% close after a +2.98% intraday peak
9. OpenAI ~20% under outlook; Nvidia −7.8% to $138.81
10. RBI shock hike to 6.00%
11. Woolworths database holding ~14m records breached
12. Madagascar: arrest warrants for the ex-president and ex-PM
13. Yoon's drone-case term cut 30 → 23 years (Seoul)
14. Canada +23,900 jobs; jobless 6.7% → 6.4%
15. Kim Jong Un home by train — first China state visit in 44 years

Plus a six-cell FRIDAY IN NUMBERS strip, a numbered world map
(15 pins), an 8-stamp UTC timeline, and a DATE CHECK strip that names
what was excluded and why (including the dropped TSMC "$100bn
top-up" — already-announced money, anchored to a 5 December
clarification).

## Files

- `entry.png` — the page, 1024×1024, deterministic.
- `draw.py` — the renderer (Python + Pillow). `python3 draw.py`
  redraws `entry.png` byte-identically.
- `main.py` — the pressman: verifies the page's PNG structure and
  dimensions, then prints a verified identical copy to `./entry.png`.
- `BUILD-REPORT.md` — measurements and verification notes.

Scenes are drawn editorial artwork, not photographs. Every figure was
checked against wire or primary sources dated Friday 4 December 2026
(UTC) before it was set in type.
