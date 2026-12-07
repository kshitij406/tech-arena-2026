"""Abort a live paid run that breaks the token, cost or loop limits (see docs/dev-log.md).

    python3 tools/run_watchdog.py --outputs DIR --since EPOCH --jiuwen-log FILE --pid PLAY_PID --reason-file FILE

Polls every 60 s until PLAY_PID exits. On a tripped rule it writes the reason to
--reason-file, stops the runner (`career_sim_runner play`) and exits 3. Reads only our
own run outputs and the JiuwenSwarm stdout log (per-call `llm_usage` lines).
"""

import argparse
import json
import os
import re
import signal
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_run import GRADE_RE, node_of, phase_of, result_json  # noqa: E402

CODES = {"Network maintenance": "NM", "Prepare report materials": "PR", "Health recovery": "HR",
         "Mental recovery": "MR", "Skill learning": "SL", "Defuse legacy risk": "DF"}

PRICE_IN, PRICE_OUT = 0.05e-6, 0.45e-6
MAX_TOKENS_PER_MONTH = 2.0e6
MAX_COST_USD = 5.0
# loop rules (Kshitij, 28 Oct): v5.4-C was cut at M34 by 3 observes in 22 s; only real loops count now
MAX_OBS_RUN = 8
NO_ACTION_MINUTES = 20  # Kshitij 30 Oct: v8-A was cut by one hung model call (12 min); 20 lets a slow call recover
USAGE_RE = re.compile(r"'input_tokens': (\d+), 'output_tokens': (\d+)")


def alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def run_folder(outputs: Path, since: float) -> Path | None:
    folders = [p for p in outputs.glob("*/*/") if p.stat().st_mtime >= since]
    return max(folders, key=lambda p: p.stat().st_mtime) if folders else None


def usage(log: Path) -> tuple[list[int], list[int]]:
    ins, outs = [], []
    if log.is_file():
        for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
            if "type='llm_usage'" in line:  # per call; the turn-end summary line is cumulative
                m = USAGE_RE.search(line)
                if m:
                    ins.append(int(m[1])); outs.append(int(m[2]))
    return ins, outs


def behaviour(folder: Path) -> dict:
    s = {"month": 0, "new_game": 0, "actions": 0, "errors": 0, "err_run": 0, "max_err_run": 0,
         "obs_run": 0, "max_obs_run": 0, "turn_ends_before_12": 0, "grades": [], "first_ts": None, "last_action_ts": None,
         "quarters": {}}  # month -> planner calls, printed ENERGY codes, Energy bought, main action taken
    prev, last_obs, pending = None, None, {}
    for path in folder.glob("events-*.jsonl"):
        for line in path.read_text(encoding="utf-8").splitlines():
            rec = json.loads(line)
            if "delta_kind" in (rec.get("payload") or {}):
                continue
            kind = rec.get("kind")
            ts = datetime.fromisoformat(rec["ts"]).timestamp() if rec.get("ts") else None
            if s["first_ts"] is None:
                s["first_ts"] = ts
            if kind == "frame_final" and prev != "frame_final" and s["month"] < 12:
                s["turn_ends_before_12"] += 1
            prev = kind
            node = node_of(rec)
            if kind == "tool_call":
                name = str((node.get("tool_call") or {}).get("name", ""))
                if name.endswith("new_game"):
                    s["new_game"] += 1
                if name.endswith("take_action"):
                    s["actions"] += 1
                    s["last_action_ts"] = ts or s["last_action_ts"]
                    if last_obs is not None and phase_of(last_obs) in ("energy", "main"):
                        q = s["quarters"].setdefault(last_obs["current_state"]["time"]["current_month"],
                                                     {"planner": 0, "printed": None, "bought": [], "main": False})
                        args = str((node.get("tool_call") or {}).get("arguments", ""))
                        m = re.search(r'"choice"\s*:\s*(\d+)', args)
                        ch = {c.get("choice"): c for c in last_obs.get("choices", [])}.get(int(m[1]) if m else None, {})
                        if phase_of(last_obs) == "energy":
                            q["bought"].append(CODES.get(ch.get("action", ""), ch.get("action", "?")))
                        else:
                            q["main"] = True
                elif "plan_quarter.py" in str((node.get("tool_call") or {}).get("arguments", "")):
                    month = (((last_obs or {}).get("current_state") or {}).get("time") or {}).get("current_month", 0)
                    s["quarters"].setdefault(month, {"planner": 0, "printed": None, "bought": [], "main": False})["planner"] += 1
                    pending[str((node.get("tool_call") or {}).get("tool_call_id", ""))] = month
            elif kind == "tool_result":
                name = str(node.get("tool_name", ""))
                call_id = str(node.get("tool_call_id", ""))
                if call_id in pending:  # planner output: keep the printed ENERGY codes (or the error)
                    text = str(node.get("result", ""))
                    q = s["quarters"][pending.pop(call_id)]
                    e = re.search(r"ENERGY=([A-Z,]*)", text)
                    q["printed"] = "ERROR" if "ERROR=" in text or not e else e.group(1)
                    continue
                data = result_json(node)
                if name.endswith("observe"):
                    if data:
                        last_obs = data
                    s["obs_run"] += 1
                    s["max_obs_run"] = max(s["max_obs_run"], s["obs_run"])
                    if data:
                        s["month"] = ((data.get("current_state") or {}).get("time") or {}).get("current_month") or s["month"]
                        s["grades"] += [(s["month"], g) for g in GRADE_RE.findall(str(data.get("events") or ""))]
                elif name.endswith("take_action"):
                    s["obs_run"] = 0
                    if data and data.get("success") is False and not str(data.get("error", "")).startswith("GAME OVER"):
                        s["errors"] += 1; s["err_run"] += 1
                        s["max_err_run"] = max(s["max_err_run"], s["err_run"])
                    else:
                        s["err_run"] = 0
    return s


