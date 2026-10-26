"""What separates promoted from not-promoted players at each promotion window (dev only).

Reads our own bot result files (results.jsonl of the named experiments). For every review
it takes the status just before the review and whether a promotion arrived the same month,
then compares promotion rates by grade, time at level, wellbeing, risk and time at the
per-level stat limit (the highest value any game reached at that level).

    python3 tools/bot/promotion_analysis.py exp1 exp3
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

RUNS = Path(__file__).resolve().parent / "runs"
GROWTH = ("skill", "network", "output")


def load(exps):
    for exp in exps:
        for line in (RUNS / exp / "results.jsonl").read_text().splitlines():
            r = json.loads(line)
            if r.get("status") == "ok":
                yield r


def main():
    games = list(load(sys.argv[1:] or ["exp1"]))
    cap = defaultdict(lambda: defaultdict(int))
    for g in games:
        for q in g["quarters"]:
            s = q["status"]
            for k in GROWTH:
                cap[s["level"]][k] = max(cap[s["level"]][k], s[k])

    rows = []
    for g in games:
        promo_months = {p["month"] for p in g["promotions"]}
        incident_months = [t["month"] for t in g.get("event_texts", []) if "landmines" in t["text"].lower()]
        for rv in g.get("reviews", []):
            b = rv.get("before")
            if not b:
                continue
            m, lvl = rv["month"], b["level"]
            prior = [q["status"] for q in g["quarters"] if m - 6 <= q["month"] < m and q["status"]["level"] == lvl]
            at_cap_now = sum(b[k] >= cap[lvl][k] for k in GROWTH)
            q_at_cap = {k: sum(s[k] >= cap[lvl][k] for s in prior) for k in GROWTH}
            hr = [x[1] for x in rv.get("hr", [])]
            rows.append({
                "level": lvl, "promoted": m in promo_months, "grade": rv["grade"],
                "dur": b["duration_in_level"], "health": b["health"], "dignity": b["dignity"],
                "risk": rv.get("risk", 0), "hr_max3": max(hr) if hr else 0,
                "incident6": any(m - 6 <= x <= m for x in incident_months),
                "at_cap_now": at_cap_now, "all_capped_both_q": all(q_at_cap[k] == len(prior) and prior for k in GROWTH),
                "n_prior": len(prior)})

    def rate(rs):
        return f"{sum(r['promoted'] for r in rs) / len(rs):.0%} (n={len(rs)})" if rs else "-"

    print(f"games {len(games)}, reviews {len(rows)}")
    print("per-level stat limits:", {k: dict(v) for k, v in sorted(cap.items())})
    for lvl in sorted({r["level"] for r in rows}, key=lambda x: int(str(x).lstrip("L"))):
        rs = [r for r in rows if r["level"] == lvl]
        if len(rs) < 50:
            continue
        print(f"\n== {lvl}: promoted {rate(rs)}")
        print("  grade:", {gr: rate([r for r in rs if r["grade"] == gr]) for gr in "SABCD"})
        print("  months at level:", {f"{lo}-{hi}": rate([r for r in rs if lo <= r["dur"] <= hi])
                                     for lo, hi in ((0, 6), (7, 12), (13, 18), (19, 24), (25, 99))})
        print("  growth stats at limit now:", {n: rate([r for r in rs if r["at_cap_now"] == n]) for n in range(4)})
        print("  all three at limit at both prior quarter ends:", rate([r for r in rs if r["all_capped_both_q"]]),
              "vs not:", rate([r for r in rs if not r["all_capped_both_q"]]))
        print("  health:", {f"{lo}-{hi}": rate([r for r in rs if lo <= r["health"] <= hi]) for lo, hi in ((0, 4), (5, 7), (8, 10))})
        print("  dignity:", {f"{lo}-{hi}": rate([r for r in rs if lo <= r["dignity"] <= hi]) for lo, hi in ((0, 4), (5, 7), (8, 10))})
        print("  risk ledger (quarterly):", {"0": rate([r for r in rs if r["risk"] <= 0]), ">0": rate([r for r in rs if r["risk"] > 0])})
        print("  worst HR level in last 3 months:", {lv: rate([r for r in rs if r["hr_max3"] == lv]) for lv in range(4)})
        print("  incident in last 6 months:", {"yes": rate([r for r in rs if r["incident6"]]), "no": rate([r for r in rs if not r["incident6"]])})
        capped = [r for r in rs if r["at_cap_now"] == 3]
        if capped:
            print(f"  -- among players with all three at the limit (n={len(capped)}):")
            print("     grade:", {gr: rate([r for r in capped if r["grade"] == gr]) for gr in "SABCD"})
            print("     months at level:", {f"{lo}-{hi}": rate([r for r in capped if lo <= r["dur"] <= hi])
                                            for lo, hi in ((0, 6), (7, 12), (13, 18), (19, 99))})
            print("     health:", {f"{lo}-{hi}": rate([r for r in capped if lo <= r["health"] <= hi]) for lo, hi in ((0, 4), (5, 7), (8, 10))})
            print("     dignity:", {f"{lo}-{hi}": rate([r for r in capped if lo <= r["dignity"] <= hi]) for lo, hi in ((0, 4), (5, 7), (8, 10))})
            print("     worst HR level 3m:", {lv: rate([r for r in capped if r["hr_max3"] == lv]) for lv in range(4)})
            print("     incident 6m:", {"yes": rate([r for r in capped if r["incident6"]]), "no": rate([r for r in capped if not r["incident6"]])})


if __name__ == "__main__":
    main()
