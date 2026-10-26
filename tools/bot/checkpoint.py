"""Checkpoint the bot experiment: summary files, mechanics_draft.md and progress.md in tools/bot/results/, commit and push.

Run by experiments.py every 30 minutes or 100 games, and by resume.sh. Safe to run by hand:

    python3 tools/bot/checkpoint.py [--no-git]
"""

import argparse
import io
import json
import math
import os
import statistics as st
import subprocess
import sys
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
RESULTS = HERE / "runs" / "exp1" / "results.jsonl"
RESULTS2 = HERE / "runs" / "exp2" / "results.jsonl"
OUT = HERE / "results"
BRANCH = "overnight-2026-10-26"
sys.path.insert(0, str(HERE))
import mechanics  # noqa: E402
from experiments import PLAN  # noqa: E402

HEALTH_COSTING = ("High-intensity work", "Skill learning")


def load(path: Path = RESULTS) -> list[dict]:
    recs = []
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                recs.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return recs


def ending(r: dict) -> dict:
    return ((r.get("end_observe") or {}).get("ending_score")) or {}


def cause(r: dict) -> str:
    if ending(r).get("completed") or (r.get("months") or 0) >= 48:
        return "Completed"
    reason = ((r.get("flags") or {}).get("failure_reason")) or "?"
    return reason.split(" ")[0]


def attribution(r: dict) -> str:
    """Who caused the ending: 'event', 'quarterly' or 'mixed' (see tools/bot/results/mechanics_draft.md for the rules)."""
    c = cause(r)
    if c == "Completed":
        return "-"
    if c == "Trust":
        return "quarterly" if (r.get("risk_from_actions") or 0) > 0 else "event"
    if c in ("Blackout", "Breakdown", "After"):
        last = (r.get("quarters") or [])[-2:]
        took = any(a in HEALTH_COSTING for q in last for a in q.get("energy", []))
        return "quarterly" if took else "event"
    if c == "Broke":
        return "event"
    return "mixed"   # Dismissed, Isolated, Obsolete: driven by growth, which both shape


def se(p: float, n: int) -> float:
    return math.sqrt(p * (1 - p) / n) if n else 0.0


