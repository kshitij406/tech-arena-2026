"""Build a jiuwenswarm-process --run-json request (machine protocol, schema 0.1).

Process CLI does not load config.yaml MCP servers at init (interface_deep.py, channel
'process_cli'); servers must be named in the request's "mcp" field. Names are taken
from config/mcp/<overlay>.yaml.

Usage: make_request.py --input-file F | --input TEXT [--mcp OVERLAY] [--timeout S] [--cwd DIR]
"""
import argparse
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

ap = argparse.ArgumentParser()
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument("--input")
g.add_argument("--input-file")
ap.add_argument("--mcp", default="")
ap.add_argument("--mode", default="agent.work.normal")
ap.add_argument("--timeout", type=float, default=None)
ap.add_argument("--cwd", default=str(ROOT))
ap.add_argument("--request-id", default=None)
a = ap.parse_args()

req = {"schema_version": "0.1", "type": "run",
       "input": a.input if a.input is not None else Path(a.input_file).read_text(encoding="utf-8"),
       "mode": a.mode,
       "workspace": {"cwd": a.cwd, "project_dir": a.cwd, "trusted_dirs": [a.cwd]}}
if a.request_id:
    req["request_id"] = a.request_id
if a.mcp:
    overlay = yaml.safe_load((ROOT / "config" / "mcp" / f"{a.mcp}.yaml").read_text(encoding="utf-8"))
    req["mcp"] = [s["name"] for s in overlay["mcp"]["servers"]]
if a.timeout:
    req["timeout_seconds"] = a.timeout
print(json.dumps(req))
