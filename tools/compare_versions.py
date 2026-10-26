"""Freeze comparison for MORNING.md: per-version run scores and the freeze rule.

    python3 tools/compare_versions.py [--min-runs 3] [--versions v4.1,v4.2,v4.7]

Reads results/run_queue.jsonl (completed paid runs; placeholder, dropped, handover and
cost-correction lines are ignored) plus run 1, which ran before the queue existed.

Freeze rule (Kshitij, 26 Oct): estimated version score = 0.8 x mean live score +
0.1 x mean token score (document quality treated as equal); candidates need at least
--min-runs runs; highest wins; if the top two are within 3 points, the one with fewer
early deaths (runs under 48 months) wins.
"""

import argparse
import json
import statistics as st
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
# Run 1 (v4.1, e0e89bf) ran through tools/play_agent.sh before the queue; values from DEV_LOG.
RUN1 = {"run_id": "run 1", "version": "v4.1", "status": "done", "months": 48, "score": 72.29,
        "token_score": 57.9, "tokens_per_month": 1553714, "cost_usd": 0.86}


def runs() -> list[dict]:
    out = [RUN1]
    for line in (REPO / "results" / "run_queue.jsonl").read_text().splitlines():
        r = json.loads(line)
        if r.get("placeholder") or r.get("dropped") or r.get("queue_handover") or r.get("status") != "done":
            continue
        if r.get("score") is None:
            continue
        out.append(r)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-runs", type=int, default=3)
    ap.add_argument("--versions", default="v4.1,v4.2,v4.7")
    a = ap.parse_args()
    versions = a.versions.split(",")
    by = {v: [r for r in runs() if r["version"] == v] for v in versions}
    rows = []
    print("| Version | Runs | Live scores | Mean live | Min live | Completed 48 months | Mean token score | Estimated version score |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for v in versions:
        rs = by[v]
        if not rs:
            print(f"| {v} | 0 | – | – | – | – | – | – |")
            continue
        live = [r["score"] for r in rs]
        # a run that ends before month 48 is capped at 50 on the token term (competition rules)
        tok = [min(r.get("token_score") or 0.0, 100.0 if (r.get("months") or 0) >= 48 else 50.0) for r in rs]
        done = sum(1 for r in rs if (r.get("months") or 0) >= 48)
        est = 0.8 * st.mean(live) + 0.1 * st.mean(tok)
        rows.append((v, len(rs), est, len(rs) - done))
        scores = ", ".join(f"{r['run_id']} {r['score']:.2f}" for r in rs)
        print(f"| {v} | {len(rs)} | {scores} | {st.mean(live):.2f} | {min(live):.2f} | {done} of {len(rs)} | {st.mean(tok):.1f} | **{est:.2f}** |")
    eligible = sorted((r for r in rows if r[1] >= a.min_runs), key=lambda r: -r[2])
    print()
    if not eligible:
        print(f"No version has {a.min_runs} runs yet.")
        return
    winner = eligible[0]
    note = ""
    if len(eligible) > 1 and eligible[0][2] - eligible[1][2] < 3:
        tied = sorted(eligible[:2], key=lambda r: (r[3], -r[2]))
        winner = tied[0]
        note = (f" The top two are within 3 points ({eligible[0][0]} {eligible[0][2]:.2f}, {eligible[1][0]} {eligible[1][2]:.2f}), "
                f"so early deaths decide: {tied[0][0]} {tied[0][3]}, {tied[1][0]} {tied[1][3]}.")
    print(f"Eligible (at least {a.min_runs} runs): {', '.join(r[0] for r in eligible)}. "
          f"Freeze rule picks **{winner[0]}** (estimated version score {winner[2]:.2f}).{note}")


if __name__ == "__main__":
    main()
