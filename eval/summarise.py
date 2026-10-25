"""Summarise mock episodes: final metrics, minimum per metric, score, tool calls, tokens.

    .venv/bin/python eval/summarise.py eval/runs/<run_id>.jsonl [more.jsonl ...]
    .venv/bin/python eval/summarise.py eval/runs/baselines/*.jsonl

Reads <run_id>.state.json next to each log for score and minima, and <run_id>.meta.json
(written by scripts/run_episode.sh) for token usage when available.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "mock_env"))
from sim import METRICS, CareerSim, load_config  # noqa: E402


def summarise(log: Path) -> dict:
    run_id = log.name.removesuffix(".jsonl")
    recs = [json.loads(line) for line in log.open(encoding="utf-8")]
    state_path = log.with_name(f"{run_id}.state.json")
    meta_path = log.with_name(f"{run_id}.meta.json")
    seed = recs[0]["seed"] if recs else 0
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    sim = CareerSim.__new__(CareerSim)  # score() without re-initialising files
    sim.cfg, sim.s = load_config(), json.loads(state_path.read_text(encoding="utf-8"))
    if meta.get("months"):
        sim.cfg["months"] = meta["months"]
    calls = Counter(r["tool"] for r in recs)
    invalid = sum(1 for r in recs if r["tool"] == "take_action" and not r["result"].get("ok"))
    return {
        "run_id": run_id, "seed": seed, "done": sim.s["done"], "month": sim.s["month"],
        "final": {k: round(v, 1) for k, v in sim.s["metrics"].items()},
        "min": {k: round(v, 1) for k, v in sim.s["min"].items()},
        "score": sim.score(), "tool_calls": sum(calls.values()), "calls_by_tool": dict(calls),
        "invalid_actions": invalid, "tokens": meta.get("tokens"), "wall_s": meta.get("wall_s"),
    }


def main(paths: list[str]) -> None:
    rows = [summarise(Path(p)) for p in paths if not p.endswith((".state.json", ".meta.json"))]
    for r in rows:
        print(f"== {r['run_id']} (seed {r['seed']}) {'done' if r['done'] else 'INCOMPLETE at month ' + str(r['month'])}")
        print("   metric        " + " ".join(f"{k[:6]:>7s}" for k in METRICS))
        print("   final         " + " ".join(f"{r['final'][k]:7.1f}" for k in METRICS))
        print("   min           " + " ".join(f"{r['min'][k]:7.1f}" for k in METRICS))
        s = r["score"]
        print(f"   score {s['score']:.2f} (weighted final {s['weighted_final']}, floor penalty "
              f"{s['floor_penalty']}, zero penalty {s['zero_penalty']})")
        print(f"   tool calls {r['tool_calls']} {r['calls_by_tool']} invalid actions {r['invalid_actions']}")
        print(f"   tokens {r['tokens'] if r['tokens'] is not None else 'n/a'}"
              + (f" | wall {r['wall_s']:.0f}s" if r["wall_s"] else ""))
    if len(rows) > 1:
        done = [r for r in rows if r["done"]]
        if done:
            mean = sum(r["score"]["score"] for r in done) / len(done)
            print(f"\nmean score over {len(done)} finished runs: {mean:.2f}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
