# Q4 2026 Short Drama Paywall & AI Transparency Dataset

Snapshot date: **2026-12-19** (platform view counters from **2026-12-19**)
Coverage: **445 tracked dramas** / **447 platform listings** across ReelShort, GoodShort, DramaBox, and ShortMax.

## Files

- `data/titles_q4_2026.csv` — Row-level catalog (447 rows, 13 columns, UTF-8).
- `data/summary_q4_2026.json` — Aggregated platform, production, ReelShort read-count, genre, and trope benchmarks.
- `analysis/reproduce_q4.py` — Zero-dependency Python 3 script reproducing every summary metric directly from `titles_q4_2026.csv`.

## Column Dictionary (`titles_q4_2026.csv`)

| Column | Type | Description |
| --- | --- | --- |
| `slug` | string | Stable lowercase dataset row key identifying the title across snapshots. |
| `title` | string | Official English drama title as shown on the licensed platform page. |
| `app` | string | Licensed vertical short-drama platform (ReelShort, GoodShort, DramaBox, or ShortMax). |
| `episodes` | integer | Total published episode count read directly from the official platform web listing (blank if undisclosed). |
| `freeEpisodes` | integer | Count of free opening episodes unlocked before the paywall on the live official web listing (blank if undisclosed on web). |
| `freePct` | number | Percentage of total episodes unlocked for free (freeEpisodes / episodes * 100, rounded to 1 decimal place). |
| `production` | string | Official production disclosure (live-action, ai, or mixed only when explicitly stated by the platform; otherwise unknown). |
| `status` | string | Series completion status when explicitly published by the platform (completed or ongoing; blank if omitted). |
| `pageGone` | boolean | True when our re-check observed the official drama web page returning HTTP 404 or redirecting to the platform homepage. |
| `platformViews` | integer | App-specific public play/view counter from the 2026-12-19 snapshot (blank if unavailable; never compare raw counts across different apps). |
| `genres` | string | Pipe-delimited normalized genres assigned to the title (e.g., Romance|Mafia|Drama). |
| `tropes` | string | Pipe-delimited normalized lowercase story tropes (e.g., revenge|hidden identity|mafia). |
| `publishedDate` | date | Date (YYYY-MM-DD) the title was verified and cataloged in this index. |

## Caveats & Intended Use

- **Sample boundary:** This is an observational audit of 445 English-facing vertical short dramas (447 platform listings) cataloged through 2026-12-19—not a full census of every title on all four apps.
- **DramaBox web paywall caveat:** DramaBox exposes free-episode locks on only 5 of 85 tracked web pages (6%); exclude DramaBox from cross-platform free-share rankings.
- **Title-level vs. listing-level deduplication:** Because a small number of titles appear on multiple apps, `titles_q4_2026.csv` has one row per platform listing (447 rows for 445 unique `slug` values). Keep `pageGone = true` rows when computing link-rot rates, and **deduplicate by `slug`** (excluding titles where all listings have `pageGone = true`) before computing active series length medians, production breakdowns, or genre/trope frequencies.
- **Platform-specific view counts:** Never merge or compare `platformViews` across apps—ReelShort, GoodShort, and DramaBox define and count views differently.
- Suitable for media-economics analysis, paywall transparency studies, AI content disclosure audits, and genre/trope trend modeling. Expected update cadence: quarterly.

## Citation

> Lantern Pop Editorial Team (2026). *The Lantern Pop Short Drama Paywall & AI Transparency Index (Q4 2026)*. CC-BY-4.0. https://lanternpop.com/essays/short-drama-paywall-ai-index-q4-2026/
