#!/usr/bin/env bash
# One agent run with the competition setup (PAID: uses the API key), then log and analyse it.
# Needs `make start-jiuwen` running in another terminal. Each run is paid: it uses the competition API key.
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
# Skill evolution can only write to the instance copy (make play reinstalls it from solution/ each run;
# docs/discovery.md section 3). Report any difference so run analysis sees it; solution/ itself is never touched.
INST_SKILLS="$HOME/.jiuwenswarm-instances/career_emu/agent/workspace/skills"
# The runner plays ./solution, a symlink to the Skills under test (the repo solution/ or a variant worktree).
SOL="$(readlink -f solution)"
if [[ "${1:-}" != "--dry-run" && -d "$INST_SKILLS" ]]; then
  for d in "$SOL"/skills/*/; do
    n="$(basename "$d")"
    diff -rq "$d" "$INST_SKILLS/$n" >/dev/null 2>&1 || { echo "WARNING: instance copy of Skill '$n' differs from $SOL/ (skill evolution?):" >&2; diff -r "$d" "$INST_SKILLS/$n" | head -40 >&2; }
  done
  ls "$INST_SKILLS" | grep -vxF -f <(ls "$SOL/skills"; echo skills_state.json) | sed 's/^/WARNING: extra item in instance skills: /' >&2 || true
fi
python3 "$REPO/tools/gamelog/gamelog.py" ingest-run "$OUT" || echo "warning: game log ingest failed; analysis continues" >&2
python3 "$REPO/tools/analyze_run.py" "$OUT" | tee "$OUT/analysis.txt"
