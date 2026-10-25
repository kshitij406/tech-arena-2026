"""Run one mock episode through JiuwenSwarm and save logs. PRACTICE HARNESS ONLY.

Writes, under eval/runs/:
  <run_id>.jsonl          every mock tool call (by mock_env/server.py)
  <run_id>.state.json     final sim state
  <run_id>.jiuwen.jsonl   JiuwenSwarm machine-protocol output, all invocations
  <run_id>.meta.json      seed, profile, model, tokens, wall time, invocations, status

If the agent ends its turn before the episode is done, the same session is continued
with a short nudge, up to --max-continues times.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "eval" / "runs"
NUDGE = ("The simulation is not finished yet (currently month {month} of {months}). "
         "Continue from the current month and keep going until it is finished.")


def env_value(name: str) -> str:
    """Last value of NAME in .env, as scripts/jw.sh reads it."""
    val = ""
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if line.startswith(f"{name}="):
            val = line.split("=", 1)[1].strip().strip('"').strip("'")
    return val


def sim_state(run_id: str) -> dict:
    p = RUNS / f"{run_id}.state.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def invoke(text: str, session_id: str | None, timeout: float, out_path: Path) -> dict:
    req = json.loads(subprocess.check_output(
        [sys.executable, str(ROOT / "scripts/make_request.py"), "--input", text, "--mcp", "mock",
         "--timeout", str(timeout)], text=True))
    if session_id:
        req["session_id"] = session_id
        req.pop("mode", None)  # inherited from the session
    env = dict(os.environ, JW_MCP_OVERRIDE="mock")
    proc = subprocess.run([str(ROOT / "scripts/jw.sh"), "jiuwenswarm-process", "--run-json", "-"],
                          input=json.dumps(req), capture_output=True, text=True, env=env,
                          timeout=timeout + 120)
    with out_path.open("a", encoding="utf-8") as f:
        f.write(proc.stdout)
    result = {}
    for line in proc.stdout.splitlines():
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get("type") == "result":
            result = rec
    if not result:
        result = {"status": "no_result", "exit_code": proc.returncode, "stderr": proc.stderr[-2000:]}
    return result


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--months", type=int, default=None, help="shorter episode for smoke runs")
    ap.add_argument("--run-id", default=None)
    ap.add_argument("--timeout", type=float, default=4 * 3600, help="seconds per JiuwenSwarm invocation")
    ap.add_argument("--max-continues", type=int, default=5)
    a = ap.parse_args()

    profile = os.getenv("JW_PROFILE_OVERRIDE") or env_value("JW_PROFILE") or "default"
    model = env_value("MODEL_NAME")
    run_id = a.run_id or f"{time.strftime('%Y%m%d-%H%M%S')}-{profile}-seed{a.seed}"
    RUNS.mkdir(parents=True, exist_ok=True)
    for suffix in (".jsonl", ".state.json", ".jiuwen.jsonl", ".meta.json"):
        (RUNS / f"{run_id}{suffix}").unlink(missing_ok=True)
    current = {"seed": a.seed, "run_id": run_id, "log_dir": str(RUNS)}
    if a.months:
        current["months"] = a.months
    (RUNS / ".current_episode.json").write_text(json.dumps(current), encoding="utf-8")

    months = a.months or 48
    meta = {"run_id": run_id, "seed": a.seed, "months": a.months, "profile": profile, "model": model,
            "skill_version": "", "invocations": [], "tokens": {"input": 0, "output": 0, "total": 0}}
    skill = ROOT / "skills/career-survival/SKILL.md"
    for line in skill.read_text(encoding="utf-8").splitlines():
        if line.startswith("version:"):
            meta["skill_version"] = line.split(":", 1)[1].strip()
    start, session_id = time.time(), None
    text = (ROOT / "eval/prompts/mock_episode.txt").read_text(encoding="utf-8")
    if a.months:
        text = text.replace("48-month", f"{a.months}-month")
    for i in range(a.max_continues + 1):
        t0 = time.time()
        res = invoke(text, session_id, a.timeout, RUNS / f"{run_id}.jiuwen.jsonl")
        usage = res.get("usage") or {}
        meta["invocations"].append({"status": res.get("status"), "exit_code": res.get("exit_code"),
                                    "wall_s": round(time.time() - t0, 1), "usage": usage,
                                    "error": res.get("error") or res.get("stderr")})
        for k in ("input", "output", "total"):
            meta["tokens"][k] += int(usage.get(f"{k}_tokens") or 0)
        session_id = res.get("session_id") or session_id
        st = sim_state(run_id)
        print(f"[{run_id}] invocation {i}: {res.get('status')} month {st.get('month')} done {st.get('done')}",
              flush=True)
        if st.get("done") or not session_id:
            break
        text = NUDGE.format(month=st.get("month"), months=months)
    meta["session_id"] = session_id
    meta["wall_s"] = round(time.time() - start, 1)
    meta["done"] = bool(sim_state(run_id).get("done"))
    (RUNS / f"{run_id}.meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"[{run_id}] finished: done={meta['done']} wall={meta['wall_s']}s tokens={meta['tokens']}")
    log = RUNS / f"{run_id}.jsonl"
    if log.exists():
        subprocess.run([sys.executable, str(ROOT / "eval/summarise.py"), str(log)])


if __name__ == "__main__":
    main()
