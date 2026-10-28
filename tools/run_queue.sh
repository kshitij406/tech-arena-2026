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
# Spend guards (runner-reported cost; Kshitij, 28 Oct):
# - session cap: all spend dated 28 Oct stays within USD 8;
# - reserve: total spend ever stays within USD 30 (reserve released for Round 2 and final runs; at least USD 5 of the key stays unspent);
# - time: no new run starts at or after 17:30 UK (GMT) on 28 Oct.
# Run 1 (26 Oct, USD 0.86) ran outside the queue.
SESSION_DAYS="2026-10-28"
SESSION_CAP_USD=8
TOTAL_CAP_USD=30
NO_START_AFTER="2026-10-28T17:30:00Z"
# spend the queue's own lines record as 0: run 1 (outside the queue) and the aborted v6-A, v6-B (no score
# report, so no runner cost; list-price upper bounds from the jiuwen logs, USD 0.52 and 0.37; v6-A2 0.35)
OUTSIDE_SPEND="2026-10-26:0.86,2026-10-28:4.49"   # 28 Oct: v6-A, v6-B, v6-A2 (1.24) + v5.4-C aborted at M34 (2.21), list-price upper bounds; + v5.4-D manual run (1.04, runner-reported)
# run_id version commit [flags, comma-separated: planner = also check the planner call and the Energy bought
# at M3, M6, M12; gate = start only if gate_open; tpm2.5 = token projection limit 2.5M per month, not 2.0M,
# and projected cost limit USD 6.50 at list price, not 5 (v6 only, Kshitij 28 Oct)]
QUEUE=(
  "v4.2-A v4.2 04d24c1"
  "v4.3-A v4.3 e334fa0"
  "v4.2-B v4.2 04d24c1"
  "v4.4-A v4.4 71ba042"
  "v4.1-C v4.1 e0e89bf"
  "v4.7-A v4.7 ee91fe1"
  "v4.1-D v4.1 e0e89bf"
  "v4.7-B v4.7 ee91fe1"
  "v4.7-C v4.7 ee91fe1"
  "v4.2-C v4.2 04d24c1"
  "v4.1-E v4.1 e0e89bf"
  "v4.2-D v4.2 04d24c1"
  "v4.2-E v4.2 04d24c1"   # replaces v4.2-C (false projection abort at M6); dropped after the v4.1 freeze
  "scripts-v5-A scripts-v5 3fa811a planner"   # platform test: does DeepSeek call the planner and follow it
  "v5.2-A v5.2 bb42736"   # Round 2 candidate, frozen v5.2; 1 run approved by Kshitij 27 Oct
  "v5.4-A v5.4 15f8be2"   # Round 2 candidate, frozen v5.4 (branch round2-v53); 1 run approved by Kshitij 27 Oct
  "v6-A v6 a6a96b3"   # tag v6.2-candidate; approved by Kshitij 28 Oct; false abort at M12 (watchdog slope bug)
  "v6-B v6 a6a96b3"   # aborted at M12, projected 2.19M under the 2.0M limit
  "v6-A2 v6 a6a96b3 tpm2.5"   # v6-A rerun; v6 context grows ~35% faster per call (note fields), limit 2.5M for v6 only
  "v5.4-B v5.4 15f8be2"   # Kshitij 28 Oct: no gate
  "v6-C v6 a6a96b3 tpm2.5,gate"   # only if v5.4-B ended before GATE_BY
  "v5.4-C v5.4 15f8be2"   # Kshitij 28 Oct ~15:20: third v5.4 run (Round 2 final, tag round2-final); default limits 2.0M, USD 5
)
GATE_BY="2026-10-28T15:30:00Z"
mkdir -p "$LOGDIR"
exec 9>"$LOGDIR/run_queue.lock"
flock -n 9 || { echo "$(date -u +%FT%TZ) another run_queue.sh is running; exiting"; exit 1; }

log() { echo "$(date -u +%FT%TZ) $*"; }

