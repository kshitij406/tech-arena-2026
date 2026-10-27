#!/usr/bin/env python3
"""Hook path cached by the skill-tester-r2v5 agent: runs main's guard for this worktree's Skills."""
import os
import sys

WT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.execv(sys.executable, [sys.executable, "/home/kxitiz/TechArena/tools/hooks/skill_tester_guard.py",
                          "--agent", "skill-tester-r2v5", "--skills", os.path.join(WT, "solution", "skills")])
