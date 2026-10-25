"""Mock career simulation as an MCP server (stdio). PRACTICE HARNESS ONLY.

Episode settings come from, in order: env vars MOCK_SEED / MOCK_RUN_ID / MOCK_LOG_DIR / MOCK_MONTHS,
then eval/runs/.current_episode.json (written by scripts/run_episode.sh), then defaults.

    python mock_env/server.py            # stdio, for JiuwenSwarm
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp.server.fastmcp import FastMCP  # noqa: E402

from sim import CareerSim, load_config  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "eval" / "runs"


def episode_settings() -> tuple[int, str, Path, int | None]:
    current = {}
    f = RUNS / ".current_episode.json"
    if f.exists():
        current = json.loads(f.read_text(encoding="utf-8"))
    seed = int(os.getenv("MOCK_SEED") or current.get("seed", 1))
    run_id = os.getenv("MOCK_RUN_ID") or current.get("run_id", f"adhoc-seed{seed}")
    log_dir = Path(os.getenv("MOCK_LOG_DIR") or current.get("log_dir", RUNS))
    months = os.getenv("MOCK_MONTHS") or current.get("months")
    return seed, run_id, log_dir, int(months) if months else None


seed, run_id, log_dir, months = episode_settings()
cfg = load_config()
if months:
    cfg["months"] = months  # shorter episodes for smoke runs
sim = CareerSim(cfg, seed, run_id, log_dir)
mcp = FastMCP("career-sim")


@mcp.tool()
def get_status() -> dict:
    """Career simulation: current month (1-48), the six metrics (health, dignity, skills,
    relationships, productivity, wealth; 0-100), action points left this month, metrics below
    the danger floor, and any active workplace event. Call at the start of every month."""
    return sim.tool_get_status()


@mcp.tool()
def list_actions() -> dict:
    """Career simulation: actions available this month, with description and typical effect
    directions (+/- per metric). Availability changes with events."""
    return sim.tool_list_actions()


@mcp.tool()
def take_action(action_id: str) -> dict:
    """Career simulation: take one action by id (from list_actions). Uses one action point.
    Returns the metric changes and new metrics."""
    return sim.tool_take_action(action_id)


@mcp.tool()
def end_month() -> dict:
    """Career simulation: finish the current month. Applies monthly drift and event effects,
    may start a new event, and moves to the next month. After month 48 the episode ends and
    the final score is returned."""
    return sim.tool_end_month()


if __name__ == "__main__":
    mcp.run("stdio")
