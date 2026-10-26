"""Write a runner-format run folder from one bot game, to test tools/analyze_run.py.

Token usage is synthetic (a fixed prompt plus growing history), so only the
parsing is tested, not real token counts.
"""
import argparse
import asyncio
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import bot  # noqa: E402
from mcp_game import Game  # noqa: E402

PREFIX = "mcp_career-emulator-engine_"


class LoggingGame(Game):
    def __init__(self, workdir: Path, events: Path):
        super().__init__(workdir)
        self.events, self.seq, self.history = events, 0, 0

    def _write(self, kind: str, payload: dict) -> None:
        self.seq += 1
        with self.events.open("a") as fh:
            fh.write(json.dumps({"seq": self.seq, "ts": "", "kind": kind, **payload}) + "\n")

    async def call(self, tool: str, **args):
        cid = f"call_{self.seq}"
        self._write("tool_call", {"payload": {"tool_call": {"name": PREFIX + tool, "tool_call_id": cid,
                                                            "arguments": json.dumps(args)}}})
        out = await super().call(tool, **args)
        self._write("tool_result", {"payload": {"tool_name": PREFIX + tool, "tool_call_id": cid,
                                                "raw_output": {"result": json.dumps(out)}}})
        self.history += len(json.dumps(out)) // 4 + 60
        self._write("usage", {"model": "fake", "usage": {"input_tokens": 22000 + self.history,
                                                         "output_tokens": 80, "total_tokens": 22080 + self.history}})
        return out


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--policy", default="adaptive")
    ap.add_argument("--kb", type=Path)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    if a.kb and a.kb.is_file():
        bot.KB.update(json.loads(a.kb.read_text()))
    async with LoggingGame(a.out / "server", a.out / "events-fake.jsonl") as g:
        rec = await bot.play(g, a.policy, "learned" if a.kb else "heuristic", random.Random(0))
    print("bot months", rec["months"])
    # Same fields as career_sim_runner's ScoreReport, so the analyser and gamelog see a normal run folder.
    usage = [json.loads(ln)["usage"] for ln in (a.out / "events-fake.jsonl").read_text().splitlines()
             if '"kind": "usage"' in ln]
    tin, tout = sum(u["input_tokens"] for u in usage), sum(u["output_tokens"] for u in usage)
    (a.out / "score_report.json").write_text(json.dumps({
        "submission_name": "fake", "submission_dir": "", "skill_name": "", "drive_session_id": "",
        "session_id": rec["session_id"], "play_exit_code": 0, "termination_reason": "fake run (bot, no model)",
        "token_usage": {"input_tokens": tin, "output_tokens": tout, "total_tokens": tin + tout, "total_cost": 0.0,
                        "by_model": {}},
        "ending_score": (rec.get("end_observe") or {}).get("ending_score") or {},
        "output_dir": str(a.out), "events_log": str(a.out / "events-fake.jsonl"), "transcript_log": None,
        "scored_at": ""}, indent=2))

asyncio.run(main())
