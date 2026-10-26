"""Play one game choosing option 1 everywhere; print what the end looks like."""
import asyncio, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from mcp_game import Game

async def main():
    async with Game(Path(sys.argv[1])) as g:
        sid = await g.new_game()
        for i in range(2000):
            o = await g.observe(sid)
            cs = o.get("current_state", {})
            if not cs.get("simulation_flags", {}).get("alive", True) or cs.get("simulation_flags", {}).get("failed"):
                print("OBSERVE AT END:", json.dumps(o)[:3000]); break
            r = await g.act(sid, 1, "probe")
            if not r.get("success"):
                print("ACT FAIL at", cs.get("time"), cs.get("status"), r)
                print("OBSERVE:", json.dumps(await g.observe(sid))[:3000]); break
        print("steps", i)
        print(json.dumps(await g.logs(sid, 4))[:3000])
asyncio.run(main())
