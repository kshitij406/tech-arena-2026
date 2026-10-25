"""Scripted policies against the mock sim, no model. For calibrating the sim and as
reference scores for the agent. PRACTICE HARNESS ONLY.

    .venv/bin/python mock_env/baselines.py --seeds 1 2 3
"""
from __future__ import annotations

import argparse
import random
from pathlib import Path

from sim import CareerSim, load_config

ROOT = Path(__file__).resolve().parent.parent


def p_random(sim: CareerSim, rng: random.Random) -> str:
    return rng.choice(sorted(sim.available_actions()))


def p_grind(sim: CareerSim, rng: random.Random) -> str:
    acts = sim.available_actions()
    return "overtime" if "overtime" in acts else "rest"


def p_balanced(sim: CareerSim, rng: random.Random) -> str:
    """Fix the lowest metric; otherwise invest in skills and relationships."""
    acts = sim.available_actions()
    m = sim.s["metrics"]
    fix = {"health": "rest", "relationships": "family_time", "dignity": "set_boundaries",
           "skills": "training_course", "productivity": "overtime", "wealth": "overtime"}
    for extra in ("accept_promotion", "job_search"):
        if extra in acts and m["health"] > 45:
            return extra
    if sim.s["event"] and sim.s["event"]["type"] == "toxic_manager" and "set_boundaries" in acts:
        return "set_boundaries"
    lowest = min(m, key=m.get)
    if m[lowest] < 50 and fix[lowest] in acts:
        if not (fix[lowest] == "training_course" and m["wealth"] < 30):
            return fix[lowest]
    if "negotiate_raise" in acts and m["productivity"] + m["skills"] > 120:
        return "negotiate_raise"
    for a in ("training_course", "networking", "mentor_junior", "family_time", "rest"):
        if a in acts and not (a == "training_course" and m["wealth"] < 35):
            return a
    return sorted(acts)[0]


POLICIES = {"random": p_random, "grind": p_grind, "balanced": p_balanced}


def run(policy: str, seed: int, log_dir: Path) -> dict:
    run_id = f"baseline-{policy}-seed{seed}"
    for suffix in (".jsonl", ".state.json"):
        (log_dir / f"{run_id}{suffix}").unlink(missing_ok=True)
    sim = CareerSim(load_config(), seed, run_id, log_dir)
    rng = random.Random(seed)
    while not sim.s["done"]:
        sim.tool_get_status()
        while sim.s["actions_left"] > 0:
            sim.tool_take_action(POLICIES[policy](sim, rng))
        sim.tool_end_month()
    return sim.score()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3])
    ap.add_argument("--policies", nargs="+", default=list(POLICIES))
    ap.add_argument("--log-dir", default=str(ROOT / "eval" / "runs" / "baselines"))
    a = ap.parse_args()
    log_dir = Path(a.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    for p in a.policies:
        scores = [run(p, s, log_dir) for s in a.seeds]
        mean = sum(x["score"] for x in scores) / len(scores)
        print(f"{p:9s} mean {mean:7.2f} | " + "  ".join(f"s{s}:{x['score']:.1f}" for s, x in zip(a.seeds, scores)))
