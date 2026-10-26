"""Resumable, crash-safe runner for the bot policy experiment (dev only).

Every game has an ID ``<policy>-<index>``. Each finished game is appended to
``tools/bot/runs/exp1/results.jsonl`` as one line, flushed and fsynced, so a
crash loses only the games in progress. On start, games that already have a
line (ok, timeout or error) are skipped, so rerunning continues where it stopped.

Each game runs as its own process group (bot.py --one + its MCP server) with a
timeout; a hung game is killed with its children and recorded as ``timeout``.

    uv run python tools/bot/experiments.py --workers 36        # from vendor/techarena-career-sim
"""

import argparse
import asyncio
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
EXP = HERE / "runs" / "exp1"
RESULTS = EXP / "results.jsonl"
PIDFILE = EXP / "supervisor.pid"
EVENTS = "learned"
KB = Path(os.environ.get("BOT_KB") or HERE / "runs" / "kb_snapshot1.json")
sys.path.insert(0, str(REPO / "tools" / "gamelog"))

# Policy -> number of games wanted. All use the same frozen story-choice table.
PLAN = {p: 100 for p in ("safe", "mentor", "skill", "push", "report", "defuse", "laylow", "adaptive",
                        "skillv1", "skill_laylow", "alt", "alt2", "skillv2", "skillv3", "skillv4", "skillv5", "skillv6")}
PLAN["greedy"] = 45
GAME_TIMEOUT_S = 1800
CHECKPOINT_EVERY_S = 1800
CHECKPOINT_EVERY_GAMES = 100


def append_result(rec: dict) -> None:
    """Append one result line and force it to disk."""
    EXP.mkdir(parents=True, exist_ok=True)
    with RESULTS.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def done_ids() -> set[str]:
    if not RESULTS.is_file():
        return set()
    ids = set()
    for line in RESULTS.read_text(encoding="utf-8").splitlines():
        try:
            ids.add(json.loads(line)["game_id"])
        except (json.JSONDecodeError, KeyError):
            continue  # a torn last line from a crash is ignored and the game reruns
    return ids


def import_legacy() -> int:
    """One-time import of games finished before this runner existed (exp1-*, exp1sNN-* folders)."""
    if RESULTS.is_file():
        return 0
    n = 0
    for policy in PLAN:
        folders = [HERE / "runs" / f"exp1-{policy}"] + sorted((HERE / "runs").glob(f"exp1s*-{policy}"))
        recs = []
        for f in folders:
            gj = f / "games.jsonl"
            if gj.is_file():
                for line in gj.read_text().splitlines():
                    try:
                        recs.append((f.name, json.loads(line)))
                    except json.JSONDecodeError:
                        pass
        for i, (src, rec) in enumerate(recs):
            rec.update(game_id=f"{policy}-{i:03d}", status="ok", imported_from=src)
            append_result(rec)
            n += 1
    if n == 0:
        EXP.mkdir(parents=True, exist_ok=True)
        RESULTS.touch()
    return n


def _ours(proc: Path, argv: list[str]) -> bool:
    """A bot game or bot MCP server of THIS experiment. Shells that merely mention these names never match."""
    if not argv:
        return False
    prog = Path(argv[0]).name
    if "python" in prog and len(argv) > 1 and argv[1].endswith("tools/bot/bot.py"):
        return str(EXP) + "/" in " ".join(argv)
    if "career-emulator-engine-mcp" in " ".join(argv[:2]) and "--log-level" in argv:
        try:
            env = (proc / "environ").read_bytes().decode(errors="replace")
        except OSError:
            return False
        return f"CAREER_EMULATOR_DB={EXP}/" in env
    return False


def kill_orphans() -> int:
    """Kill bot games and bot MCP servers left by an earlier crash (never the official runner's server)."""
    me, n = os.getpid(), 0
    for proc in Path("/proc").iterdir():
        if not proc.name.isdigit() or int(proc.name) == me:
            continue
        try:
            argv = (proc / "cmdline").read_bytes().decode(errors="replace").split("\0")[:-1]
        except OSError:
            continue
        if _ours(proc, argv):
            try:
                os.kill(int(proc.name), signal.SIGKILL)
                n += 1
            except ProcessLookupError:
                pass
    return n


async def run_game(game_id: str, policy: str, idx: int) -> dict:
    workdir = EXP / "games" / game_id
    if workdir.exists():
        shutil.rmtree(workdir)  # leftovers of an interrupted attempt
    workdir.mkdir(parents=True)
    cmd = [sys.executable, str(HERE / "bot.py"), "--out", str(workdir), "--one", game_id, "--policy", policy,
           "--events", EVENTS, "--kb", str(KB), "--freeze", "--seed", str(1000 + idx)]
    with (workdir / "stderr.log").open("w") as err:
        proc = await asyncio.create_subprocess_exec(*cmd, stdout=asyncio.subprocess.PIPE, stderr=err,
                                                    start_new_session=True)
        try:
            out, _ = await asyncio.wait_for(proc.communicate(), timeout=GAME_TIMEOUT_S)
        except asyncio.TimeoutError:
            try:
                os.killpg(proc.pid, signal.SIGKILL)  # the game and its MCP server
            except ProcessLookupError:
                pass
            await proc.wait()
            return {"game_id": game_id, "policy": policy, "status": "timeout"}
    lines = [ln for ln in out.decode().splitlines() if ln.startswith("{")]
    if proc.returncode != 0 or not lines:
        return {"game_id": game_id, "policy": policy, "status": "error", "returncode": proc.returncode}
    rec = json.loads(lines[-1])
    rec["status"] = "ok"
    # Our own copy of the session log feeds the game log; the server state DB is deleted unread.
    (workdir / "server" / "server_state.sqlite3").unlink(missing_ok=True)
    try:
        import gamelog  # noqa: PLC0415

        log = workdir / "server" / "server_logs" / f"{rec['session_id']}.log"
        if log.is_file():
            gamelog.ingest_log(log, "bot", label=f"{EXP.name}-{policy}", extra={
                "bot": {"run": EXP.name, "policy": policy, "events": EVENTS, "game_id": game_id},
                "failure_reason_reported": (rec.get("flags") or {}).get("failure_reason"),
                "final_status": rec.get("final_status")})
    except Exception as exc:  # logging must never stop the experiment
        rec["gamelog_error"] = repr(exc)[:200]
    return rec


