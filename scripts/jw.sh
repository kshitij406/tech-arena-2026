#!/usr/bin/env bash
# Run a JiuwenSwarm command against the project-local workspace (.jw/).
# Rebuilds config.yaml from JW_PROFILE (default | lean) and JW_MCP (e.g. mock) in .env first.
# Usage: scripts/jw.sh jiuwenswarm-process "task" [args...]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export JIUWENSWARM_HOME="$ROOT/.jw"
CFG="$JIUWENSWARM_HOME/.jiuwenswarm/config"

envval() { sed -n "s/^$1=//p" "$ROOT/.env" | tail -1 | tr -d '"'"'"' '; }
profile="${JW_PROFILE_OVERRIDE:-$(envval JW_PROFILE)}"
mcp="${JW_MCP_OVERRIDE-$(envval JW_MCP)}"
MODEL_CONTEXT_WINDOW="$(envval MODEL_CONTEXT_WINDOW)" \
  "$ROOT/.venv/bin/python" "$ROOT/scripts/apply_profile.py" "$CFG" "$ROOT" "${profile:-default}" "$mcp"

cmd="$1"; shift
exec "$ROOT/.venv/bin/$cmd" "$@"
