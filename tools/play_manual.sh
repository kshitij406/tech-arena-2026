#!/usr/bin/env bash
# Play the dev game by hand in the official CLI; the game is logged automatically on exit.
#   tools/play_manual.sh ["label for this game"]
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$REPO/gamelogs/raw/manual"
mkdir -p "$RAW"
cd "$REPO/vendor/techarena-career-sim"
uv run career-emulator-engine update --source distribution --split dev >/dev/null
# Own state and log folder, so manual games never mix with agent runs.
CAREER_EMULATOR_DB="$RAW/manual_state.sqlite3" CAREER_EMULATOR_LOG_DIR="$RAW" \
  uv run career-emulator-engine play || true
for log in $(ls -t "$RAW"/*.log 2>/dev/null | head -1); do
  python3 "$REPO/tools/gamelog/gamelog.py" ingest-log "$log" --source manual ${1:+--label "$1"} --force
done
