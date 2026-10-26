"""Quarter-end adherence for subagent games from our own game logs (dev only).

    python3 tools/haiku_compare.py GAME_ID [GAME_ID ...]

Per game: months, score, ending, promotion months, deadline quarters (true calendar: next review is
6 months after the last grade, the first at month 6; a quarter end with it 3 months or less away),
missed top-ups (a deadline quarter outside Health/Dignity REC that bought neither Network maintenance
nor Prepare report materials, or bought Skill learning), and mode errors (notes whose mode slot is not
REC, BAL or PUSH, or REC on a grade).
"""

import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
NOTE = re.compile(r"\bM(\d+) L(\d+) (\S+) H")


def notes_by_qe(game_id: str) -> tuple[dict, list]:
    out = subprocess.run([sys.executable, str(REPO / "tools/gamelog/gamelog.py"), "show", game_id],
                         capture_output=True, text=True, check=True).stdout
    qe_mode, modes = {}, []
    for line in out.splitlines():
        m = re.match(r"^M(\d+)\s+(story|energy|main)\s", line)
        if not m:
            continue
        n = NOTE.search(line)
        if not n:
            continue
        modes.append(n.group(3))
        if m.group(2) == "energy":
            qe_mode.setdefault(int(m.group(1)), n.group(3))
    return qe_mode, modes


def mode_error(mode: str) -> bool:
    base = re.sub(r"\(.*", "", mode)
    if base not in ("REC", "BAL", "PUSH"):
        return True
    return base == "REC" and bool(re.search(r"\((C|D|G|grade|perf)", mode, re.I))


def analyse(game_id: str) -> dict:
    rec = json.loads((REPO / "gamelogs/games" / f"{game_id}.json").read_text())
    qe_mode, modes = notes_by_qe(game_id)
    reviews = rec.get("reviews") or []
    deadline, missed = [], []
    for q in rec.get("quarters") or []:
        m = q["month"]
        past = [r["month"] for r in reviews if r["month"] <= m]
        nxt = past[-1] + 6 if past else 6
        if nxt - m > 3:
            continue
        deadline.append(m)
        mode = qe_mode.get(m, "")
        hd_rec = re.match(r"REC\((H|D)", mode)
        acts = " ".join(q.get("energy") or [])
        if not hd_rec and ("Skill learning" in acts or not ("Network maintenance" in acts or "Prepare report" in acts)):
            missed.append(m)
    promos = sorted(p["month"] for p in rec.get("promotions") or [] if p.get("to"))  # skip duplicate entries without a level
    return {"game": rec.get("label") or game_id, "months": rec.get("months_survived"),
            "score": (rec.get("quantitative_score") or {}).get("total") if isinstance(rec.get("quantitative_score"), dict)
            else rec.get("quantitative_score"),
            "ending": (rec.get("failure_cause") or "completed")[:40], "promotions": promos,
            "by12": sum(p <= 12 for p in promos), "by24": sum(p <= 24 for p in promos),
            "deadline_qe": len(deadline), "missed_topups": missed,
            "mode_errors": sum(mode_error(md) for md in modes), "notes": len(modes)}


if __name__ == "__main__":
    for gid in sys.argv[1:]:
        print(json.dumps(analyse(gid)))
