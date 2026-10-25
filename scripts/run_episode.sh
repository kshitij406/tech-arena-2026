#!/usr/bin/env bash
# Run one mock episode through JiuwenSwarm and save logs to eval/runs/. PRACTICE HARNESS ONLY.
# Usage: scripts/run_episode.sh [--seed N] [--months M] [--run-id ID] [--timeout S] [--max-continues K]
# Profile: JW_PROFILE in .env, or JW_PROFILE_OVERRIDE=default scripts/run_episode.sh ...
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
exec "$ROOT/.venv/bin/python" "$ROOT/eval/run_episode.py" "$@"