over_budget() {  # prints the reason and returns true if the next run must not start
  python3 - "$RESULTS" "$SESSION_DAYS" "$SESSION_CAP_USD" "$TOTAL_CAP_USD" "$NO_START_AFTER" "$OUTSIDE_SPEND" <<'EOF'
import json, sys, time
results, days, session_cap, total_cap, no_start_after, outside = sys.argv[1:7]
days = days.split(",")
try:
    lines = [json.loads(l) for l in open(results) if l.strip()]
except OSError:
    lines = []
runs = [r for r in lines if not r.get("placeholder") and not r.get("queue_handover")]
costs = [r.get("cost_usd") or 0 for r in runs]
outside = [(d, float(a)) for d, _, a in (x.partition(":") for x in outside.split(","))]
total = sum(costs) + sum(a for _, a in outside)
session = sum(r.get("cost_usd") or 0 for r in runs if str(r.get("ended", ""))[:10] in days) + sum(a for d, a in outside if d in days)
est = max(costs + [2.5])
now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
print(f"session spend USD {session:.2f} of {float(session_cap):.2f}; total USD {total:.2f} of {float(total_cap):.2f}; next run estimate USD {est:.2f}", file=sys.stderr)
if now >= no_start_after:
    print(f"time stop: no new run after {no_start_after}"); sys.exit(0)
if session + est > float(session_cap):
    print(f"session cap: USD {session:.2f} + {est:.2f} would pass USD {float(session_cap):.2f}"); sys.exit(0)
if total + est > float(total_cap):
    print(f"reserve: USD {total:.2f} + {est:.2f} would pass USD {float(total_cap):.2f} (USD 28 kept)"); sys.exit(0)
sys.exit(1)
EOF
}

gate_open() {  # v6-C: v5.4-B ended (any status) before GATE_BY
  python3 - "$RESULTS" "$GATE_BY" <<'EOF'
import json, sys
try:
    lines = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
except OSError:
    lines = []
last = {r["run_id"]: r for r in lines if not r.get("placeholder") and r.get("run_id")}
b = last.get("v5.4-B")
ok = b is not None and b.get("ended", "9") < sys.argv[2]
sys.exit(0 if ok else 1)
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
  read -r id ver commit extra <<<"$entry"
  if finished "$id"; then
    log "$id: already done or aborted in results, skipping"
    continue
  fi
  if [[ ",$extra," == *,gate,* ]]; then
    gate_open || { log "$id: gate closed (needs v5.4-B ended before $GATE_BY); not started"; continue; }
  fi
  tpm=2.0e6; cost=5; [[ ",$extra," == *,tpm2.5,* ]] && { tpm=2.5e6; cost=6.5; }
  if reason="$(over_budget)"; then
    skipped=""
    for e in "${QUEUE[@]}"; do read -r sid _ _ <<<"$e"; finished "$sid" || skipped="$skipped $sid"; done
    log "stopping before $id: $reason. Planned runs not started:$skipped"
    break
  fi
  started="$(date -u +%FT%TZ)"
  dir="$WT/$ver-$commit"
  [[ -d "$dir" ]] || git -C "$REPO" worktree add --detach "$dir" "$commit" >/dev/null 2>&1
  if [[ "$(git -C "$dir" rev-parse --short=7 HEAD 2>/dev/null)" != "$commit" ]]; then
    log "$id: worktree $dir is not at $commit"; record "$id" "$ver" "$commit" "$started" error "worktree not at commit" ""; continue
  fi
  ln -sfn "$dir/solution" "$VENDOR/solution"
  # the runner's own pre-play check (no video needed); the CLI validate stops at the missing video first
  fails="$(cd "$VENDOR" && uv run python -c 'from pathlib import Path; from career_sim_runner.validate import validate_submission as v; r = v(Path("solution"), require_presentation=False); print("; ".join(f"{c.name}: {c.detail}" for c in r.checks if not c.ok))' 2>&1)"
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
    --pid "$play_pid" --reason-file "$reason_file" --max-tokens-per-month "$tpm" --max-cost-usd "$cost" \
    $([[ ",$extra," == *,planner,* ]] && echo --planner-check 3,6,12) >>"$LOGDIR/$id-watchdog.log" 2>&1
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
