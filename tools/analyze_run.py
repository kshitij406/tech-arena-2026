"""Summarise one local run of the career simulation agent.

Reads only our own run outputs: ``events-*.jsonl`` and ``score_report.json`` in a
run folder (``.career_sim_runner/career_emu/outputs/<team>/<timestamp>/``).

    python3 tools/analyze_run.py <run_folder> [--price-in 0.05] [--price-out 0.45]

Prices are USD per million tokens.
"""

import argparse
import json
import re
import statistics as st
import sys
from collections import Counter
from pathlib import Path

GAME_PREFIX = "mcp_career-emulator-engine_"
GRADE_RE = re.compile(r"performance bonus \((\w)\)", re.I)
PROMO_RE = re.compile(r"Promotion notice[^\n]*", re.I)
ROUTINE = ("Monthly base salary", "doing all right", "Half-year performance bonus")
STAT_KEYS = ("health", "dignity", "skill", "network", "output", "wealth", "level")


def node_of(rec: dict) -> dict:
    payload = rec.get("payload") or {}
    if "tool_call" in payload:
        return payload
    delta = payload.get("delta")
    return delta if isinstance(delta, dict) else payload


def result_json(node: dict) -> dict | None:
    raw = node.get("raw_output")
    if not isinstance(raw, dict):
        return None
    res = raw.get("result")
    if isinstance(res, dict):
        return res
    if isinstance(res, str):
        try:
            out = json.loads(res)
        except json.JSONDecodeError:
            return None
        return out if isinstance(out, dict) else None
    return None


def call_args(node: dict) -> dict:
    args = (node.get("tool_call") or {}).get("arguments", "{}")
    if isinstance(args, dict):
        return args
    try:
        return json.loads(args)
    except (json.JSONDecodeError, TypeError):
        return {}


def phase_of(obs: dict) -> str:
    ev = obs.get("current_event") or {}
    if "remaining_energy" in ev:
        return "energy"
    if ev.get("max_selections") == 1 and any("status_updates" in c for c in obs.get("choices", [])):
        return "main"
    return "story"


