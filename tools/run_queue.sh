#!/usr/bin/env bash
# Resumable queue of paid comparison runs (PAID: uses the API key; approved plan in DEV_LOG).
# Each finished run appends one JSON line to results/run_queue.jsonl. Runs already in that file
# with status done or aborted are skipped (an error is retried; lines marked "placeholder" are ignored),
# so rerunning this script resumes the queue.
#
#   setsid nohup tools/run_queue.sh >> results/logs/run_queue.log 2>&1 < /dev/null &   # start or resume, detached
#
# Each version runs from its own detached worktree pinned to a commit, so commits to main
# during the queue cannot change the Skills under test. The runner plays ./solution in the
# vendor folder; the script points that symlink at the version under test and restores it on exit.
set -uo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
VENDOR="$REPO/vendor/techarena-career-sim"
OUTPUTS="$VENDOR/.career_sim_runner/career_emu/outputs"
WT="$(dirname "$REPO")/TechArena-variants"
RESULTS="$REPO/results/run_queue.jsonl"
LOGDIR="$REPO/results/logs"
# Daily spend cap (UTC day, runner-reported cost). Run 1 (2026-10-26, USD 0.86) ran outside the queue.
DAY_CAP_USD=10
CAP_OVERRIDE="2026-10-26:12"   # one approved extra run on 26 Oct (v4.7-A; v4.6-A never started)
OUTSIDE_SPEND="2026-10-26:0.86"
# run_id version commit
QUEUE=(
  "v4.2-A v4.2 04d24c1"
  "v4.3-A v4.3 e334fa0"
  "v4.2-B v4.2 04d24c1"
  "v4.4-A v4.4 71ba042"
  "v4.1-C v4.1 e0e89bf"
  "v4.7-A v4.7 ee91fe1"
  "v4.7-B v4.7 ee91fe1"
)
mkdir -p "$LOGDIR"
exec 9>"$LOGDIR/run_queue.lock"
flock -n 9 || { echo "$(date -u +%FT%TZ) another run_queue.sh is running; exiting"; exit 1; }

log() { echo "$(date -u +%FT%TZ) $*"; }

over_budget() {  # true if today's spend plus the costliest run so far would pass the daily cap
  python3 - "$RESULTS" "$DAY_CAP_USD" "$OUTSIDE_SPEND" "$CAP_OVERRIDE" <<'EOF'
import json, sys, time
results, cap, outside = sys.argv[1], float(sys.argv[2]), sys.argv[3]
today = time.strftime("%Y-%m-%d", time.gmtime())
oday, _, ocap = sys.argv[4].partition(":")
if oday == today:
    cap = float(ocap)
try:
    lines = [json.loads(l) for l in open(results) if l.strip()]
except OSError:
    lines = []
costs = [r.get("cost_usd") or 0 for r in lines if not r.get("placeholder")]
spent = sum(r.get("cost_usd") or 0 for r in lines if not r.get("placeholder") and str(r.get("ended", "")).startswith(today))
day, _, amount = outside.partition(":")
if day == today:
    spent += float(amount)
est = max(costs + [2.5])
print(f"spent today USD {spent:.2f}, next run estimate USD {est:.2f}, cap USD {cap:.2f}", file=sys.stderr)
sys.exit(0 if spent + est > cap else 1)
EOF
}

finished() {  # true if RUN_ID has a done or aborted line that is not a placeholder
  python3 - "$RESULTS" "$1" <<'EOF'
import json, sys
try:
    lines = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
except OSError:
    lines = []
sys.exit(0 if any(r.get("run_id") == sys.argv[2] and r.get("status") in ("done", "aborted") and not r.get("placeholder") for r in lines) else 1)
EOF
}

stop_jiuwen() {
  pkill -INT -f 'jiuwenswarm-start --name career_emu' 2>/dev/null
  pkill -f 'jiuwenswarm\.(channels|server|gateway)\.' 2>/dev/null
  for _ in $(seq 30); do pgrep -f 'jiuwenswarm\.(channels|server|gateway)\.' >/dev/null || return 0; sleep 1; done
  pkill -9 -f 'jiuwenswarm\.(channels|server|gateway)\.' 2>/dev/null
}

