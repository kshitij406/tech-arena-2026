#!/usr/bin/env bash
# Measure the prompt JiuwenSwarm sends for one trivial task, per profile and MCP overlay.
# No model needed: points JiuwenSwarm at eval/prompt_probe.py for the run.
# Usage: eval/measure_prompt.sh <default|lean> [mcp-overlay-or-empty] [port]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
profile="${1:?profile}"; mcp="${2:-}"; port="${3:-18080}"
out="eval/runs/probe-$profile${mcp:+-$mcp}.jsonl"
backup="$(mktemp)"; cp .env "$backup"
rm -f "$out"
.venv/bin/python eval/prompt_probe.py serve --port "$port" --out "$out" >/dev/null &
probe=$!
trap 'kill $probe 2>/dev/null; cp "$backup" .env; rm -f "$backup"' EXIT
sleep 1
# JiuwenSwarm loads .env with override=True, so the endpoint must be changed in the file.
sed -i.tmp "s#^API_BASE=.*#API_BASE=http://127.0.0.1:$port/v1#" .env && rm -f .env.tmp
.venv/bin/python scripts/make_request.py --input "Reply with exactly: MODEL_OK" --mcp "$mcp" --timeout 240 \
  | JW_PROFILE_OVERRIDE="$profile" JW_MCP_OVERRIDE="$mcp" scripts/jw.sh jiuwenswarm-process --run-json - \
  > "eval/runs/probe-$profile${mcp:+-$mcp}.out" 2>&1 || true
echo "== profile=$profile mcp=${mcp:-none}"
.venv/bin/python eval/prompt_probe.py report "$out" | grep -A1 'request 1'
