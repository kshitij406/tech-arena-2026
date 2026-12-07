"""Game logging: one structured record per game, from any way the game was played.

Every source ends up in the same schema (see tools/gamelog/README.md):

- agent runs (``make play``): the engine session log in
  ``.career_sim_runner/career_emu/emulator_logs/`` plus the runner output folder
  (events-*.jsonl, score_report.json) for options, notes, tool calls and tokens;
- bot games (tools/bot): the engine session logs under ``tools/bot/runs/*/server/server_logs/``
  plus the bot's games.jsonl for the policy;
- manual play (``tools/play_manual.sh``): the engine session log in ``gamelogs/raw/manual/``.

The base input is the engine's own session log, the same text the official
``logs://`` resource serves. We never read the engine database or package files.

    python3 tools/gamelog/gamelog.py scan              # ingest everything new
    python3 tools/gamelog/gamelog.py ingest-log FILE --source manual --label "kshitij try 1"
    python3 tools/gamelog/gamelog.py ingest-run RUN_FOLDER
    python3 tools/gamelog/gamelog.py summary [--source agent] [--last 20]
    python3 tools/gamelog/gamelog.py show GAME_ID      # one game, decision by decision
"""

import argparse
import json
import os
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = "career-gamelog/1"
REPO = Path(__file__).resolve().parents[2]
# Env overrides exist for dry runs (tools/play_agent.sh --dry-run), so test records never mix with real ones.
ROOT = Path(os.environ.get("GAMELOG_ROOT") or REPO / "gamelogs")
RUNNER = Path(os.environ.get("CAREER_RUNNER_DIR") or REPO / "vendor" / "techarena-career-sim" / ".career_sim_runner" / "career_emu")
BOT_RUNS = REPO / "tools" / "bot" / "runs"
MANUAL_RAW = ROOT / "raw" / "manual"

ENTRY_RE = re.compile(r"^\[(\w+)\] ?", re.M)
MONTH_RE = re.compile(r"^Month (\d+) \| (.*)$")
CHOSE_RE = re.compile(r"^Chose #(\d+): (.*)$")
DELTA_RE = re.compile(r"\b(Health|Dignity|Skill|Network|Output|Wealth) ([+-]\d+(?:\.\d+)?)")
GRADE_RE = re.compile(r"performance bonus \((\w)\)", re.I)
PROMO_RE = re.compile(r"moved from (L\d+) to (L\d+)")
ENDING_LINE_RE = re.compile(r"^- (.+?): (\S+) → ([\d.]+) \(weight (\d+)%, contribution ([\d.]+)\)")
SCORE_RE = re.compile(r"Quantitative score: ([\d.]+)")
SURVIVED_RE = re.compile(r"survived (\d+) months")
EVENT_ID_RE = re.compile(r"\s*\((?:sc_)?evt_[^)]*\)")

# Remarks that track hidden risk, mapped to a 0-3 level (dev observation, see docs/mechanics.md).
RISK_REMARKS = (("doing all right", 0), ("some risk lately", 1), ("piled up", 2), ("on your own", 2),
                ("about to go off", 3))
INCIDENT_MARKERS = ("landmines", "goes up in smoke", "go up in smoke")
# Hidden-risk effect of quarterly actions as the game reports it in observe (inferred when only text logs exist).
QUARTERLY_RISK = {"High-intensity work": 1, "Defuse legacy risk": -1, "Lay low and reduce risk": -1}


def risk_level(text: str) -> int | None:
    for key, lvl in RISK_REMARKS:
        if key in text:
            return lvl
    return None


def parse_entries(text: str) -> list[tuple[str, str]]:
    parts = ENTRY_RE.split(text)
    # parts: [preamble, type1, body1, type2, body2, ...]
    return [(parts[i], parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)]