def planner_problem(b: dict, months: list[int]) -> str | None:
    """Scripts runs: at each listed quarter end, one planner call and the Energy bought as printed."""
    for m in months:
        q = b["quarters"].get(m)
        if b["month"] <= m and not (q and q["main"]):
            continue  # that quarter end is not finished yet
        if not q or q["planner"] != 1:
            return f"M{m} quarter end: {q['planner'] if q else 0} planner calls (expected 1)"
        if q["printed"] in (None, "ERROR"):
            return f"M{m} quarter end: planner printed no ENERGY line ({q['printed']})"
        printed = [c for c in q["printed"].split(",") if c]
        if q["bought"] != printed:
            return f"M{m} quarter end: bought {','.join(q['bought']) or 'nothing'}, planner printed {q['printed']}"
    return None


def check(folder: Path, log: Path, slope_strikes: list[int], planner_months: list[int] | None = None,
          stop_after_review: bool = False, now: float | None = None) -> str | None:
    b = behaviour(folder)
    if stop_after_review and b["grades"]:
        return f"stop after review: first grade {b['grades'][0][1]} at M{b['grades'][0][0]}"
    if planner_months:
        problem = planner_problem(b, planner_months)
        if problem:
            return problem
    ins, outs = usage(log)
    n, month = len(ins), max(b["month"], 1)
    if b["new_game"] > 1:
        return f"new_game called {b['new_game']} times"
    if b["max_err_run"] >= 5:
        return "5 take_action errors in a row"
    if b["actions"] >= 20 and b["errors"] > 0.1 * b["actions"]:
        return f"take_action errors {b['errors']} of {b['actions']}"
    if b["max_obs_run"] >= MAX_OBS_RUN:
        return f"{b['max_obs_run']} consecutive observe calls"
    since = b["last_action_ts"] or b["first_ts"]
    if since is not None and (now if now is not None else time.time()) - since > NO_ACTION_MINUTES * 60:
        return f"no action for {NO_ACTION_MINUTES} minutes"
    if b["turn_ends_before_12"] > 3:
        return f"{b['turn_ends_before_12']} turn ends before month 12"
    if b["actions"] >= 20 and n / b["actions"] > 3:
        return f"{n / b['actions']:.1f} model calls per decision"
    if n >= 21:
        w = ins[-21:]
        # highest of the first and last 5 calls (centres 16 calls apart): side calls with a shorter
        # context (v6-A calls 84-87, 82k among 130k) no longer swing the slope (v6-A was cut at M12 by a false 4.47M)
        slope = (max(w[-5:]) - max(w[:5])) / 16
        slope_strikes[0] = slope_strikes[0] + 1 if slope > 2000 else 0
        if slope_strikes[0] >= 3:
            return f"input growth {slope:.0f} tokens per call, sustained"
        if month >= 12:  # earlier projections are inflated by setup calls and quarter-end bursts (v4.2-C was cut at M6 by a false 2.05M)
            # growth over the whole run so far, not the 21-call window: one-off steps such as a Skill load
            # (+22k, v6-A2 cut at M12 by a false USD 5.78) no longer read as the rate for the rest of the run
            top = max(ins[-5:])  # the main context, not a shorter side call
            run_slope = (top - ins[0]) / (n - 3)
            left = max(int(n / month * (48 - month)), 0)
            proj_in = sum(ins) + left * top + run_slope * left * (left + 1) / 2
            proj_out = sum(outs) + left * sum(outs) / n
            if (proj_in + proj_out) / 48 > MAX_TOKENS_PER_MONTH:
                return f"projected {(proj_in + proj_out) / 48 / 1e6:.2f}M tokens per month"
            if proj_in * PRICE_IN + proj_out * PRICE_OUT > MAX_COST_USD:
                return f"projected cost USD {proj_in * PRICE_IN + proj_out * PRICE_OUT:.2f} at list price"
    print(f"{time.strftime('%H:%M:%S')} M{b['month']} calls={n} last_in={ins[-1] if ins else 0} "
          f"total={sum(ins) + sum(outs):,} actions={b['actions']} errors={b['errors']}", flush=True)
    return None


