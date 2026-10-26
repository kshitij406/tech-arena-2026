#!/usr/bin/env bash
# One-command recovery for the overnight bot experiment.
# Kills orphaned bot games and bot MCP servers, resumes the remaining games
# (finished ones are skipped), and regenerates the analysis at checkpoints and at the end.
#   tools/bot/resume.sh            # detached; follow with: tail -f tools/bot/runs/exp1/runner.log
#   tools/bot/resume.sh --fg       # in the foreground
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$REPO/vendor/techarena-career-sim"
mkdir -p "$REPO/tools/bot/runs/exp1"
PIDFILE="$REPO/tools/bot/runs/exp1/supervisor.pid"
if [[ -f "$PIDFILE" ]] && grep -q experiments "/proc/$(cat "$PIDFILE")/cmdline" 2>/dev/null; then
  kill "$(cat "$PIDFILE")" || true                  # an older supervisor; its games are cleaned up below
  sleep 2
fi
uv run career-emulator-engine update --source distribution --split dev >/dev/null 2>&1
if [[ "${1:-}" == "--fg" ]]; then
  uv run python "$REPO/tools/bot/experiments.py" --workers 36
else
  setsid nohup uv run python "$REPO/tools/bot/experiments.py" --workers 36 \
    >> "$REPO/tools/bot/runs/exp1/runner.log" 2>&1 < /dev/null &
  echo "experiments running in the background (pid $!); log: tools/bot/runs/exp1/runner.log"
fi
