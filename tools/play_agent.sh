#!/usr/bin/env bash
# One agent run with the competition setup (PAID: uses the API key), then log and analyse it.
# Needs `make start-jiuwen` running in another terminal. See RUN_PLAN.md.
#
#   tools/play_agent.sh                    # paid run
#   tools/play_agent.sh --dry-run FOLDER   # no model: log and analyse an existing run folder
#                                          # (set GAMELOG_ROOT / CAREER_RUNNER_DIR to keep test records apart)
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO/vendor/techarena-career-sim"
OUTPUTS=.career_sim_runner/career_emu/outputs

if [[ "${1:-}" == "--dry-run" ]]; then
  OUT="${2:?usage: play_agent.sh --dry-run RUN_FOLDER}"
else
  BEFORE="$(ls -dt "$OUTPUTS"/*/*/ 2>/dev/null | head -1 || true)"
  make play || echo "make play exited with $? (analysing whatever the run left)"
  OUT="$(ls -dt "$OUTPUTS"/*/*/ 2>/dev/null | head -1 || true)"
  if [[ -z "$OUT" || "$OUT" == "$BEFORE" ]]; then
    echo "No new run folder in $OUTPUTS: the run did not start. Nothing analysed." >&2
    exit 1
  fi
fi
[[ -f "$OUT/score_report.json" ]] || echo "warning: no score_report.json in $OUT (run cut short?)" >&2
python3 "$REPO/tools/gamelog/gamelog.py" ingest-run "$OUT" || echo "warning: game log ingest failed; analysis continues" >&2
python3 "$REPO/tools/analyze_run.py" "$OUT" | tee "$OUT/analysis.txt"
