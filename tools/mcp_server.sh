#!/usr/bin/env bash
# Launch the official career-emulator MCP server (stdio) for local dev clients
# (Claude Code subagents). Same settings as the runner's `make setup`; state lives
# in tools/bot/runs/claude/server/ (gitignored). Bootstraps the participation repo
# and dev dataset if a fresh container has none.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENDOR="$ROOT/vendor/techarena-career-sim"
BIN="$VENDOR/.venv/bin"
if [ ! -x "$BIN/career-emulator-engine-mcp" ]; then
  [ -d "$VENDOR" ] || git clone -q https://github.com/RAI-Internal/techarena-career-sim.git "$VENDOR" >&2
  (cd "$VENDOR" && uv sync -q) >&2
  "$BIN/career-emulator-engine" update --source distribution --split dev >&2 2>&1
fi
STATE="$ROOT/tools/bot/runs/claude/server"
mkdir -p "$STATE/server_logs"
export CAREER_EMULATOR_DB="$STATE/server_state.sqlite3"
export CAREER_EMULATOR_LOG_DIR="$STATE/server_logs"
export CAREER_EMULATOR_ACTIVE_LONG_CHAIN_LIMIT=1
export CAREER_EMULATOR_MONTHLY_EVENT_LIMIT=3
export CAREER_EMULATOR_MAX_NOTE_LENGTH=1000
export FASTMCP_LOG_LEVEL=ERROR
exec "$BIN/career-emulator-engine-mcp" --update skip --log-level ERROR
