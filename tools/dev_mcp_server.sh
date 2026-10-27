#!/bin/sh
# Dev MCP server for the skill-tester subagent (.mcp.json), with paths taken from this
# checkout so the same .mcp.json works on any machine. Same settings as tools/bot/mcp_game.py.
REPO="$(cd "$(dirname "$0")/.." && pwd)"
S="$REPO/tools/bot/runs/claude/server"
mkdir -p "$S/server_logs"
export CAREER_EMULATOR_DB="$S/server_state.sqlite3"
export CAREER_EMULATOR_LOG_DIR="$S/server_logs"
export CAREER_EMULATOR_ACTIVE_LONG_CHAIN_LIMIT=1
export CAREER_EMULATOR_MONTHLY_EVENT_LIMIT=3
export CAREER_EMULATOR_MAX_NOTE_LENGTH=1000
export FASTMCP_LOG_LEVEL=ERROR
exec "$REPO/vendor/techarena-career-sim/.venv/bin/career-emulator-engine-mcp" --update skip --log-level ERROR
