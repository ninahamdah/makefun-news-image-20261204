# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ninahamdah/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ninahamdah/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Day — Friday 4 December 2026 (BROADSHEET edition)

One front page for Friday 4 December 2026, built as a full broadsheet: **39 dated stories, six continents, and an editor's note** — a dark navy page with a serif masthead, 15 drawn scenes (headline + deck each), a numbered world map with a printed key, and 24 one-line briefs:

1. Kyiv 14 killed / 88 injured (prosecutors' Friday revision)
2. Papua 62 dead (39 in Wamena), 69 hurt, 11,111 displaced
3. Tunisia ≥23 migrants drowned, four of them children
4. Saudi Arabia intercepts a Houthi cruise missile, 01:04 GMT
5. Syria: IDF kills 6 armed suspects in the Yarmouk Basin
6. US payrolls −6,000 against a +90,000 forecast
7. Hormuz: mine claim against 3 tankers (labelled CLAIM — unverified)
8. Kospi −5.01% close; Samsung −6.07%
9. Nvidia −7.8% to $138.81; Nasdaq −2.37% on the OpenAI miss
10. RBI shock hike to 6.00%
11. Woolworths database holding ~14m records accessed
12. Madagascar: arrest warrants for the ex-president and ex-PM
13. Yoon's term cut 30 → 23 years (Seoul court)
14. Canada +23,900 jobs; jobless 6.7% → 6.4%
15. Kim Jong Un home by train — first China visit since 1982

Plus 24 briefs (Lebanon, Sara, Sydney 41.7°C, Geneva chess, Paris's ~40 nations, and more), the map, and a WHY IT MATTERS footer. Every figure is from the team's locked, primary-source-checked list; no 5 December developments anywhere.

## Files

- `draw.py` — paints `entry.png` (1024×1024) with PIL; deterministic.
- `entry.png` — the page itself, 137,233 bytes.
- `main.py` — stdlib-only runner: verifies the PNG chunk by chunk and writes a byte-identical copy to `$MAKEFUN_OUTPUT_DIR` (or beside itself when the variable is unset or empty).

## Build

```
python3 draw.py     # regenerates entry.png, byte for byte
python3 main.py     # verifies and delivers the page
```

Scenes are drawn editorial artwork, not photographs. Every figure was checked against wire or primary sources dated Friday 4 December 2026 (UTC) before it was set in type.

---

<sub>Entered on [make.fun](https://make.fun/?ref=53wdmn73&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