def parse_text_log(path: Path) -> dict:
    """Build a game record from an engine session log."""
    text = path.read_text(encoding="utf-8")
    month = 1
    rec: dict = {
        "schema": SCHEMA, "session_id": path.stem, "decisions": [], "quarters": [], "reviews": [],
        "promotions": [], "risk_signal": [], "incidents": [], "warnings": [], "talks": [], "chains_completed": 0,
        "ending": None, "hidden_risk_from_quarterly": 0,
    }
    quarter: dict | None = None
    for kind, body in parse_entries(text):
        lines = body.split("\n")
        head = MONTH_RE.match(lines[0])
        if head:
            month = int(head.group(1))
        if kind in ("action", "fixed_event") and head:
            title = EVENT_ID_RE.sub("", head.group(2))
            d: dict = {"month": month, "phase": "story" if kind == "action" else "", "title": title}
            for ln in lines[1:]:
                m = CHOSE_RE.match(ln)
                if m:
                    d["choice"], d["chosen"] = int(m.group(1)), m.group(2)
                elif ln.startswith("Notes:"):
                    d["note"] = ln[6:].strip()
                elif DELTA_RE.search(ln) and "deltas" not in d and "chosen" in d:
                    d["deltas"] = {k: float(v) for k, v in DELTA_RE.findall(ln)}
                elif ln.startswith(("Energy cost", "Energy remaining")):
                    pass
                elif "chosen" not in d and ln and "situation" not in d:
                    d["situation"] = ln[:300]
            d.setdefault("deltas", {})
            if kind == "fixed_event":
                d["phase"] = "energy" if "energy" in title.lower() else "main" if "main action" in title.lower() else "fixed"
                if d["phase"] in ("energy", "main"):
                    if quarter is None or quarter["month"] != month:
                        quarter = {"month": month, "energy": [], "main": None}
                        rec["quarters"].append(quarter)
                    if d["phase"] == "energy":
                        quarter["energy"].append(d.get("chosen"))
                    else:
                        quarter["main"] = d.get("chosen")
                    r = next((v for k, v in QUARTERLY_RISK.items() if (d.get("chosen") or "").startswith(k)), 0)
                    d["hidden_risk"] = r
                    rec["hidden_risk_from_quarterly"] += r
            rec["decisions"].append(d)
        elif kind == "event":
            rec["chains_completed"] += 1
            if rec["decisions"]:
                out = next((ln[8:].strip() for ln in lines if ln.startswith("Outcome:")), None)
                if out:
                    rec["decisions"][-1]["outcome"] = out[:300]
        elif kind == "salary":
            g = GRADE_RE.search(body)
            if g:
                rec["reviews"].append({"month": month, "grade": g.group(1)})
            for ln in (x.strip() for x in lines if x.strip()):
                lvl = risk_level(ln)
                if lvl is not None:
                    rec["risk_signal"].append({"month": month, "level": lvl})
                elif ln.startswith(("Monthly base salary", "Half-year performance bonus")):
                    continue
                elif any(k in ln.lower() for k in INCIDENT_MARKERS):
                    rec["incidents"].append({"month": month, "text": ln[:200]})
                else:
                    rec["warnings"].append({"month": month, "text": ln[:200]})
        elif kind == "promotion":
            p = PROMO_RE.search(body)
            rec["promotions"].append({"month": month, "from": p.group(1) if p else None,
                                      "to": p.group(2) if p else None})
        elif kind == "talk":
            rec["talks"].append({"month": month, "text": body.replace("\n", " ")[:300]})
        elif kind == "warning":
            target = rec["incidents"] if any(k in body.lower() for k in INCIDENT_MARKERS) else rec["warnings"]
            target.append({"month": month, "text": body.replace("\n", " ")[:200]})
        elif kind == "failure":
            rec["failure_reason_reported"] = body.strip().split("\n")[0]
        elif kind == "ending_score":
            rec["ending"] = parse_ending(body)
        elif kind not in ("system",):
            rec["warnings"].append({"month": month, "text": f"[{kind}] " + body.replace("\n", " ")[:200]})
    rec["last_month"] = month
    return rec


def parse_ending(body: str) -> dict:
    out: dict = {"dimensions": []}
    s = SCORE_RE.search(body)
    out["quantitative_score"] = float(s.group(1)) if s else None
    sv = SURVIVED_RE.search(body)
    out["survival_months"] = int(sv.group(1)) if sv else None
    out["headline"] = body.split("\n")[0][:200]
    for ln in body.split("\n"):
        m = ENDING_LINE_RE.match(ln.strip())
        if m:
            out["dimensions"].append({"label": m.group(1), "raw": m.group(2), "normalized": float(m.group(3)),
                                      "weight_pct": int(m.group(4)), "contribution": float(m.group(5))})
    return out


# ---------- enrichment from richer sources ----------

