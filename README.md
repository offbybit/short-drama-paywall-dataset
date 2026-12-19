# Short Drama Paywall & AI Transparency Dataset

Empirical, live-verified datasets auditing vertical short-drama apps (**ReelShort**, **GoodShort**, **DramaBox**, and **ShortMax**): episode lengths, free-episode paywall cutoffs, official AI vs. live-action production disclosures, web page removal rates, and platform-specific view snapshots.

## Dataset Index

| Release | Snapshot Date | Titles / Listings | Cadence | Files |
| --- | --- | --- | --- | --- |
| [Q4 2026 Paywall & AI Transparency Index](./2026-q4-paywall-ai/) | 2026-12-19 (views: 2026-12-19) | 445 titles / 447 listings | Quarterly | [CSV](./2026-q4-paywall-ai/data/titles_q4_2026.csv) · [JSON](./2026-q4-paywall-ai/data/summary_q4_2026.json) · [Python verification](./2026-q4-paywall-ai/analysis/reproduce_q4.py) |

## Key Empirical Findings (Q4 2026, n = 445 Titles / 447 Listings)

- **Free preview share:** Across **349** live-verified web paywalls, viewers receive an average of **8.4 free episodes** (**17.7%** of total length) before coins or a subscription are required.
- **Platform paywall spread:** GoodShort unlocks **15%** (7.6 / 51.3 eps), ReelShort **19.4%** (9.9 / 56.6 eps), and ShortMax **21.8%** (7.9 / 46.7 eps). DramaBox exposes free locks on only **5 of 85** tracked web pages.
- **Web link rot:** **44 of 447** tracked listings (9.8%) returned HTTP 404 or redirected to the homepage, led by ShortMax at **43.1%** (31/72).
- **AI disclosure gap:** **299 of 445** titles (**67.2%**) carry no verifiable official AI-vs-live-action disclosure on web listings. ReelShort discloses production status on **100%** (120/120) of tracked titles.
- **ReelShort read distribution (2026-12-19 snapshot):** live-action titles (n = 60) lead AI titles (n = 46) on both median (**28.6M** vs. **26.3M**) and average reads (**73.5M** vs. **62.9M**, **+17%**).

## Methodology & Sample Limitations

1. **Sample boundary:** This is an observational audit of 445 English-facing vertical short dramas cataloged through 2026-12-19—not a full census of every title on all four apps.
2. **Direct live verification:** Episode counts and free-episode lock points are recorded directly from official platform web pages (never estimated).
3. **Non-comparable view metrics:** `platformViews` reflects each platform's own published public counter from the 2026-12-19 snapshot. Do **not** merge or rank raw counts across different apps.
4. **DramaBox web paywall caveat:** DramaBox discloses free-episode locks on only 5 of 85 web listings; exclude DramaBox from cross-platform free-share rankings.

## Reproduce the Numbers

```bash
python3 2026-q4-paywall-ai/analysis/reproduce_q4.py
```

## License & Attribution

- **Data (`*.csv`, `*.json`, `datapackage.json`):** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Code (`*.py`):** MIT License
- **Full report & methodology:** [Lantern Pop Q4 2026 Paywall & AI Transparency Index](https://lanternpop.com/essays/short-drama-paywall-ai-index-q4-2026/)
- **Open Data Hub:** [lanternpop.com/data/](https://lanternpop.com/data/)
