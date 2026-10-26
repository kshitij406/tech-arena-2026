"""Enforce the RUN_PLAN §3 abort rules on a live paid run. Used by tools/run_queue.sh.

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
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_run import node_of, result_json  # noqa: E402

PRICE_IN, PRICE_OUT = 0.05e-6, 0.45e-6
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
         "obs_run": 0, "max_obs_run": 0, "turn_ends_before_12": 0}
    prev = None
    for path in folder.glob("events-*.jsonl"):
        for line in path.read_text(encoding="utf-8").splitlines():
            rec = json.loads(line)
            if "delta_kind" in (rec.get("payload") or {}):
                continue
            kind = rec.get("kind")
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
            elif kind == "tool_result":
                name = str(node.get("tool_name", ""))
                data = result_json(node)
                if name.endswith("observe"):
                    s["obs_run"] += 1
                    s["max_obs_run"] = max(s["max_obs_run"], s["obs_run"])
                    if data:
                        s["month"] = ((data.get("current_state") or {}).get("time") or {}).get("current_month") or s["month"]
                elif name.endswith("take_action"):
                    s["obs_run"] = 0
                    if data and data.get("success") is False and not str(data.get("error", "")).startswith("GAME OVER"):
                        s["errors"] += 1; s["err_run"] += 1
                        s["max_err_run"] = max(s["max_err_run"], s["err_run"])
                    else:
                        s["err_run"] = 0
    return s


def check(folder: Path, log: Path, slope_strikes: list[int]) -> str | None:
    b = behaviour(folder)
    ins, outs = usage(log)
    n, month = len(ins), max(b["month"], 1)
    if b["new_game"] > 1:
        return f"new_game called {b['new_game']} times"
    if b["max_err_run"] >= 5:
        return "5 take_action errors in a row"
    if b["actions"] >= 20 and b["errors"] > 0.1 * b["actions"]:
        return f"take_action errors {b['errors']} of {b['actions']}"
    if b["max_obs_run"] >= 3:
        return f"{b['max_obs_run']} consecutive observe calls"
    if b["turn_ends_before_12"] > 3:
        return f"{b['turn_ends_before_12']} turn ends before month 12"
    if b["actions"] >= 20 and n / b["actions"] > 3:
        return f"{n / b['actions']:.1f} model calls per decision"
    if n >= 21:
        w = ins[-21:]
        slope = (w[-1] - w[0]) / 20
        slope_strikes[0] = slope_strikes[0] + 1 if slope > 2000 else 0
        if slope_strikes[0] >= 3:
            return f"input growth {slope:.0f} tokens per call, sustained"
        if month >= 12:  # earlier projections are inflated by setup calls and quarter-end bursts (v4.2-C was cut at M6 by a false 2.05M)
            left = max(int(n / month * (48 - month)), 0)
            proj_in = sum(ins) + left * ins[-1] + slope * left * (left + 1) / 2
            proj_out = sum(outs) + left * sum(outs) / n
            if (proj_in + proj_out) / 48 > 2.0e6:
                return f"projected {(proj_in + proj_out) / 48 / 1e6:.2f}M tokens per month"
            if proj_in * PRICE_IN + proj_out * PRICE_OUT > 5:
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
    a = ap.parse_args()
    strikes, last_calls, last_change = [0], -1, time.time()
    while alive(a.pid):
        time.sleep(60)
        folder = run_folder(a.outputs, a.since)
        if folder is None:
            continue
        calls = len(usage(a.jiuwen_log)[0])
        if calls != last_calls:
            last_calls, last_change = calls, time.time()
        reason = check(folder, a.jiuwen_log, strikes)
        if reason is None and time.time() - last_change > a.stall_minutes * 60:
            reason = f"no model call for {a.stall_minutes:.0f} minutes"
        if reason:
            a.reason_file.write_text(reason + "\n")
            print(f"ABORT: {reason}", flush=True)
            stop_runner()
            sys.exit(3)


if __name__ == "__main__":
    main()
