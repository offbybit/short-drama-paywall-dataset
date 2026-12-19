#!/usr/bin/env python3
"""Reproduce and assert headline statistics for the Q4 2026 Short Drama Paywall & AI Transparency Index."""
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean, median

BASE = Path(__file__).resolve().parent.parent
CSV_PATH = BASE / "data" / "titles_q4_2026.csv"
JSON_PATH = BASE / "data" / "summary_q4_2026.json"


def load_rows():
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    rows = load_rows()
    summary = json.loads(JSON_PATH.read_text(encoding="utf-8"))

    by_app = defaultdict(list)
    by_slug = defaultdict(list)
    free_eps = []
    free_pct = []
    rs_views = {"ai": [], "live-action": []}

    for r in rows:
        by_app[r["app"]].append(r)
        by_slug[r["slug"]].append(r)
        if r["freeEpisodes"] != "":
            free_eps.append(int(r["freeEpisodes"]))
        if r["freePct"] != "":
            free_pct.append(float(r["freePct"]))
        if r["app"] == "ReelShort" and r["platformViews"] != "" and r["production"] in rs_views:
            rs_views[r["production"]].append(int(r["platformViews"]))

    # Title-level (deduplicated by slug) stats
    by_prod = defaultdict(lambda: {"titles": 0, "episodes": []})
    active_eps = []
    active_titles = 0
    for slug, srows in by_slug.items():
        first = srows[0]
        prod = first["production"]
        by_prod[prod]["titles"] += 1
        if first["episodes"] != "":
            by_prod[prod]["episodes"].append(int(first["episodes"]))
        if not all(x["pageGone"] == "true" for x in srows):
            active_titles += 1
            if first["episodes"] != "":
                active_eps.append(int(first["episodes"]))

    removed = sum(1 for r in rows if r["pageGone"] == "true")
    unknown_titles = by_prod["unknown"]["titles"]
    rs_rows = by_app["ReelShort"]
    rs_disclosed = sum(1 for r in rs_rows if r["production"] != "unknown")
    la_avg = round(mean(rs_views["live-action"]))
    ai_avg = round(mean(rs_views["ai"]))
    la_ceiling_pct = round(((la_avg - ai_avg) / ai_avg) * 100)

    print(f"Snapshot date: {summary['generatedDate']} (views: {summary['statsSnapshotDate']})")
    print(f"Tracked dramas: {len(by_slug)} ({active_titles} active) | Platform listings: {len(rows)} | Removed: {removed}")
    print(
        f"Free paywalls verified: {len(free_eps)} | Avg free eps: {mean(free_eps):.1f} "
        f"| Median free eps: {median(free_eps):.1f} | Avg free share: {mean(free_pct):.1f}%"
    )
    print(
        f"AI disclosure gap: {unknown_titles}/{len(by_slug)} ({unknown_titles/len(by_slug)*100:.1f}%) unknown "
        f"| ReelShort disclosed: {rs_disclosed}/{len(rs_rows)} ({rs_disclosed/len(rs_rows)*100:.1f}%)"
    )
    print(
        f"Length by production: AI avg {mean(by_prod['ai']['episodes']):.1f} eps "
        f"vs. Live-Action avg {mean(by_prod['live-action']['episodes']):.1f} eps"
    )
    print("\nBy platform:")
    for app in ("GoodShort", "ReelShort", "ShortMax", "DramaBox"):
        arows = by_app[app]
        gone = sum(1 for r in arows if r["pageGone"] == "true")
        act_eps = [int(r["episodes"]) for r in arows if r["pageGone"] == "false" and r["episodes"] != ""]
        fe = [int(r["freeEpisodes"]) for r in arows if r["freeEpisodes"] != ""]
        fp = [float(r["freePct"]) for r in arows if r["freePct"] != ""]
        p_sum = summary["byPlatform"][app]
        assert len(arows) == p_sum["trackedTitles"], f"{app} trackedTitles mismatch"
        assert gone == p_sum["removedPages"], f"{app} removedPages mismatch"
        assert round(gone / len(arows) * 100, 1) == p_sum["removalRatePct"], f"{app} removalRatePct mismatch"
        assert len(fe) == p_sum["freeVerifiedCount"], f"{app} freeVerifiedCount mismatch"
        assert round(mean(fp), 1) == p_sum["avgFreeSharePct"], f"{app} avgFreeSharePct mismatch"
        print(
            f"  {app:10s} | n={len(arows):3d} | removed={gone:2d} ({gone/len(arows)*100:4.1f}%) "
            f"| med_eps={median(act_eps):4.1f} | free_n={len(fe):3d} | avg_free={mean(fe):.1f} "
            f"| avg_share={mean(fp):.1f}%"
        )

    print(f"\nReelShort reads by production (live-action avg ceiling: +{la_ceiling_pct}%):")
    for prod in ("live-action", "ai"):
        vals = rs_views[prod]
        r_sum = summary["reelshortViewsByProduction"][prod]
        assert len(vals) == r_sum["sampleSize"], f"ReelShort {prod} sampleSize mismatch"
        assert round(median(vals), 1) == r_sum["medianReads"], f"ReelShort {prod} medianReads mismatch"
        assert round(mean(vals)) == r_sum["avgReads"], f"ReelShort {prod} avgReads mismatch"
        print(
            f"  {prod:11s} | n={len(vals):2d} | median={median(vals)/1e6:.1f}M | avg={mean(vals)/1e6:.1f}M"
        )

    # Assert title-level and totals parity with summary_q4_2026.json
    assert len(by_slug) == summary["totals"]["trackedDramas"]
    assert active_titles == summary["totals"]["activeDramas"]
    assert len(rows) == summary["totals"]["platformListings"]
    assert len(free_eps) == summary["totals"]["freePaywallVerifiedListings"]
    assert round(mean(free_eps), 1) == summary["totals"]["avgFreeEpisodes"]
    assert round(mean(free_pct), 1) == summary["totals"]["avgFreeSharePct"]
    assert removed == summary["totals"]["removedListings"]
    assert unknown_titles == summary["byProduction"]["unknown"]["titles"]
    assert round(mean(by_prod["ai"]["episodes"]), 1) == summary["byProduction"]["ai"]["avgEpisodes"]
    assert round(mean(by_prod["live-action"]["episodes"]), 1) == summary["byProduction"]["live-action"]["avgEpisodes"]
    print("\nAll totals, platform, production, and ReelShort read assertions match summary_q4_2026.json.")


if __name__ == "__main__":
    main()
