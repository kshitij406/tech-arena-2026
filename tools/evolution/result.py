#!/usr/bin/env python3
"""Pull the last result JSON a career-player wrote in its own transcript and append a
results.csv row. The guard hook blocks SubagentHandback, so the JSON is read here.

    result.py TRANSCRIPT GEN CHILD RUN TOKENS MINUTES [NOTES]
"""
import csv, json, re, sys
from pathlib import Path

path, gen, child, run, tokens, minutes = sys.argv[1:7]
notes = sys.argv[7] if len(sys.argv) > 7 else ""
res = None
for line in Path(path).read_text().splitlines():
    try:
        content = json.loads(line).get("message", {}).get("content")
    except ValueError:
        continue
    for part in content if isinstance(content, list) else []:
        text = part.get("text", "") if part.get("type") == "text" else ""
        for m in re.finditer(r'\{"session_id".*\}', text):
            try:
                res = json.loads(m.group(0))
            except ValueError:
                pass
if res is None:
    sys.exit("no result JSON found")
grades = " ".join(g.split()[-1] for g in res.get("grades") or [])
ending = f'{res.get("ending_reason", "")} ({grades}; {len(res.get("promotions") or [])} promos)'
row = [int(gen), child, int(run), res.get("quantitative_score"), res.get("months_survived"), ending,
       int(tokens) if tokens else "", float(minutes) if minutes else "", res.get("session_id"), notes]
with open(Path(__file__).resolve().parents[2] / "evolution/results.csv", "a", newline="") as f:  # LF only, quoted text
    csv.writer(f, lineterminator="\n", quoting=csv.QUOTE_NONNUMERIC).writerow(row)
print(row)