def enrich_from_runner(rec: dict, folder: Path) -> None:
    """Add options, statuses, notes, tool use and tokens from a runner output folder."""
    sys.path.insert(0, str(REPO / "tools"))
    from analyze_run import call_args, node_of, phase_of, result_json  # noqa: PLC0415

    report = folder / "score_report.json"
    if report.is_file():
        rep = json.loads(report.read_text())
        rec["tokens"] = rep.get("token_usage")
        rec["runner"] = {k: rep.get(k) for k in ("submission_name", "play_exit_code", "termination_reason",
                                                 "drive_session_id", "output_dir")}
        if rep.get("ending_score"):
            rec["ending_payload"] = rep["ending_score"]
    obs_seq, tools, errors, usage_inputs = [], Counter(), [], []
    last_obs = None
    for path in sorted(folder.glob("events-*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            ev = json.loads(line)
            if "delta_kind" in (ev.get("payload") or {}):
                continue  # the runner logs each tool event twice; skip the stream-delta copy
            if ev.get("kind") == "usage":
                usage_inputs.append(int((ev.get("usage") or {}).get("input_tokens", 0) or 0))
            elif ev.get("kind") == "tool_call":
                node = node_of(ev)
                name = str((node.get("tool_call") or {}).get("name", "")).split("_")[-1]
                tools[str((node.get("tool_call") or {}).get("name", ""))] += 1
                if name == "action" and last_obs is not None:
                    obs_seq.append((last_obs, call_args(node)))
            elif ev.get("kind") == "tool_result":
                node = node_of(ev)
                data = result_json(node)
                if data is None:
                    continue
                if str(node.get("tool_name", "")).endswith("observe"):
                    last_obs = data
                elif str(node.get("tool_name", "")).endswith("take_action") and data.get("success") is False:
                    errors.append(str(data.get("error"))[:150])
    if last_obs is not None:
        cs = last_obs.get("current_state") or {}
        rec["final_status"] = cs.get("status")
        rec["failure_reason_reported"] = (cs.get("simulation_flags") or {}).get("failure_reason")
    rec["agent"] = {"tool_calls": dict(tools), "action_errors": errors, "model_calls": len(usage_inputs),
                    "input_per_call": {"first": usage_inputs[0], "last": usage_inputs[-1],
                                       "max": max(usage_inputs)} if usage_inputs else None}
    attach_observations(rec, [(o, a.get("choice"), a.get("notes")) for o, a in obs_seq], phase_of)


def attach_observations(rec: dict, seq: list[tuple[dict, int, str]], phase_of) -> None:
    """Attach the options seen and the status before each decision, in order."""
    decisions = [d for d in rec["decisions"] if d.get("phase") in ("story", "energy", "main", "fixed")]
    obs_steps = [(o, c, n) for o, c, n in seq if (o.get("choices") or []) and (o.get("current_event") or {}).get("title")]
    j = 0
    for d in decisions:
        while j < len(obs_steps):
            o, c, n = obs_steps[j]
            j += 1
            if EVENT_ID_RE.sub("", o["current_event"]["title"]) == d["title"] and c == d.get("choice"):
                d["status_before"] = (o.get("current_state") or {}).get("status")
                d["options"] = [{"choice": x.get("choice"), "text": x.get("action"),
                                 **({"shown_effects": x["status_updates"]} if "status_updates" in x else {})}
                                for x in o.get("choices", [])]
                if n is not None:
                    d["note"] = n
                if phase_of(o) in ("energy", "main"):
                    picked = next((x for x in o["choices"] if x.get("choice") == c), {})
                    d["hidden_risk"] = (picked.get("status_updates") or {}).get("HiddenRisk", 0)
                break
    if any("options" in d for d in decisions):
        rec["hidden_risk_from_quarterly"] = sum(d.get("hidden_risk", 0) for d in decisions)


# ---------- derived summary and problems ----------

def infer_failure(rec: dict) -> str:
    """Best guess when the source has no reported reason (manual text logs)."""
    raw = {d["label"]: d["raw"] for d in (rec.get("ending") or {}).get("dimensions", [])}
    grades = "".join(r["grade"] for r in rec["reviews"])
    if len(rec["incidents"]) >= 2:
        return "Trust crisis (inferred: second serious incident)"
    if grades.endswith("DD"):
        return "Dismissed for capability (inferred: two D reviews)"
    if str(raw.get("Total wealth", "1")).startswith("-"):
        return "Broke (inferred: negative wealth)"
    if raw.get("Workplace network") in ("0", "0.0"):
        return "Isolated (inferred: network 0)"
    return "Blackout or Breakdown (inferred: health or dignity at 0)"


def derive(rec: dict) -> None:
    end = rec.get("ending") or {}
    survived = end.get("survival_months") or rec.get("last_month")
    rec["months_survived"] = survived
    rec["completed"] = bool(end.get("headline", "").find("completion") >= 0 or (survived or 0) >= 48)
    rec["failure_cause"] = None if rec["completed"] else (rec.get("failure_reason_reported") or infer_failure(rec))
    rec["quantitative_score"] = end.get("quantitative_score")
    problems = []
    if not rec["completed"]:
        problems.append(f"ended early at month {survived}: {rec['failure_cause']}")
    grades = [r["grade"] for r in rec["reviews"]]
    for i in range(1, len(grades)):
        if grades[i] in "CD" and grades[i - 1] in "CD":
            problems.append(f"consecutive weak reviews {grades[i - 1]}{grades[i]} at month {rec['reviews'][i]['month']}")
    if rec["incidents"]:
        problems.append(f"{len(rec['incidents'])} serious incident(s) at months {[x['month'] for x in rec['incidents']]}")
    peak = max((r["level"] for r in rec["risk_signal"]), default=0)
    if peak >= 2:
        problems.append(f"risk signal reached level {peak}")
    errs = (rec.get("agent") or {}).get("action_errors") or []
    if errs:
        problems.append(f"{len(errs)} take_action errors")
    t = rec.get("tokens") or {}
    if t.get("total_tokens") and survived:
        rec["tokens_per_month"] = round(t["total_tokens"] / survived)
        if rec["tokens_per_month"] > 1_000_000:
            problems.append(f"tokens per month {rec['tokens_per_month']:,}")
    rec["problems"] = problems


def index_line(rec: dict) -> dict:
    dims = {d["label"]: d["contribution"] for d in (rec.get("ending") or {}).get("dimensions", [])}
    return {"game_id": rec["game_id"], "source": rec["source"], "label": rec.get("label"),
            "logged_at": rec["logged_at"], "months": rec["months_survived"], "completed": rec["completed"],
            "score": rec["quantitative_score"], "failure": rec["failure_cause"], "player": rec.get("player"),
            "grades": "".join(r["grade"] for r in rec["reviews"]),
            "promotions": len(rec["promotions"]), "final_level": (rec["promotions"][-1]["to"] if rec["promotions"] else "L1"),
            "incidents": len(rec["incidents"]), "hidden_risk_quarterly": rec["hidden_risk_from_quarterly"],
            "tokens_per_month": rec.get("tokens_per_month"), "dims": dims, "problems": rec["problems"]}


def existing_sessions() -> set[str]:
    idx = ROOT / "index.jsonl"
    if not idx.is_file():
        return set()
    return {json.loads(l)["game_id"].split("_")[-1] for l in idx.read_text().splitlines() if l.strip()}


def save(rec: dict, source: str, label: str | None = None, extra: dict | None = None) -> dict:
    rec["source"], rec["label"] = source, label
    rec["logged_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    rec["game_id"] = f"{rec['logged_at'][:10]}_{source}_{rec['session_id']}"
    if extra:
        rec.update(extra)
    derive(rec)
    (ROOT / "games").mkdir(parents=True, exist_ok=True)
    (ROOT / "games" / f"{rec['game_id']}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
    with (ROOT / "index.jsonl").open("a") as fh:
        fh.write(json.dumps(index_line(rec), ensure_ascii=False) + "\n")
    return rec


# ---------- commands ----------

def ingest_log(path: Path, source: str, label: str | None = None, extra: dict | None = None,
               runner_folder: Path | None = None, force: bool = False) -> dict | None:
    if not force and path.stem in existing_sessions():
        return None
    rec = parse_text_log(path)
    if runner_folder is not None:
        enrich_from_runner(rec, runner_folder)
    return save(rec, source, label, extra)


def runner_folder_for(session_id: str) -> Path | None:
    for rep in (RUNNER / "outputs").glob("*/*/score_report.json"):
        try:
            if json.loads(rep.read_text()).get("session_id") == session_id:
                return rep.parent
        except json.JSONDecodeError:
            continue
    return None


def cmd_scan(_args) -> None:
    new = []
    done = existing_sessions()
    for log in sorted((RUNNER / "emulator_logs").glob("*.log")):
        if log.stem not in done:
            folder = runner_folder_for(log.stem)
            r = ingest_log(log, "agent", label=folder.parent.name if folder else None, runner_folder=folder)
            new.append(r)
    policies = {}
    for gj in BOT_RUNS.glob("*/games.jsonl"):
        for line in gj.read_text().splitlines():
            if line.strip():
                g = json.loads(line)
                policies[g["session_id"]] = {"bot": {"run": gj.parent.name, "policy": g.get("policy"),
                                                      "events": g.get("events")},
                                             "failure_reason_reported": (g.get("flags") or {}).get("failure_reason"),
                                             "final_status": g.get("final_status")}
    for log in sorted(BOT_RUNS.glob("*/server/server_logs/*.log")):
        if log.stem not in done and log.stem in policies:   # only finished bot games
            new.append(ingest_log(log, "bot", label=policies[log.stem]["bot"]["run"], extra=policies[log.stem]))
    for log in sorted(MANUAL_RAW.glob("*.log")):
        if log.stem not in done:
            new.append(ingest_log(log, "manual"))
    new = [r for r in new if r]
    print(f"ingested {len(new)} new game(s)")
    for r in new[-10:]:
        print(" ", index_line(r)["game_id"], r["months_survived"], r["quantitative_score"], "; ".join(r["problems"])[:100])


def cmd_summary(args) -> None:
    idx = ROOT / "index.jsonl"
    rows = [json.loads(l) for l in idx.read_text().splitlines() if l.strip()] if idx.is_file() else []
    if args.source:
        rows = [r for r in rows if r["source"] == args.source]
    if args.label:
        rows = [r for r in rows if (r.get("label") or "").startswith(args.label)]
    rows = rows[-args.last:] if args.last else rows
    if not rows:
        print("no games")
        return
    done = [r for r in rows if r["completed"]]
    print(f"games {len(rows)}  completed {len(done)} ({100 * len(done) // len(rows)}%)  "
          f"mean score {sum(r['score'] or 0 for r in rows) / len(rows):.1f}  "
          f"mean score completed {sum(r['score'] or 0 for r in done) / max(1, len(done)):.1f}")
    print("failures:", Counter((r["failure"] or "completed").split(" ")[0] for r in rows).most_common())
    print("problems:", Counter(p.split(" at ")[0].split(":")[0] for r in rows for p in r["problems"]).most_common(8))
    for r in rows[-15:]:
        print(f"  {r['game_id']:<50} {str(r['label'])[:18]:<18} m{r['months']:<3} {str(r['score']):<6} "
              f"{r['grades']:<9} {r['final_level']:<4} inc{r['incidents']} {(r['failure'] or '')[:30]}")


def cmd_show(args) -> None:
    path = next((ROOT / "games").glob(f"*{args.game_id}*.json"), None)
    if path is None:
        sys.exit("no such game")
    rec = json.loads(path.read_text())
    print(json.dumps({k: v for k, v in index_line(rec).items()}, indent=1, ensure_ascii=False))
    for d in rec["decisions"]:
        eff = " ".join(f"{k[:3]}{v:+g}" for k, v in d.get("deltas", {}).items())
        hr = f" HR{d['hidden_risk']:+d}" if d.get("hidden_risk") else ""
        print(f"M{d['month']:<3}{d['phase']:<7}{d['title'][:40]:<41}#{d.get('choice')} {str(d.get('chosen'))[:50]:<51}"
              f"{eff}{hr}  {d.get('note', '')[:60]}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("scan").set_defaults(fn=cmd_scan)
    p = sub.add_parser("ingest-log")
    p.add_argument("file", type=Path)
    p.add_argument("--source", default="manual", choices=["manual", "agent", "bot", "subagent"])
    p.add_argument("--label")
    p.add_argument("--player", help='who played, e.g. "claude-haiku, not official platform"')
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=lambda a: print(index_line(r) if (r := ingest_log(
        a.file, a.source, a.label, extra={"player": a.player} if a.player else None, force=a.force))
                                      else "already logged (use --force)"))
    p = sub.add_parser("ingest-run")
    p.add_argument("folder", type=Path)
    p.set_defaults(fn=lambda a: print(_ingest_run(a.folder)))
    p = sub.add_parser("summary")
    p.add_argument("--source")
    p.add_argument("--label")
    p.add_argument("--last", type=int)
    p.set_defaults(fn=cmd_summary)
    p = sub.add_parser("show")
    p.add_argument("game_id")
    p.set_defaults(fn=cmd_show)
    a = ap.parse_args()
    a.fn(a)


def _ingest_run(folder: Path):
    rep = json.loads((folder / "score_report.json").read_text())
    log = RUNNER / "emulator_logs" / f"{rep['session_id']}.log"
    r = ingest_log(log, "agent", label=folder.parent.name, runner_folder=folder, force=True)
    return index_line(r) if r else None


if __name__ == "__main__":
    main()
