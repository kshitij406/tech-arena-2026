#!/usr/bin/env python3
"""Build the career-player prompt for one evolution run.

Every variant gets the identical template: the manifest instruction, then the full
text of every Skill in solution/skills/ with quarterly-plan swapped for the variant.

    build_prompt.py evolution/gen01/c03/SKILL.md            # full game
    build_prompt.py VARIANT --session ID --stop 24 --handoff "..."   # segment
"""
import argparse
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser()
ap.add_argument("variant")
ap.add_argument("--session")
ap.add_argument("--stop", type=int)
ap.add_argument("--handoff", default="")
a = ap.parse_args()

manifest = json.loads((REPO / "solution/manifest.json").read_text())
parts = ["# Task", manifest["instruction"]]
if a.session:
    parts.append(f"Continue session_id {a.session} (do not call new_game). Handoff: {a.handoff}")
if a.stop:
    parts.append(f"Segment mode: stop after the month {a.stop} turns are fully played, then reply with the JSON.")
else:
    parts.append("Play until the game ends, then reply with the JSON.")
for d in sorted((REPO / "solution/skills").iterdir()):
    text = Path(a.variant).read_text() if d.name == "quarterly-plan" else (d / "SKILL.md").read_text()
    parts.append(f"# Skill: {d.name}\n\n{text.strip()}")
print("\n\n".join(parts))