def policy_table(recs: list[dict]) -> str:
    by = defaultdict(list)
    for r in recs:
        if r.get("status") == "ok":
            by[r["policy"]].append(r)
    rows = ["| Policy | n | Completed (±se) | Mean score | Mean score, completed | Event-caused endings | "
            "Quarterly-caused endings | Mixed (reviews) | Score excl. event-caused | Grades |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    order = sorted(by, key=lambda p: -st.mean(ending(r).get("quantitative_score", 0) for r in by[p]))
    for p in order:
        rs = by[p]
        n = len(rs)
        comp = [r for r in rs if cause(r) == "Completed"]
        att = Counter(attribution(r) for r in rs)
        q = [ending(r).get("quantitative_score", 0) for r in rs]
        qc = [ending(r).get("quantitative_score", 0) for r in comp]
        qx = [ending(r).get("quantitative_score", 0) for r in rs if attribution(r) != "event"]
        pc = len(comp) / n
        grades = Counter(g for r in rs for g in r.get("grades", []))
        rows.append(f"| {p} | {n} | {pc:.0%} ±{se(pc, n):.0%} | {st.mean(q):.1f} | "
                    f"{st.mean(qc) if qc else 0:.1f} | {att['event']} | {att['quarterly']} | {att['mixed']} | "
                    f"{st.mean(qx) if qx else 0:.1f} | {' '.join(f'{k}{v}' for k, v in sorted(grades.items()))} |")
    return "\n".join(rows)


def write_csv(recs: list[dict]) -> None:
    OUT.mkdir(exist_ok=True)
    cols = ["game_id", "policy", "status", "months", "completed", "score", "cause", "attribution", "grades",
            "promotions", "risk_quarterly", "level", "wealth", "health", "dignity", "skill", "network", "output"]
    lines = [",".join(cols)]
    for r in recs:
        fs = r.get("final_status") or {}
        row = [r.get("game_id"), r.get("policy"), r.get("status"), r.get("months"),
               int(cause(r) == "Completed") if r.get("status") == "ok" else "", ending(r).get("quantitative_score"),
               cause(r) if r.get("status") == "ok" else "", attribution(r) if r.get("status") == "ok" else "",
               "".join(r.get("grades", [])), len(r.get("promotions", [])), r.get("risk_from_actions"),
               fs.get("level"), fs.get("wealth"), fs.get("health"), fs.get("dignity"), fs.get("skill"),
               fs.get("network"), fs.get("output")]
        lines.append(",".join("" if v is None else str(v) for v in row))
    (OUT / "exp1_games.csv").write_text("\n".join(lines) + "\n")


def mechanics_text(recs: list[dict]) -> str:
    ok = [r for r in recs if r.get("status") == "ok"]
    tmp = OUT / ".mech_input.jsonl"
    tmp.write_text("\n".join(json.dumps(r) for r in ok))
    buf = io.StringIO()
    with redirect_stdout(buf):
        mechanics.main([str(tmp)])
    tmp.unlink()
    return buf.getvalue()


def write_draft(recs: list[dict], now: str) -> None:
    ok = [r for r in recs if r.get("status") == "ok"]
    att = Counter((cause(r), attribution(r)) for r in ok)
    att_rows = "\n".join(f"| {c} | {a} | {n} |" for (c, a), n in sorted(att.items(), key=lambda x: -x[1]))
    text = f"""# Mechanics draft (auto-generated)

Generated {now} from {len(ok)} bot games (`tools/bot/runs/exp1/results.jsonl`). Regenerated at every checkpoint; the curated, human-checked version is `MECHANICS.md`. Development notes only: nothing here goes into `solution/`.

All policies share one frozen story-choice table (`kb_snapshot1.json`), so story choices follow the same rules in every policy. The remaining noise is the game's own draw of events. Policies differ only in quarterly Energy and main-action rules.

## Policy comparison

{policy_table(recs)}

Score excl. event-caused = mean score after removing games whose ending is attributed to story choices; it is the cleanest comparison of quarterly rules.

## Ending attribution

| Ending | Attributed to | Games |
| --- | --- | --- |
{att_rows}

Rules: Trust crisis counts as quarterly-caused if the policy's quarterly actions added hidden risk in that game (game-reported HiddenRisk on the chosen options), otherwise event-caused. Blackout or Breakdown counts as quarterly-caused if a Health-costing Energy action (High-intensity work or Skill learning) was taken in the last two quarters, otherwise event-caused. Broke is event-caused (no quarterly action costs Wealth). Dismissal and other endings are mixed: reviews depend on growth that both shape.

## Robustness check (exp2: keyword story choices instead of the learned table)

{policy_table(load(RESULTS2)) if load(RESULTS2) else "Not run yet."}

If the order of the main policies is the same here, the quarterly conclusions do not depend on how story choices are made.

## Raw mechanics output

```text
{mechanics_text(recs)}
```
"""
    (OUT / "mechanics_draft.md").write_text(text)
    (OUT / "exp1_summary.md").write_text(f"# Experiment 1 summary ({now})\n\n{policy_table(recs)}\n")
    r2 = load(RESULTS2)
    if r2:
        (OUT / "exp2_summary.md").write_text(f"# Experiment 2 summary: keyword story choices ({now})\n\n"
                                             f"{policy_table(r2)}\n")


def write_progress(recs: list[dict], now: str, git_status: str) -> None:
    by = Counter(r.get("policy") for r in recs)
    bad = Counter(r.get("policy") for r in recs if r.get("status") != "ok")
    rows = "\n".join(f"| {p} | {by[p]} / {n} | {bad[p]} |" for p, n in PLAN.items())
    total, target = sum(by[p] for p in PLAN), sum(PLAN.values())
    r2 = Counter(r.get("policy") for r in load(RESULTS2))
    exp2_line = (f"Experiment 2 (robustness, keyword story choices): {sum(r2.values())} / 640 games "
                 f"({dict(r2)})." if r2 else "Experiment 2 (robustness): starts after experiment 1.")
    (OUT / "progress.md").write_text(f"""# Overnight progress

Last update: **{now}** (UTC). Games recorded: **{total} / {target}**.

| Policy | Recorded / target | Timeout or error |
| --- | --- | --- |
{rows}

{exp2_line}

Last checkpoint git: {git_status}

## Resume after a crash or freeze

```bash
cd ~/TechArena && tools/bot/resume.sh          # kills orphans, resumes games, regenerates analysis
```

It skips every game already in `tools/bot/runs/exp1/results.jsonl`; at most the games in progress at the crash are replayed.

## For a new Claude session

1. Read `MORNING.md` if it exists; otherwise this file, then `DEV_LOG.md` (overnight section) and `tools/bot/results/mechanics_draft.md`.
2. When all games are recorded, curate `MECHANICS.md` from `tools/bot/results/mechanics_draft.md` (keep confidence and game counts per conclusion; separate event-caused from quarterly-caused endings).
3. Compare policies on "Score excl. event-caused" and completion. If a policy beats `skillv1` (our Skill rules) clearly, adjust `solution/skills/quarterly-plan/SKILL.md` as general strategy only (no dev numbers or text), keep `solution/design/*` consistent, validate, and log the change in `DEV_LOG.md`.
4. Write `MORNING.md` (summary, Skill changes, what is ready, decisions needed).
Rules: never read package internals, `.data` files or any sqlite file; never use the competition API key.
""")


CHECKPOINT_MSG = "Checkpoint: bot experiment results (rolling, amended each time)"


def git_checkpoint(now: str) -> str:
    """Keep exactly one rolling checkpoint commit at the branch tip, so the public history stays clean."""
    paths = ["tools/bot/results/exp1_summary.md"]
    if (OUT / "exp2_summary.md").is_file():
        paths.append("tools/bot/results/exp2_summary.md")
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}

    def git(*args, timeout=60):
        return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, env=env, timeout=timeout)

    branch = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if branch != BRANCH:
        return f"not committed (current branch {branch}, expected {BRANCH})"
    git("add", "--", *paths)
    tip = git("log", "-1", "--format=%s").stdout.strip()
    amend = ["--amend"] if tip == CHECKPOINT_MSG else []
    c = git("commit", *amend, "-m", CHECKPOINT_MSG, "--only", "--", *paths)
    committed = ("amended checkpoint commit" if amend else "committed checkpoint") if c.returncode == 0 \
        else "nothing new to commit"
    if not git("remote").stdout.strip():
        return f"{committed}; no remote configured, not pushed"
    try:
        p = git("push", "--force-with-lease", "-u", "origin", BRANCH, timeout=90)
        pushed = "pushed to origin" if p.returncode == 0 else f"push failed: {p.stderr.strip()[:160]}"
    except subprocess.TimeoutExpired:
        pushed = "push timed out"
    return f"{committed}; {pushed}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-git", action="store_true")
    a = ap.parse_args()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    recs = load()
    write_csv(recs)
    write_draft(recs, now)
    write_progress(recs, now, f"checkpoint commit {now} (the push result is in tools/bot/runs/exp1/runner.log)")
    status = "skipped (--no-git)" if a.no_git else git_checkpoint(now)
    print(f"checkpoint {now}: {len(recs)} results; git: {status}", flush=True)


if __name__ == "__main__":
    main()
