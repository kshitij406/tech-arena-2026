"""Talk to mock_env/server.py over stdio with the MCP client SDK. PRACTICE HARNESS ONLY.

    .venv/bin/python mock_env/smoke_test.py
"""
import asyncio
import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = Path(__file__).with_name("server.py")


async def main() -> None:
    env = dict(os.environ, MOCK_SEED="7", MOCK_RUN_ID="smoke", MOCK_LOG_DIR=str(SERVER.parent.parent / "eval/runs/smoke"))
    for f in Path(env["MOCK_LOG_DIR"]).glob("smoke*"):
        f.unlink()
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)], env=env)
    async with stdio_client(params) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        tools = await s.list_tools()
        print("tools:", [t.name for t in tools.tools])
        for name, args in [("get_status", {}), ("list_actions", {}), ("take_action", {"action_id": "rest"}),
                           ("take_action", {"action_id": "nope"}), ("end_month", {})]:
            res = await s.call_tool(name, args)
            print(f"{name}{args}:", json.dumps(json.loads(res.content[0].text))[:160])


asyncio.run(main())