def stop_runner() -> None:
    out = subprocess.run(["pgrep", "-f", "-x", r".*python[0-9.]* -m career_sim_runner play .*"], capture_output=True, text=True).stdout
    for pid in out.split():
        try:
            os.kill(int(pid), signal.SIGTERM)  # the runner ignores SIGINT (seen when stopping v4.4-B)
        except OSError:
            pass


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outputs", type=Path, required=True)
    ap.add_argument("--since", type=float, required=True)
    ap.add_argument("--jiuwen-log", type=Path, required=True)
    ap.add_argument("--pid", type=int, required=True)
    ap.add_argument("--reason-file", type=Path, required=True)
    ap.add_argument("--stall-minutes", type=float, default=10)
    ap.add_argument("--max-tokens-per-month", type=float, default=2.0e6, help="projection abort limit (v6 runs: 2.5e6)")
    ap.add_argument("--max-cost-usd", type=float, default=None,
                    help="projected list-price cost abort limit; default 6.50 when --max-tokens-per-month is 2.5e6 (v6 runs), else 5")
    ap.add_argument("--stop-after-review", action="store_true", help="short runs: stop once the events show the first review grade")
    ap.add_argument("--planner-check", default="", help="quarter-end months to check for scripts runs, e.g. 3,6,12")
    a = ap.parse_args()
    global MAX_TOKENS_PER_MONTH, MAX_COST_USD
    MAX_TOKENS_PER_MONTH = a.max_tokens_per_month
    # the v6 default lives here too: the queue running since 12:23 on 28 Oct parsed its loop before
    # --max-cost-usd existed, so its v6-C call passes only --max-tokens-per-month 2.5e6 (Kshitij, 28 Oct)
    MAX_COST_USD = a.max_cost_usd if a.max_cost_usd is not None else (6.5 if a.max_tokens_per_month >= 2.5e6 else 5.0)
    strikes, last_calls, last_change = [0], -1, time.time()
    while alive(a.pid):
        time.sleep(60)
        folder = run_folder(a.outputs, a.since)
        if folder is None:
            continue
        calls = len(usage(a.jiuwen_log)[0])
        if calls != last_calls:
            last_calls, last_change = calls, time.time()
        reason = check(folder, a.jiuwen_log, strikes, [int(x) for x in a.planner_check.split(",") if x],
                       a.stop_after_review)
        if reason is None and time.time() - last_change > a.stall_minutes * 60:
            reason = f"no model call for {a.stall_minutes:.0f} minutes"
        if reason:
            a.reason_file.write_text(reason + "\n")
            print(f"ABORT: {reason}", flush=True)
            stop_runner()
            sys.exit(3)


if __name__ == "__main__":
    main()