record() {  # record RUN_ID VERSION COMMIT STARTED STATUS REASON FOLDER
  RUN_ID="$1" VERSION="$2" COMMIT="$3" STARTED="$4" STATUS="$5" REASON="$6" FOLDER="$7" python3 - "$RESULTS" "$REPO" <<'EOF'
import json, os, subprocess, sys, time
results, repo = sys.argv[1], sys.argv[2]
e = os.environ
line = {"run_id": e["RUN_ID"], "version": e["VERSION"], "commit": e["COMMIT"], "started": e["STARTED"],
        "ended": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "status": e["STATUS"], "abort_reason": e["REASON"] or None}
if e["FOLDER"]:
    out = subprocess.run([sys.executable, f"{repo}/tools/run_metrics.py", e["FOLDER"], "--json"], capture_output=True, text=True)
    if out.returncode == 0:
        line.update(json.loads(out.stdout))
    try:
        line["session_id"] = json.load(open(os.path.join(e["FOLDER"], "score_report.json"))).get("session_id")
    except (OSError, ValueError):
        pass
with open(results, "a") as fh:
    fh.write(json.dumps(line) + "\n")
print(json.dumps({k: line.get(k) for k in ("run_id", "status", "months", "score", "tokens_per_month", "cost_usd", "abort_reason")}))
EOF
}

trap 'ln -sfn ../../solution "$VENDOR/solution"; stop_jiuwen' EXIT

for entry in "${QUEUE[@]}"; do
  read -r id ver commit <<<"$entry"
  if over_budget; then
    log "daily cap: USD $DAY_CAP_USD would be exceeded by the next run; stopping (rerun tomorrow to resume)"
    break
  fi
  if finished "$id"; then
    log "$id: already done or aborted in results, skipping"
    continue
  fi
  started="$(date -u +%FT%TZ)"
  dir="$WT/$ver-$commit"
  [[ -d "$dir" ]] || git -C "$REPO" worktree add --detach "$dir" "$commit" >/dev/null 2>&1
  if [[ "$(git -C "$dir" rev-parse --short=7 HEAD 2>/dev/null)" != "$commit" ]]; then
    log "$id: worktree $dir is not at $commit"; record "$id" "$ver" "$commit" "$started" error "worktree not at commit" ""; continue
  fi
  ln -sfn "$dir/solution" "$VENDOR/solution"
  fails="$(cd "$VENDOR" && uv run python -m career_sim_runner validate --submission solution 2>&1 | grep '^\[FAIL\]' | grep -v 'presentation.mp4')"
  if [[ -n "$fails" ]]; then
    log "$id: validate failed: $fails"; record "$id" "$ver" "$commit" "$started" error "validate: $fails" ""; continue
  fi

  stop_jiuwen
  jlog="$LOGDIR/$id-jiuwen.log"; plog="$LOGDIR/$id-play.log"; reason_file="$LOGDIR/$id-abort.txt"
  rm -f "$reason_file"
  (cd "$VENDOR" && setsid make start-jiuwen >"$jlog" 2>&1 < /dev/null &)
  up=0
  for _ in $(seq 90); do
    (cd "$VENDOR" && uv run jiuwenswarm-start --list 2>/dev/null) | grep career_emu | grep -q running && { up=1; break; }
    sleep 2
  done
  if [[ $up -ne 1 ]]; then
    log "$id: JiuwenSwarm did not start"; stop_jiuwen; record "$id" "$ver" "$commit" "$started" error "jiuwenswarm did not start" ""; continue
  fi
  sleep 10

  since="$(date +%s)"
  log "$id: playing $ver ($commit) from $dir/solution"
  "$REPO/tools/play_agent.sh" >"$plog" 2>&1 &
  play_pid=$!
  python3 "$REPO/tools/run_watchdog.py" --outputs "$OUTPUTS" --since "$since" --jiuwen-log "$jlog" \
    --pid "$play_pid" --reason-file "$reason_file" >>"$LOGDIR/$id-watchdog.log" 2>&1
  wait "$play_pid"
  stop_jiuwen

  folder="$(find "$OUTPUTS" -mindepth 2 -maxdepth 2 -type d -newermt "@$since" 2>/dev/null | sort | tail -1)"
  reason="$(cat "$reason_file" 2>/dev/null)"
  if [[ -n "$reason" ]]; then status=aborted
  elif [[ -f "$folder/score_report.json" ]]; then status=done
  else status=error; reason="no score_report.json"
  fi
  grep -E 'WARNING: (instance|extra)' "$plog" >/dev/null && reason="${reason:+$reason; }instance Skill copy changed (see $plog)"
  log "$id: $status ${reason:+($reason)}"
  record "$id" "$ver" "$commit" "$started" "$status" "$reason" "$folder"
done
log "queue finished"
