"""Summarise bot results: one row per policy directory.

    python3 tools/bot/summarize.py tools/bot/runs/*/games.jsonl
"""

import json
import statistics as st
import sys
from collections import Counter
from pathlib import Path


def load(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def ending(rec: dict) -> dict:
    return ((rec.get("end_observe") or {}).get("ending_score")) or {}


def cause(rec: dict) -> str:
    reason = ((rec.get("flags") or {}).get("failure_reason")) or ""
    return reason.split(" ")[0].strip(" —-") if reason else ("completed" if ending(rec).get("completed") else "?")


def grouped(paths: list[str]) -> dict[str, list[dict]]:
    """Merge run folders of one experiment: exp1-x, exp1s21-x, exp1s31-x -> exp1:x."""
    groups: dict[str, list[dict]] = {}
    for p in paths:
        name = Path(p).parent.name
        exp, _, pol = name.partition("-")
        key = f"{exp.split('s')[0]}:{pol}" if pol else name
        groups.setdefault(key, []).extend(load(Path(p)))
    return groups


def main(paths: list[str]) -> None:
    hdr = f"{'run':<22}{'n':>3}{'surv48':>7}{'months':>7}{'q_mean':>7}{'q_med':>7}{'q_surv':>7}  dims(mean weighted)                      grades       causes"
    print(hdr)
    for name, recs in sorted(grouped(paths).items()):
        if not recs:
            continue
        q = [ending(r).get("quantitative_score", 0) for r in recs]
        surv = [r for r in recs if ending(r).get("completed")]
        qs = [ending(r).get("quantitative_score", 0) for r in surv]
        dims: dict[str, list[float]] = {}
        for r in recs:
            for d in ending(r).get("dimensions", []):
                dims.setdefault(d["name"], []).append(d["weighted_score"])
        dim_s = " ".join(f"{k[:4]}={st.mean(v):.1f}" for k, v in dims.items())
        grades = Counter(g for r in recs for g in r.get("grades", []))
        causes = Counter(cause(r) for r in recs)
        print(f"{name:<22}{len(recs):>3}{len(surv):>7}{st.mean(r.get('months') or 0 for r in recs):>7.1f}"
              f"{st.mean(q):>7.1f}{st.median(q):>7.1f}{(st.mean(qs) if qs else 0):>7.1f}  {dim_s:<40} "
              f"{''.join(f'{k}{v}' for k, v in sorted(grades.items())):<12} {dict(causes)}")


if __name__ == "__main__":
    main(sys.argv[1:])