def checkpoint() -> None:
    subprocess.run([sys.executable, str(HERE / "checkpoint.py")], check=False, timeout=600)


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=36)
    ap.add_argument("--no-checkpoint", action="store_true")
    ap.add_argument("--exp", default="exp1", help="experiment name; exp2 = robustness check with keyword story choices")
    a = ap.parse_args()
    global EXP, RESULTS, PIDFILE, EVENTS, PLAN
    if a.exp != "exp1":
        EXP = HERE / "runs" / a.exp
        RESULTS, PIDFILE = EXP / "results.jsonl", EXP / "supervisor.pid"
        EXP.mkdir(parents=True, exist_ok=True)
    if a.exp == "exp2":
        EVENTS = "heuristic"
        PLAN = {p: 80 for p in ("skillv2", "skillv1", "skill", "laylow", "safe", "report", "skillv4", "skillv6")}
    if a.exp == "exp3":  # Skills v3 benchmark: state-based quarterly gates vs v2.1 (seeds 1000+i as in exp1)
        PLAN = {"skillv7": 200, "skillv6": 200}
    if a.exp == "exp4":  # Skills v4: over-caution fix (v8) vs v3 (v7), then three candidate strategies on top of v8
        PLAN = {p: 200 for p in ("skillv7", "skillv8", "skillv8a", "skillv8b", "skillv8c")}
    if a.exp == "exp5":  # candidate a with the redirect to Health, Dignity and risk control, paired with v8
        PLAN = {"skillv8": 200, "skillv8a2": 200}
    if a.exp == "exp6":  # candidate b with the risk filter applied first, paired with v8
        PLAN = {"skillv8": 200, "skillv8b2": 200}
    if a.exp == "exp7":  # candidate d (deadline top-up) and e (active Dignity protection), each vs v8
        PLAN = {"skillv8": 200, "skillv8d": 200, "skillv8e": 200}
    if a.exp == "exp_s5":  # scripts-v5: quarterly plan from plan_quarter.py vs the v4.1 rules (v8d)
        PLAN = {"skillv8d": 200, "script": 200}
    if a.exp == "exp_s5c":  # correction: v4.1's REC triggers restored (grade, warnings, Network, Wealth)
        PLAN = {"skillv8d": 200, "script": 200}
    if a.exp == "exp_s5b":  # rerun of the script policy after the main-action Health fix (same seeds)
        PLAN = {"script": 200}

    PIDFILE.write_text(str(os.getpid()))
    print(f"killed {kill_orphans()} orphaned processes", flush=True)
    imported = import_legacy() if a.exp == "exp1" else 0
    if not RESULTS.is_file():
        RESULTS.touch()
    if imported:
        print(f"imported {imported} earlier games", flush=True)
    done = done_ids()
    todo = [(f"{p}-{i:03d}", p, i) for i in range(max(PLAN.values())) for p, n in PLAN.items()
            if i < n and f"{p}-{i:03d}" not in done]   # interleaved so every policy advances together
    print(f"{len(done)} games already recorded, {len(todo)} to play, {a.workers} workers", flush=True)

    queue: asyncio.Queue = asyncio.Queue()
    for item in todo:
        queue.put_nowait(item)
    state = {"since": 0, "last": time.monotonic(), "running": False}

    async def maybe_checkpoint(force: bool = False) -> None:
        if a.no_checkpoint or state["running"] or a.exp != "exp1":
            return
        due = state["since"] >= CHECKPOINT_EVERY_GAMES or time.monotonic() - state["last"] >= CHECKPOINT_EVERY_S
        if force or due:
            state.update(running=True, since=0, last=time.monotonic())
            await asyncio.to_thread(checkpoint)
            state["running"] = False

    async def worker() -> None:
        while True:
            try:
                game_id, policy, idx = queue.get_nowait()
            except asyncio.QueueEmpty:
                return
            rec = await run_game(game_id, policy, idx)
            append_result(rec)
            state["since"] += 1
            print(f"{game_id}: {rec['status']} months={rec.get('months')} "
                  f"{((rec.get('flags') or {}).get('failure_reason') or '')[:40]}", flush=True)
            asyncio.create_task(maybe_checkpoint())

    await asyncio.gather(*(worker() for _ in range(a.workers)))
    while state["running"]:
        await asyncio.sleep(5)
    await maybe_checkpoint(force=True)
    print("all games done", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
