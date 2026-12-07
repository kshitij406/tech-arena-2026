"""Per-run metrics for the runs table in docs/dev-log.md (comparison runs of Skill versions).

Reads only our own run outputs (``events-*.jsonl``, ``score_report.json``) in a run folder.

    python3 tools/run_metrics.py <run_folder> [--json]

Mode-slot violation: a take_action note whose mode slot is not REC, BAL or PUSH.
Missed deadline top-up: a quarter end with ``nextRev`` 3 months or less away, not in REC,
where the Energy plan used Skill learning or bought neither Network maintenance nor
Prepare report materials.
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_run import GRADE_RE, PROMO_RE, call_args, node_of, phase_of, result_json  # noqa: E402

NOTE_RE = re.compile(r"^M(\d+)(?:Q\d+)? L\d+ (\S+)")
NEXTREV_RE = re.compile(r"nextRev M(\d+)")


def metrics(folder: Path) -> dict:
    report = json.loads((folder / "score_report.json").read_text()) if (folder / "score_report.json").is_file() else {}
    grades, promos, notes = [], [], []
    quarters: dict[int, dict] = {}
    finals, prev_kind, last_obs, last_nextrev = 0, None, None, None
    for path in sorted(folder.glob("events-*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            rec = json.loads(line)
            if "delta_kind" in (rec.get("payload") or {}):
                continue
            kind = rec.get("kind")
            if kind == "frame_final" and prev_kind != "frame_final":
                finals += 1
            prev_kind = kind
            if kind == "tool_result":
                node = node_of(rec)
                if str(node.get("tool_name", "")).endswith("observe"):
                    data = result_json(node)
                    if data:
                        month = ((data.get("current_state") or {}).get("time") or {}).get("current_month")
                        text = data.get("events") or ""
                        grades += [f"M{month}:{g}" for g in GRADE_RE.findall(text)]
                        promos += [f"M{month}:{p.split('to ')[-1].strip(' .')}" for p in PROMO_RE.findall(text)]
                        last_obs = data
            elif kind == "tool_call":
                node = node_of(rec)
                if not str((node.get("tool_call") or {}).get("name", "")).endswith("take_action"):
                    continue
                args = call_args(node)
                note = str(args.get("notes", ""))
                notes.append(note)
                nr = NEXTREV_RE.search(note)
                if nr:
                    last_nextrev = int(nr.group(1))
                if last_obs is not None and phase_of(last_obs) == "energy":
                    m = NOTE_RE.match(note)
                    month = last_obs["current_state"]["time"]["current_month"]
                    q = quarters.setdefault(month, {"actions": [], "mode": None, "nextRev": None})
                    for c in last_obs.get("choices", []):
                        if c.get("choice") == args.get("choice"):
                            q["actions"].append(c.get("action", ""))
                    if m and q["mode"] is None:
                        q["mode"] = re.sub(r"\(.*", "", m.group(2))
                    if q["nextRev"] is None:
                        q["nextRev"] = last_nextrev  # some Energy notes omit nextRev
    modes = [re.sub(r"\(.*", "", m.group(2)) for m in (NOTE_RE.match(n) for n in notes) if m]
    bad_modes = sum(1 for md in modes if md not in ("REC", "BAL", "PUSH"))
    deadline, missed = [], []
    for month, q in sorted(quarters.items()):
        if q["nextRev"] is None or not 0 < q["nextRev"] - month <= 3:
            continue
        deadline.append(month)
        acts = " ".join(q["actions"])
        if q["mode"] != "REC" and ("Skill learning" in acts or not ("Network maintenance" in acts or "Prepare report" in acts)):
            missed.append(f"M{month}")
    end = report.get("ending_score") or {}
    months = end.get("survival_months") or 0
    tu = report.get("token_usage") or {}
    total = tu.get("total_tokens") or 0
    completed = bool(end.get("completed"))
    return {
        "folder": str(folder),
        "months": months,
        "completed": completed,
        "outcome": end.get("outcome"),
        "score": end.get("quantitative_score"),
        "dims": {d["label"]: d["weighted_score"] for d in end.get("dimensions", [])},
        "grades": grades,
        "promotions": promos,
        "tokens": total,
        "tokens_per_month": round(total / months) if months else None,
        # competition rule: a run that ends before month 48 is capped at 50 on this term
        "token_score": round(min(max(0.0, min(100.0, (3_000_000 - total / months) / 25_000)), 100.0 if months >= 48 else 50.0), 1) if months else 0.0,
        "cost_usd": round(tu.get("total_cost") or 0, 2),
        "turn_ends_mid_run": finals - (1 if completed else 0),
        "notes": len(notes),
        "mode_slot_violations": bad_modes,
        "deadline_quarters": [f"M{m}" for m in deadline],
        "missed_deadline_topups": missed,
        "termination": report.get("termination_reason"),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", type=Path)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    r = metrics(a.folder)
    if a.json:
        print(json.dumps(r))
        return
    for k, v in r.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
