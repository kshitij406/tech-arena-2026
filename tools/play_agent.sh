#!/usr/bin/env bash
# One agent run with the competition setup (PAID: uses the API key), then log and analyse it.
# Needs `make start-jiuwen` running in another terminal. See RUN_PLAN.md.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO/vendor/techarena-career-sim"
make play || true
OUT="$(ls -dt .career_sim_runner/career_emu/outputs/*/*/ | head -1)"
python3 "$REPO/tools/gamelog/gamelog.py" ingest-run "$OUT"
python3 "$REPO/tools/analyze_run.py" "$OUT" | tee "$OUT/analysis.txt"
