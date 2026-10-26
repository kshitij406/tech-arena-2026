#!/usr/bin/env python3
"""PreToolUse guard for the skill-tester-r2v5 subagent (dev only).

Allows that agent only the five career-emulator MCP tools and Read of files under
this worktree's solution/skills/. Every other tool call from it is denied. Calls
from any other agent (or the main session) pass through untouched.
"""
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKILLS = os.path.join(REPO, "solution", "skills") + os.sep
GAME_TOOLS = {f"mcp__career-emulator__{t}" for t in
              ("new_game", "observe", "take_action", "check_latest_logs", "show_employee_handbook")}

data = json.load(sys.stdin)
if data.get("agent_type") != "skill-tester-r2v5":
    sys.exit(0)
tool = data.get("tool_name", "")
if tool in GAME_TOOLS:
    sys.exit(0)
reason = f"skill-tester-r2v5 may use only the five game tools and Read under {SKILLS}"
if tool == "Read":
    path = os.path.realpath((data.get("tool_input") or {}).get("file_path", ""))
    if path.startswith(SKILLS):
        sys.exit(0)
    reason = f"Read outside {SKILLS} is not allowed for skill-tester-r2v5"
print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                         "permissionDecision": "deny",
                                         "permissionDecisionReason": reason}}))
