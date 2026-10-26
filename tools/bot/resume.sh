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
for exp in exp2; do                               # stop a running exp2 supervisor too
  P2="$REPO/tools/bot/runs/$exp/supervisor.pid"
  if [[ -f "$P2" ]] && grep -q experiments "/proc/$(cat "$P2")/cmdline" 2>/dev/null; then kill "$(cat "$P2")" || true; fi
done
mkdir -p "$REPO/tools/bot/runs/exp2"
# exp1 (policy comparison), then exp2 (robustness check with keyword story choices), one after the other.
RUN="uv run python $REPO/tools/bot/experiments.py --workers 36 --exp exp1 >> $REPO/tools/bot/runs/exp1/runner.log 2>&1;
     uv run python $REPO/tools/bot/experiments.py --workers 36 --exp exp2 >> $REPO/tools/bot/runs/exp2/runner.log 2>&1;
     python3 $REPO/tools/bot/checkpoint.py >> $REPO/tools/bot/runs/exp1/runner.log 2>&1"
if [[ "${1:-}" == "--fg" ]]; then
  bash -c "$RUN"
else
  setsid nohup bash -c "$RUN" < /dev/null > /dev/null 2>&1 &
  echo "experiments running in the background; logs: tools/bot/runs/exp1/runner.log, tools/bot/runs/exp2/runner.log"
fi
