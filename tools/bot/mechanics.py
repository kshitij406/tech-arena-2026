"""Qualitative mechanics from bot games (dev only; feeds docs/mechanics.md, never a Skill).

    python3 tools/bot/mechanics.py tools/bot/runs/*/games.jsonl
"""

import json
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

LEVEL = {f"L{i}": i for i in range(1, 11)}
STATS = ("health", "dignity", "skill", "network", "output", "wealth")


def load(paths):
    for p in paths:
        for line in Path(p).read_text().splitlines():
            if line.strip():
                yield json.loads(line)


def mean(xs):
    xs = list(xs)
    return round(st.mean(xs), 1) if xs else None


def main(paths):
    games = list(load(paths))
    print(f"games: {len(games)}")

    # 1. review grades vs stats just before the review
    by_grade = defaultdict(list)
    for g in games:
        for r in g.get("reviews", []):
            if r.get("before"):
                by_grade[r["grade"]].append(r)
    print("\n1. Stats just before a review, by grade (mean)")
    print(f"   {'grade':<6}{'n':>5} " + " ".join(f"{s[:6]:>7}" for s in STATS) + f"{'level':>7}{'risk':>6}")
    for grade in sorted(by_grade):
        rs = by_grade[grade]
        row = " ".join(f"{mean(r['before'][s] for r in rs):>7}" for s in STATS)
        print(f"   {grade:<6}{len(rs):>5} {row}{mean(LEVEL[r['before']['level']] for r in rs):>7}"
              f"{mean(r['risk'] for r in rs):>6}")
    print("   grade by level (count):")
    tab = defaultdict(Counter)
    for grade, rs in by_grade.items():
        for r in rs:
            tab[r["before"]["level"]][grade] += 1
    for lvl in sorted(tab, key=lambda x: LEVEL[x]):
        print(f"     {lvl}: {dict(sorted(tab[lvl].items()))}")
    print("   grade by review number (count):")
    tab2 = defaultdict(Counter)
    for g in games:
        for i, r in enumerate(g.get("reviews", []), 1):
            tab2[i][r["grade"]] += 1
    for i in sorted(tab2):
        print(f"     review {i}: {dict(sorted(tab2[i].items()))}")
    # output relative to the previous review
    print("   Output gained since previous review vs grade (mean):")
    gain = defaultdict(list)
    for g in games:
        prev = None
        for r in g.get("reviews", []):
            if r.get("before") and prev is not None:
                gain[r["grade"]].append(r["before"]["output"] - prev)
            prev = (r.get("after") or {}).get("output")
    for grade in sorted(gain):
        print(f"     {grade}: {mean(gain[grade])} (n={len(gain[grade])})")

    # 2. promotion effects
    print("\n2. Change across a promotion notice (after - before, mean; includes one story action)")
    d = defaultdict(list)
    n = 0
    for g in games:
        for p in g.get("promotions", []):
            if p.get("before") and p.get("after"):
                n += 1
                for s in STATS:
                    d[s].append(p["after"][s] - p["before"][s])
    print(f"   n={n} " + " ".join(f"{s}={mean(d[s])}" for s in STATS))
    print("   promotions per completed game:", mean(len(g["promotions"]) for g in games if (g.get("months") or 0) >= 48))

    # 3. hidden risk and blow-ups
    print("\n3. Hidden risk")
    blow, trust = [], 0
    for g in games:
        texts = g.get("event_texts", [])
        b = [t["month"] for t in texts if "landmines" in t["text"].lower() or "go up in smoke" in t["text"].lower()]
        blow.append(len(b))
        if ((g.get("flags") or {}).get("failure_reason") or "").startswith("Trust"):
            trust += 1
    print(f"   games with >=1 first blow-up message: {sum(1 for x in blow if x)} / {len(games)}; trust-crisis deaths: {trust}")
    hr_before = Counter()
    for g in games:
        lv = g.get("hr_levels", [])
        for t in g.get("event_texts", []):
            if "landmines" in t["text"].lower():
                prior = [l for m, l in lv if m < t["month"]][-2:]
                hr_before[tuple(prior)] += 1
    print(f"   HR levels in the two months before a first blow-up: {hr_before.most_common(6)}")
    print(f"   risk from quarterly actions (game-reported, mean per game): {mean(g.get('risk_from_actions', 0) for g in games)}")

    # 4. what kills runs
    print("\n4. Endings")
    causes = Counter()
    when = defaultdict(list)
    for g in games:
        c = ((g.get("flags") or {}).get("failure_reason") or "?").split(" ")[0]
        causes[c] += 1
        when[c].append(g.get("months") or 0)
    for c, k in causes.most_common():
        print(f"   {c:<12} {k:>4}  months median {st.median(when[c])}")

    # 5. completed games: what separates high and low scores
    done = [g for g in games if (g.get("months") or 0) >= 48 and g.get("end_observe")]
    if done:
        print(f"\n5. Completed games: {len(done)}")
        dims = defaultdict(list)
        for g in done:
            for x in g["end_observe"]["ending_score"]["dimensions"]:
                dims[x["name"]].append(x["weighted_score"])
        print("   mean weighted: " + " ".join(f"{k}={mean(v)}" for k, v in dims.items()))
        qs = sorted(done, key=lambda g: g["end_observe"]["ending_score"]["quantitative_score"])
        for label, grp in (("bottom third", qs[: len(qs) // 3]), ("top third", qs[-(len(qs) // 3):])):
            if grp:
                fs = [g["final_status"] for g in grp]
                print(f"   {label}: q={mean(g['end_observe']['ending_score']['quantitative_score'] for g in grp)} "
                      f"level={mean(LEVEL[f['level']] for f in fs)} " + " ".join(f"{s}={mean(f[s] for f in fs)}" for s in STATS)
                      + f" promos={mean(len(g['promotions']) for g in grp)} grades={Counter(x for g in grp for x in g['grades'])}")


if __name__ == "__main__":
    main(sys.argv[1:])
