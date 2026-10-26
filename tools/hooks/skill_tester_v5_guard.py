#!/usr/bin/env python3
"""PreToolUse guard for the skill-tester-v5 subagent (dev only, scripts-v5 branch).

Allows that agent only the five career-emulator MCP tools, Read of files under
this worktree's solution/skills/, and Bash commands of the exact form
``python3 <plan_quarter.py absolute path> key=value ...`` with plain-character
arguments (no shell operators, quotes, redirection or substitution).
Every other tool call from it is denied. Other agents pass through untouched.
With ``--all`` (headless ``claude -p`` tester) every call is checked, whatever the agent type.
"""
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKILLS = os.path.join(REPO, "solution", "skills") + os.sep
SCRIPT = os.path.join(SKILLS, "quarterly-plan", "script", "plan_quarter.py")
GAME_TOOLS = {f"mcp__career-emulator__{t}" for t in
              ("new_game", "observe", "take_action", "check_latest_logs", "show_employee_handbook")}
ARG = re.compile(r"^[A-Za-z0-9]+=[A-Za-z0-9,.\-]*$")

data = json.load(sys.stdin)
if "--all" not in sys.argv and data.get("agent_type") != "skill-tester-v5":
    sys.exit(0)
tool = data.get("tool_name", "")
inp = data.get("tool_input") or {}
if tool in GAME_TOOLS:
    sys.exit(0)
reason = f"skill-tester-v5 may use only the game tools, Read under {SKILLS} and python3 {SCRIPT} key=value ..."
if tool == "Read":
    if os.path.realpath(inp.get("file_path", "")).startswith(SKILLS):
        sys.exit(0)
elif tool == "Bash":
    words = str(inp.get("command", "")).split()
    if (len(words) >= 2 and words[0] == "python3" and words[1] == SCRIPT
            and not inp.get("run_in_background") and all(ARG.match(w) for w in words[2:])):
        sys.exit(0)
print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                         "permissionDecision": "deny",
                                         "permissionDecisionReason": reason}}))