def analyse(folder: Path, price_in: float, price_out: float) -> None:
    events_files = sorted(folder.glob("events-*.jsonl"))
    report_path = folder / "score_report.json"
    report = json.loads(report_path.read_text()) if report_path.is_file() else {}
    if not events_files and not report:
        sys.exit(f"No events-*.jsonl or score_report.json in {folder}")

    tool_counts: Counter = Counter()
    usages: list[dict] = []
    finals = 0
    prev_kind = None
    last_obs: dict | None = None
    final_obs: dict | None = None
    quarters: list[tuple[int, dict]] = []
    seen_quarter: set[int] = set()
    grades, promos, warnings = [], [], []
    risk_total = 0
    risk_steps: list[tuple[int, str, int]] = []
    action_errors: list[str] = []
    notes: list[str] = []
    consecutive_obs = max_consecutive_obs = 0
    pending_choice: dict[str, int] = {}

    for path in events_files:
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            if "delta_kind" in (rec.get("payload") or {}):
                continue  # the runner logs each tool event twice; skip the stream-delta copy
            kind = rec.get("kind")
            repeat_final = kind == "frame_final" and prev_kind == "frame_final"  # each turn end is written twice
            prev_kind = kind
            if kind == "usage":
                usages.append(rec.get("usage") or {})
            elif kind == "frame_final":
                finals += not repeat_final
            elif kind == "tool_call":
                node = node_of(rec)
                name = str((node.get("tool_call") or {}).get("name", ""))
                tool_counts[name.removeprefix(GAME_PREFIX)] += 1
                if name.endswith("take_action"):
                    args = call_args(node)
                    notes.append(str(args.get("notes", "")))
                    call_id = str((node.get("tool_call") or {}).get("tool_call_id", ""))
                    pending_choice[call_id] = int(args.get("choice", 0) or 0)
                    if last_obs is not None and phase_of(last_obs) in ("energy", "main"):
                        for c in last_obs.get("choices", []):
                            if c.get("choice") == args.get("choice"):
                                d = (c.get("status_updates") or {}).get("HiddenRisk", 0)
                                if d:
                                    risk_total += d
                                    month = last_obs["current_state"]["time"]["current_month"]
                                    risk_steps.append((month, c.get("action", ""), d))
            elif kind == "tool_result":
                node = node_of(rec)
                name = str(node.get("tool_name", ""))
                data = result_json(node)
                if data is None:
                    continue
                if name.endswith("observe"):
                    consecutive_obs += 1
                    max_consecutive_obs = max(max_consecutive_obs, consecutive_obs)
                    cs = data.get("current_state") or {}
                    month = (cs.get("time") or {}).get("current_month")
                    text = data.get("events") or ""
                    grades += [(month, g) for g in GRADE_RE.findall(text)]
                    promos += [(month, p) for p in PROMO_RE.findall(text)]
                    for ln in (x.strip() for x in text.split("\n")):
                        if ln and not ln.startswith(ROUTINE) and not ln.startswith(("Promotion notice", "[Half-year")):
                            warnings.append((month, ln[:140]))
                    if phase_of(data) == "energy" and month not in seen_quarter:
                        seen_quarter.add(month)
                        quarters.append((month, dict(cs.get("status") or {})))
                    last_obs = data
                    final_obs = data
                elif name.endswith("take_action"):
                    consecutive_obs = 0
                    if data.get("success") is False:
                        action_errors.append(str(data.get("error", ""))[:120])

    # Ending and tokens
    end = (final_obs or {}).get("ending_score") or report.get("ending_score") or {}
    cs = (final_obs or {}).get("current_state") or {}
    flags = cs.get("simulation_flags") or {}
    months = end.get("survival_months") or (cs.get("time") or {}).get("current_month") or 0
    tu = report.get("token_usage") or {}
    tin = tu.get("input_tokens") or sum(int(u.get("input_tokens", 0) or 0) for u in usages)
    tout = tu.get("output_tokens") or sum(int(u.get("output_tokens", 0) or 0) for u in usages)
    total = tu.get("total_tokens") or (tin + tout)
    per_month = total / months if months else float("inf")
    eff = 100.0 if per_month <= 500_000 else max(0.0, 100 * (3_000_000 - per_month) / 2_500_000)
    if months and months < 48:
        eff = min(eff, 50.0)

    print(f"Run folder: {folder}")
    print(f"Months survived: {months}   completed: {end.get('completed')}   outcome: {end.get('outcome')}")
    print(f"Failure cause: {flags.get('failure_reason') or '-'}")
    print(f"quantitative_score: {end.get('quantitative_score')}   (exit code {report.get('play_exit_code')}, "
          f"termination {report.get('termination_reason')})")
    for d in end.get("dimensions", []):
        print(f"   {d.get('label', d.get('name')):<20} raw={d.get('raw_value'):<8} norm={d.get('normalized_score'):<6} "
              f"weighted={d.get('weighted_score')}")

    print("\nStats at each quarter end (start of the Energy phase):")
    print("   month " + " ".join(f"{k[:6]:>7}" for k in STAT_KEYS))
    for month, s in quarters:
        print(f"   {month:>5} " + " ".join(f"{str(s.get(k, '')):>7}" for k in STAT_KEYS))
    if cs.get("status"):
        print("   final " + " ".join(f"{str(cs['status'].get(k, '')):>7}" for k in STAT_KEYS))

    print(f"\nReview grades: {' '.join(f'M{m}:{g}' for m, g in grades) or '-'}")
    print(f"Promotions: {'; '.join(f'M{m} {p[:70]}' for m, p in promos) or '-'}")
    print(f"HiddenRisk from quarterly actions (game-reported): {risk_total:+d}  "
          f"{', '.join(f'M{m} {a} {d:+d}' for m, a, d in risk_steps) or ''}")
    print("Warnings and notable remarks:")
    for month, w in warnings[-25:]:
        print(f"   M{month}: {w}")

    print("\nAgent behaviour:")
    print(f"   tool calls: {dict(tool_counts)}")
    print(f"   take_action errors: {len(action_errors)} {Counter(action_errors).most_common(3)}")
    print(f"   max consecutive observe calls: {max_consecutive_obs}   turn ends (frame_final): {finals}")
    if notes:
        lens = [len(n.split()) for n in notes]
        print(f"   notes: {len(notes)}, words mean {st.mean(lens):.1f}, max {max(lens)}; last: {notes[-1][:160]}")

    print("\nTokens:")
    print(f"   input {tin:,}  output {tout:,}  total {total:,}  model calls {len(usages)}")
    if usages:
        ins = [int(u.get('input_tokens', 0) or 0) for u in usages]
        print(f"   input per call: first {ins[0]:,}  median {int(st.median(ins)):,}  last {ins[-1]:,}  max {max(ins):,}")
    print(f"   tokens per month: {per_month:,.0f}   token-efficiency score (this run): {eff:.1f}")
    cost = tin / 1e6 * price_in + tout / 1e6 * price_out
    print(f"   estimated cost: USD {cost:.2f} (at {price_in}/{price_out} per M)   reported: {tu.get('total_cost')}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path)
    ap.add_argument("--price-in", type=float, default=0.05)
    ap.add_argument("--price-out", type=float, default=0.45)
    a = ap.parse_args()
    analyse(a.folder, a.price_in, a.price_out)


if __name__ == "__main__":
    main()
