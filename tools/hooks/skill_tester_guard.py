#!/usr/bin/env python3
"""PreToolUse guard for the skill-tester subagent (dev only).

Allows that agent only the five career-emulator MCP tools and Read of files under
solution/skills/. Every other tool call from it is denied. Calls from any other
agent (or the main session) pass through untouched.

Tests of another worktree pass the agent name and Skills folder instead, so this
repo is never edited for a test:
    skill_tester_guard.py --agent skill-tester-r2v5 --skills ~/TechArena-wt/round2-v5/solution/skills
(or set SKILL_TESTER_AGENT / SKILL_TESTER_SKILLS).
"""
import argparse
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ap = argparse.ArgumentParser()
ap.add_argument("--agent", default=os.environ.get("SKILL_TESTER_AGENT", "skill-tester"))
ap.add_argument("--skills", default=os.environ.get("SKILL_TESTER_SKILLS", os.path.join(REPO, "solution", "skills")))
args = ap.parse_args()
AGENT = args.agent
SKILLS = os.path.realpath(os.path.expanduser(args.skills)) + os.sep
GAME_TOOLS = {f"mcp__career-emulator__{t}" for t in
              ("new_game", "observe", "take_action", "check_latest_logs", "show_employee_handbook")}

data = json.load(sys.stdin)
if data.get("agent_type") != AGENT:
    sys.exit(0)
tool = data.get("tool_name", "")
if tool in GAME_TOOLS:
    sys.exit(0)
reason = f"{AGENT} may use only the five game tools and Read under {SKILLS}"
if tool == "Read":
    path = os.path.realpath((data.get("tool_input") or {}).get("file_path", ""))
    if path.startswith(SKILLS):
        sys.exit(0)
    reason = f"Read outside {SKILLS} is not allowed for {AGENT}"
print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                         "permissionDecision": "deny",
                                         "permissionDecisionReason": reason}}))
