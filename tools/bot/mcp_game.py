"""Thin client for the official career-emulator MCP server (dev testing only).

Launches ``career-emulator-engine-mcp`` over stdio and talks to it only through
the five official tools. Never part of the submission.
"""

import asyncio
import json
import os
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport


def _text(result) -> str:
    return "\n".join(getattr(c, "text", "") for c in result.content)


def _json(result):
    txt = _text(result)
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        return {"_raw": txt}


class Game:
    """One MCP server process; can host several sequential games."""

    def __init__(self, workdir: Path):
        workdir.mkdir(parents=True, exist_ok=True)
        env = {
            **os.environ,
            # The server writes its own state here. We never read these files.
            "CAREER_EMULATOR_DB": str(workdir / "server_state.sqlite3"),
            "CAREER_EMULATOR_LOG_DIR": str(workdir / "server_logs"),
            "CAREER_EMULATOR_ACTIVE_LONG_CHAIN_LIMIT": "1",
            "CAREER_EMULATOR_MONTHLY_EVENT_LIMIT": "3",
            "CAREER_EMULATOR_MAX_NOTE_LENGTH": "1000",
            "FASTMCP_LOG_LEVEL": "ERROR",
        }
        transport = StdioTransport(
            command="career-emulator-engine-mcp", args=["--update", "skip", "--log-level", "ERROR"], env=env
        )
        self.client = Client(transport)

    async def __aenter__(self):
        await self.client.__aenter__()
        return self

    async def __aexit__(self, *exc):
        await self.client.__aexit__(*exc)

    async def call(self, tool: str, **args):
        res = await asyncio.wait_for(self.client.call_tool(tool, args, raise_on_error=False), timeout=30)
        return _json(res)

    async def new_game(self) -> str:
        return (await self.call("new_game"))["session_id"]

    async def observe(self, sid: str):
        return await self.call("observe", session_id=sid)

    async def act(self, sid: str, choice: int, notes: str = ""):
        return await self.call("take_action", session_id=sid, choice=choice, notes=notes)

    async def logs(self, sid: str, count: int = 10):
        return await self.call("check_latest_logs", session_id=sid, count=count)
