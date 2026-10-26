"""Rule-based test bot for the career emulator (dev only, no model calls).

Plays dev games through the official MCP tools with simple fixed policies so we
can compare strategies cheaply. Results go to a JSONL file, one game per line.

    uv run python tools/bot/bot.py --out runs/bot --games 10 --policy safe --events first

Never part of solution/. Nothing it observes goes into a Skill.
"""

import argparse
import asyncio
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from mcp_game import Game  # noqa: E402

sys.path.insert(0, str(Path(__file__).parents[1] / "gamelog"))
import gamelog  # noqa: E402

GRADE_RE = re.compile(r"performance bonus \((\w)\)", re.I)
PROMO_RE = re.compile(r"Promotion notice[^\n]*", re.I)

HIW, SKILL, NET, DEFUSE, MENTAL, HEALTH, REPORT, RESERVE = (
    "High-intensity work",
    "Skill learning",
    "Network maintenance",
    "Defuse legacy risk",
    "Mental recovery",
    "Health recovery",
    "Prepare report materials",
    "Reserve energy",
)
KEY, REPORT_MGR, FIGHT, ROTATE, SHOWCASE, MENTOR, REPAIR, LAYLOW, NOMAIN = (
    "Apply for a key project",
    "Report results to your manager",
    "Fight for resources",
    "Apply for rotation",
    "Showcase results",
    "Build a mentorship",
    "Repair a key relationship",
    "Lay low",
    "No action",
)


def before_review(month: int) -> bool:
    """Quarter end whose actions are the last ones before a 6-month review."""
    return month % 6 == 3 or month % 6 == 0


def safe_points(s: dict) -> list[str]:
    """Three 1-point actions aimed at the lowest needs."""
    picks = []
    h, d = s["health"], s["dignity"]
    for _ in range(3):
        if h < 6:
            picks.append(HEALTH)
            h += 2
        elif d < 6:
            picks.append(MENTAL)
            d += 2
        elif s["network"] <= s["output"] and NET not in picks:
            picks.append(NET)
        elif h < 8:
            picks.append(HEALTH)
            h += 2
        else:
            picks.append(REPORT)
    return picks


# Each policy: energy(state, month, ctx) -> list of action names, main(state, month, ctx) -> name
def p_safe(s, m, ctx):
    return safe_points(s), KEY


def p_mentor(s, m, ctx):
    return safe_points(s), MENTOR


def p_skill(s, m, ctx):
    if s["health"] >= 6:
        return [SKILL, HEALTH], KEY
    return safe_points(s), KEY


def p_push(s, m, ctx):
    if before_review(m) and s["health"] >= 6 and s["dignity"] >= 5:
        return [HIW, REPORT], REPORT_MGR
    return safe_points(s), KEY


def p_report(s, m, ctx):
    """Output push using only 1-point actions before reviews."""
    if before_review(m):
        e = [REPORT, REPORT, REPORT] if min(s["health"], s["dignity"]) >= 6 else safe_points(s)
        return e, REPORT_MGR
    return safe_points(s), KEY


def p_defuse(s, m, ctx):
    q = m // 3
    if q % 2 == 0:
        return [DEFUSE, NET if s["health"] >= 6 else HEALTH], KEY
    return safe_points(s), KEY


def p_greedy(s, m, ctx):
    return [HIW, REPORT], FIGHT


def p_laylow(s, m, ctx):
    return safe_points(s), LAYLOW


def p_adaptive(s, m, ctx):
    """Closest to our Skill strategy: modes, review deadlines, risk control."""
    h, d = s["health"], s["dignity"]
    risk = ctx["risk"]
    last = ctx["grades"][-1] if ctx["grades"] else None
    if min(h, d) <= 3:
        e = [HEALTH if h <= d else MENTAL, HEALTH if h <= d else MENTAL, NET]
        return e, LAYLOW if h <= 4 else REPAIR
    if risk >= 2:
        return [DEFUSE, HEALTH if h < 8 else NET], LAYLOW if risk >= 3 else KEY
    if ctx["just_promoted"]:
        return [REPORT, NET, HEALTH if h < 8 else REPORT], KEY
    if before_review(m) or last in ("C", "D"):
        e = [REPORT, NET, HEALTH if h < 7 else REPORT]
        return e, REPORT_MGR
    if m >= 37:
        e = [DEFUSE, HEALTH if h < 8 else MENTAL] if risk > 0 else safe_points(s)
        return e, REPAIR if s["network"] < s["output"] else KEY
    if s["skill"] < min(s["network"], s["output"]) and h >= 7 and m > 6:
        return [SKILL, HEALTH], MENTOR
    return safe_points(s), KEY


def p_skillv1(s, m, ctx):
    """Mirror of solution/skills/quarterly-plan rules (v1), for testing them."""
    h, d, n, o, sk = s["health"], s["dignity"], s["network"], s["output"], s["skill"]
    sig = ctx["signal"]
    inc_recent = any(m - x <= 6 for x in ctx["incident_months"])
    last = ctx["grades"][-1] if ctx["grades"] else None
    deadline = m % 6 == 3
    risk = ctx["risk"]
    # energy
    if min(h, d) <= 4:
        e, hh, dd = [], h, d
        while len(e) < 3 and min(hh, dd) <= 5:
            if hh <= dd:
                e.append(HEALTH); hh += 2
            else:
                e.append(MENTAL); dd += 2
        e += [NET] * (3 - len(e))
    elif risk >= 2 or sig >= 2 or inc_recent:
        e = [DEFUSE, HEALTH if h < 8 else NET]
    elif ctx["just_promoted"]:
        e = [REPORT, NET, HEALTH if h < 8 else REPORT]
    elif deadline:
        e = [REPORT, NET, REPORT if min(h, d) >= 7 else (HEALTH if h <= d else MENTAL)]
    elif m > 12 and sk < min(n, o) and h >= 7:
        e = [SKILL, HEALTH]
    else:
        e = []
        lows = sorted((("n", n), ("o", o)), key=lambda x: x[1])
        for _ in range(3):
            if h < 8 and HEALTH not in e:
                e.append(HEALTH)
            elif d < 8 and MENTAL not in e:
                e.append(MENTAL)
            elif lows[0][0] == "n" and e.count(NET) < 2:
                e.append(NET)
            else:
                e.append(REPORT)
    # main
    if risk >= 3 or sig >= 3 or h <= 4:
        main = LAYLOW
    elif deadline or last in ("C", "D"):
        main = SHOWCASE if n > d + 10 else REPORT_MGR
    elif n <= 4 or d <= 4:
        main = REPAIR
    elif sk < 0.5 * min(n, o):
        main = ROTATE
    else:
        main = KEY
    return e, main


def p_skill_laylow(s, m, ctx):
    e, _ = p_skill(s, m, ctx)
    return e, LAYLOW


def p_alt(s, m, ctx):
    """Skill-style energy; main action alternates key project (build) and lay low (deadline quarter)."""
    e, _ = p_skill(s, m, ctx)
    return e, LAYLOW if m % 6 == 3 else KEY


def p_alt2(s, m, ctx):
    """As alt, but lay low in the build quarter and key project before the review."""
    e, _ = p_skill(s, m, ctx)
    return e, KEY if m % 6 == 3 else LAYLOW


def _v2(s, m, ctx, deadline_push: bool):
    """Skill rules v2 candidates: Skill learning + Health recovery as the default from month 9, key project main."""
    h, d, n = s["health"], s["dignity"], s["network"]
    sig = ctx["signal"]
    inc_recent = any(m - x <= 6 for x in ctx["incident_months"])
    risk = ctx["risk"]
    if min(h, d) <= 4:
        e, hh, dd = [], h, d
        while len(e) < 3 and min(hh, dd) <= 5:
            if hh <= dd:
                e.append(HEALTH); hh += 2
            else:
                e.append(MENTAL); dd += 2
        e += [NET] * (3 - len(e))
    elif risk >= 2 or sig >= 2 or inc_recent:
        e = [DEFUSE, HEALTH if h < 8 else NET]
    elif ctx["just_promoted"]:
        e = [REPORT, NET, HEALTH if h < 8 else REPORT]
    elif deadline_push and m % 6 == 3:
        e = [REPORT, NET, REPORT if min(h, d) >= 7 else (HEALTH if h <= d else MENTAL)]
    elif m >= 9 and h >= 6:
        e = [SKILL, HEALTH]
    else:
        e = safe_points(s)
    if risk >= 3 or sig >= 3 or h <= 4:
        main = LAYLOW
    elif n <= 4 or d <= 4:
        main = REPAIR
    else:
        main = KEY
    return e, main


def p_skillv4(s, m, ctx):
    """v2 with proactive risk control: Lay low as soon as any risk shows."""
    e, main = _v2(s, m, ctx, deadline_push=True)
    if main == KEY and (ctx["signal"] >= 1 or ctx["risk"] >= 1):
        main = LAYLOW
    return e, main


def p_skillv6(s, m, ctx):
    """v2 with a middle risk trigger for Lay low: R 2+, signal high or an incident in the last 6 months."""
    e, main = _v2(s, m, ctx, deadline_push=True)
    inc_recent = any(m - x <= 6 for x in ctx["incident_months"])
    if main == KEY and (ctx["risk"] >= 2 or ctx["signal"] >= 2 or inc_recent):
        main = LAYLOW
    return e, main


def p_skillv5(s, m, ctx):
    """v2 with endgame protection from month 39: defuse, recover, lay low."""
    e, main = _v2(s, m, ctx, deadline_push=True)
    if m >= 39 and min(s["health"], s["dignity"]) > 4:
        h, d = s["health"], s["dignity"]
        e = [DEFUSE, HEALTH if h <= d and h < 10 else (MENTAL if d < 10 else NET)]
        main = LAYLOW
    return e, main


def p_skillv7(s, m, ctx):
    """v6 with the state-based Skill-learning gate (Skills v3): after the opening quarters, Health 6+ and not
    lower than at the last quarter end, and no performance warning since then (risk warnings are handled above)."""
    e, main = p_skillv6(s, m, ctx)
    if e == [SKILL, HEALTH]:
        prev = ctx["quarters"][-1]["status"]["health"] if ctx["quarters"] else s["health"]
        if s["health"] < prev or ctx["perf_warning"]:
            e = safe_points(s)
    return e, main


def _v8(s, m, ctx, plateau=False, repair_on_fall=False):
    """Skills v4 quarterly rules: v7 energy, Lay low only on current risk evidence (latest remark high or an
    incident in the caution window; R alone no longer counts), key project by default before the first promotion
    unless Health is in the recovery band. Options: plateau (stalled stat treated as capped), repair_on_fall."""
    e, _ = p_skillv7(s, m, ctx)
    h, d, n = s["health"], s["dignity"], s["network"]
    prev = ctx["quarters"][-1]["status"] if ctx["quarters"] else None
    same_level = prev is not None and prev.get("level") == s.get("level")
    if plateau and same_level:
        stalled = {k for k in ("skill", "network", "output") if s[k] <= prev[k]}
        if "skill" in stalled and SKILL in e:
            e = [REPORT, NET, HEALTH if h < 8 else REPORT]
        if "network" in stalled and "output" not in stalled:
            e = [REPORT if a == NET else a for a in e]
        elif "output" in stalled and "network" not in stalled:
            e = [NET if a == REPORT else a for a in e]
    inc_recent = any(m - x <= 6 for x in ctx["incident_months"])
    if h <= 4:
        main = LAYLOW
    elif not ctx["promotions"]:
        main = KEY
    elif ctx["signal"] >= 2 or inc_recent:
        main = LAYLOW
    elif repair_on_fall:
        fell = prev is not None and same_level and n < prev["network"]
        main = REPAIR if fell or d <= 4 else KEY
    elif n <= 4 or d <= 4:
        main = REPAIR
    else:
        main = KEY
    return e, main


def p_skillv8(s, m, ctx):
    return _v8(s, m, ctx)


def p_skillv8a(s, m, ctx):
    return _v8(s, m, ctx, plateau=True)


def p_skillv8a2(s, m, ctx):
    """v8 with the stalled-stat rule, redirect target per review: once a growth stat has stopped rising at this
    level, the Energy meant for it goes to Health, Dignity and risk control instead (Skill learning -> Defuse)."""
    e, main = _v8(s, m, ctx)
    prev = ctx["quarters"][-1]["status"] if ctx["quarters"] else None
    if prev is None or prev.get("level") != s.get("level"):
        return e, main
    stalled = {k for k in ("skill", "network", "output") if s[k] <= prev[k]}
    h, d = s["health"], s["dignity"]
    recover = HEALTH if h <= d and h < 10 else (MENTAL if d < 10 else HEALTH)
    target = {SKILL: "skill", NET: "network", REPORT: "output"}
    out = []
    for a in e:
        if target.get(a) in stalled:
            out.append(DEFUSE if a == SKILL else recover)
        else:
            out.append(a)
    return out, main


def _stalled(s, ctx, stat: str) -> bool:
    """In-run detection only: the stat did not rise since the last quarter end at the same level."""
    prev = ctx["quarters"][-1]["status"] if ctx["quarters"] else None
    return prev is not None and prev.get("level") == s.get("level") and s[stat] <= prev[stat]


def p_skillv8d(s, m, ctx):
    """v8 plus the deadline top-up: in the deadline quarter, Energy goes first to whichever of Network and Output
    is not stalled (Network maintenance, Prepare report materials); leftover to risk or recovery."""
    e, main = _v8(s, m, ctx)
    h, d = s["health"], s["dignity"]
    if m % 6 != 3 or min(h, d) <= 4:
        return e, main
    top = [a for a, k in ((NET, "network"), (REPORT, "output")) if not _stalled(s, ctx, k)]
    inc_recent = any(m - x <= 6 for x in ctx["incident_months"])
    left = 3 - len(top)
    rest = []
    if left >= 2 and (ctx["signal"] >= 2 or inc_recent or ctx["risk"] >= 2):
        rest = [DEFUSE]
        left -= 2
    rest += [HEALTH if h <= d else MENTAL] * left
    return top + rest, main


def p_skillv8e(s, m, ctx):
    """v8 plus active Dignity protection before the first promotion: one Mental recovery whenever Dignity is
    below the top band, and story choices weigh Dignity higher (see DIGNITY_POLICIES)."""
    e, main = _v8(s, m, ctx)
    if not ctx["promotions"] and s["dignity"] < 8 and MENTAL not in e:
        for i in range(len(e) - 1, -1, -1):
            if e[i] in (REPORT, NET, HEALTH) and not (e[i] == HEALTH and s["health"] <= 5):
                e = e[:i] + [MENTAL] + e[i + 1:]
                break
    return e, main


def p_skillv8b(s, m, ctx):
    return _v8(s, m, ctx)  # story-choice change only: see PROTECT_LOW_POLICIES


def p_skillv8b2(s, m, ctx):
    return _v8(s, m, ctx)  # story-choice change only: see PROTECT_LOW_POLICIES, RISK_FIRST_POLICIES


def p_skillv8c(s, m, ctx):
    return _v8(s, m, ctx, repair_on_fall=True)


def p_skillv2(s, m, ctx):
    return _v2(s, m, ctx, deadline_push=True)


def p_skillv3(s, m, ctx):
    return _v2(s, m, ctx, deadline_push=False)


PLANNER = Path(__file__).resolve().parents[2] / "solution/skills/quarterly-plan/script/plan_quarter.py"
CODES = {"NM": NET, "PR": REPORT, "HR": HEALTH, "MR": MENTAL, "SL": SKILL, "DF": DEFUSE}
MAINS = {"KeyProject": KEY, "LayLow": LAYLOW, "Repair": REPAIR}
SIGNAL_NAMES = ("none", "low", "high", "crit")


def p_script(s, m, ctx):
    """scripts-v5: the quarterly plan comes from the Skill's plan_quarter.py, fed only what the agent would
    have (stats, notes of the last two quarter ends, grade and its month, risk ledger, observed limits)."""
    import subprocess  # noqa: PLC0415
    qs = ctx["quarters"]
    prev = qs[-1] if qs else None
    lvl = s.get("level")
    if ctx.get("limL") != lvl:
        ctx["lim"], ctx["limL"] = {}, lvl
    elif prev and prev["status"].get("level") == lvl:
        bought = {k for a, k in ((NET, "network"), (REPORT, "output"), (SKILL, "skill")) if a in prev["energy"]}
        if prev["main"] == KEY:
            bought |= {"skill", "network", "output"}
        for k in bought:
            if s[k] <= prev["status"][k]:
                ctx["lim"][k] = max(ctx["lim"].get(k, 0), prev["status"][k], s[k])
    for k in list(ctx["lim"]):
        if s[k] > ctx["lim"][k]:
            del ctx["lim"][k]

    def note(q):
        st = q["status"]
        return (f"H{st['health']},D{st['dignity']},S{st['skill']},N{st['network']},O{st['output']},"
                f"L{str(st.get('level', 1)).lstrip('L')}")

    inv = {v: k for k, v in CODES.items()}
    args = [f"M={m}", f"L={lvl}", f"H={s['health']}", f"D={s['dignity']}", f"S={s['skill']}",
            f"N={s['network']}", f"O={s['output']}", f"W={s['wealth']}", f"R={ctx['risk']}",
            f"sig={SIGNAL_NAMES[min(ctx['signal'], 3)]}", f"B={len(ctx['incident_months'])}",
            f"promos={len(ctx['promotions'])}"]
    if ctx["reviews"]:
        args += [f"G={ctx['reviews'][-1]['grade']}", f"GM={ctx['reviews'][-1]['month']}"]
    if ctx["incident_months"]:
        args.append(f"inc={ctx['incident_months'][-1]}")
    warned = [w for w, on in (("perf", ctx["perf_warning"]), ("risk", ctx.get("risk_warning"))) if on]
    if warned:
        args.append(f"warn={','.join(warned)}")
    if prev:
        args += [f"q1={note(prev)}", f"lastE={','.join(inv[a] for a in prev['energy'] if a in inv)}"]
    if len(qs) > 1:
        args.append(f"q2={note(qs[-2])}")
    for name, key, stat in ((HEALTH, "hg", "Health"), (MENTAL, "dg", "Dignity")):
        c = find_choice(ctx.get("energy_choices") or [], name)
        gain = ((c or {}).get("status_updates") or {}).get(stat)
        if gain:
            args.append(f"{key}={int(gain)}")
    if ctx["lim"]:
        short = {"skill": "S", "network": "N", "output": "O"}
        args += [f"lim={','.join(short[k] + str(v) for k, v in ctx['lim'].items())}", f"limL={lvl}"]
    out = subprocess.run([sys.executable, str(PLANNER), *args], capture_output=True, text=True, timeout=10).stdout
    ctx.setdefault("script_lines", []).append({"month": m, "args": args, "out": out.strip()})
    fields = dict(p.split("=", 1) for p in out.split(" WHY=")[0].split() if "=" in p)
    if "ENERGY" not in fields:  # script error: fall back to the v4.1 rules
        return p_skillv8d(s, m, ctx)
    energy = [CODES[c] for c in fields["ENERGY"].split(",") if c in CODES]
    return energy, MAINS.get(fields.get("MAIN"), KEY)


POLICIES = {
    "script": p_script,
    "skillv8": p_skillv8,
    "skillv8a": p_skillv8a,
    "skillv8a2": p_skillv8a2,
    "skillv8b": p_skillv8b,
    "skillv8c": p_skillv8c,
    "skillv8d": p_skillv8d,
    "skillv8e": p_skillv8e,
    "skillv8b2": p_skillv8b2,
    "skillv7": p_skillv7,
    "skillv6": p_skillv6,
    "skillv4": p_skillv4,
    "skillv5": p_skillv5,
    "skillv2": p_skillv2,
    "skillv3": p_skillv3,
    "skill_laylow": p_skill_laylow,
    "alt": p_alt,
    "alt2": p_alt2,
    "skillv1": p_skillv1,
    "safe": p_safe,
    "mentor": p_mentor,
    "skill": p_skill,
    "push": p_push,
    "report": p_report,
    "defuse": p_defuse,
    "greedy": p_greedy,
    "laylow": p_laylow,
    "adaptive": p_adaptive,
}


RISKY = ("quiet", "hide", "hiding", "cover", "sign it", "skip", "ignore", "later", "bury", "blame", "praise on thick",
         "flatter", "gossip", "shortcut", "without telling", "pretend", "fudge", "inflate", "patch", "workaround",
         "sneak", "take the credit", "vague", "good news", "nod", "delay", "put off", "leave it", "let it slide",
         "favour", "off the record", "just ship", "hit back", "cold shoulder", "lock", "story round", "entertainment")
SOUND = ("honest", "transparent", "flag", "escalate", "document", "raise", "clarify", "fix", "root cause", "plan",
         "timeline", "facts", "test", "check", "openly", "joint", "invite", "help", "learn", "truth", "fair",
         "conclusion", "risk and", "directly but politely", "steer", "support", "limit", "only those")
TIRING = ("weekend", "overnight", "all night", "late", "extra hours", "push through", "evening")
PASSIVE = ("silent", "freeze", "say nothing", "almost nothing", "keep sharing", "give in")


def heuristic_score(c: dict, status: dict) -> float:
    t = c["action"].lower()
    s = 2 * sum(w in t for w in SOUND) - 3 * sum(w in t for w in RISKY) - sum(w in t for w in PASSIVE)
    if status["health"] <= 5:
        s -= 2 * sum(w in t for w in TIRING)
    return s


def heuristic_choice(choices: list[dict], status: dict) -> dict:
    """Crude stand-in for an LLM reading option cues (dev bot only)."""
    return max(choices, key=lambda c: heuristic_score(c, status))


# Dev-only proxy for "a warning about performance" in the monthly messages (bot only, never in solution/).
PERF_WARN = ("output is thin", "dropped a few balls", "fell short")
HR_LEVELS = (("doing all right", 0), ("some risk lately", 1), ("piled up", 2), ("on your own", 2),
             ("about to go off", 3))
DELTA_RE = re.compile(r"\b(Health|Dignity|Skill|Network|Output|Wealth) ([+-]\d+(?:\.\d+)?)")
KB: dict[str, dict] = {}


def hr_level(text: str) -> int | None:
    for key, lvl in HR_LEVELS:
        if key in text:
            return lvl
    return None


def value(delta: dict, s: dict) -> float:
    """State-dependent worth of a stat change (bot only)."""
    w = {"Health": 3 if s["health"] <= 4 else 1.2, "Dignity": 3 if s["dignity"] <= 3 else 0.8,
         "Skill": 1.0, "Network": 3 if s["network"] <= 2 else 1.0, "Output": 1.5,
         "Wealth": 4 if s["wealth"] <= 1 else 1.0}
    v = sum(w[k] * x for k, x in delta.items() if k in w)
    if s["health"] + delta.get("Health", 0) <= 1:
        v -= 50
    return v


# Policies that weigh Dignity higher in story choices before the first promotion.
DIGNITY_POLICIES = {"skillv8e"}

# Policies that, before the first promotion, avoid story options that cost the lower of Network and Output.
# skillv8b2 applies it only after a risk filter (as event-choice does: risk filter first, then preferences).
PROTECT_LOW_POLICIES = {"skillv8b", "skillv8b2"}
RISK_FIRST_POLICIES = {"skillv8b2"}


def learned_choice(choices: list[dict], status: dict, protect_low: bool = False, risk_first: bool = False,
                   dignity_boost: bool = False) -> dict:
    low = "Network" if status["network"] <= status["output"] else "Output"

    def score(c):
        k = KB.get(c["action"])
        if not k or not k["n"]:
            return heuristic_score(c, status)
        mean = {s: v / k["n"] for s, v in k["delta"].items()}
        risk = k["risk"] / k["rn"] if k["rn"] else 0
        penalty = 20 if protect_low and mean.get(low, 0) < 0 else 0
        if dignity_boost and status["dignity"] < 10:
            penalty -= 1.7 * mean.get("Dignity", 0)  # Dignity weighs 2.5 instead of 0.8
        return value(mean, status) - 6 * risk - penalty

    if risk_first:
        def risk_of(c):
            k = KB.get(c["action"])
            return k["risk"] / k["rn"] if k and k.get("rn") else 0.0
        lowest = min(risk_of(c) for c in choices)
        choices = [c for c in choices if risk_of(c) <= lowest + 0.05]
    return max(choices, key=score)


def find_choice(choices: list[dict], name: str) -> dict | None:
    for c in choices:
        if c["action"].lower().startswith(name.lower()):
            return c
    return None


def phase_of(o: dict) -> str:
    ev = o.get("current_event") or {}
    if "remaining_energy" in ev:
        return "energy"
    if ev.get("max_selections") == 1 and any("status_updates" in c for c in o.get("choices", [])):
        return "main"
    return "story"


async def play(g: Game, policy: str, events: str, rng: random.Random, learn: bool = False) -> dict:
    sid = await g.new_game()
    pol = POLICIES[policy]
    rec = {"policy": policy, "events": events, "session_id": sid, "quarters": [], "grades": [], "promotions": [],
           "event_texts": [], "risk_from_actions": 0, "story_decisions": 0, "errors": 0, "reviews": []}
    ctx = {"risk": 0, "grades": rec["grades"], "just_promoted": False, "plan": None, "signal": 0,
           "incident_months": [], "quarters": rec["quarters"], "perf_warning": False,
           "promotions": rec["promotions"], "reviews": rec["reviews"]}
    last_obs = None
    month_choices: list[str] = []
    cur_month, prev_level = 1, 0
    rec["hr_levels"] = []
    for _ in range(3000):
        o = await g.observe(sid)
        cs = o.get("current_state") or {}
        flags = cs.get("simulation_flags") or {}
        if o.get("events"):
            txt = o["events"]
            m = cs.get("time", {}).get("current_month")
            before = ((last_obs or {}).get("current_state") or {}).get("status")
            for gr in GRADE_RE.findall(txt):
                rec["grades"].append(gr)
                rec.setdefault("reviews", []).append({"month": m, "grade": gr, "before": before,
                                                      "after": cs.get("status"), "risk": ctx["risk"],
                                                      "hr": rec["hr_levels"][-3:]})
            for p in PROMO_RE.findall(txt):
                rec["promotions"].append({"month": m, "text": p, "before": before, "after": cs.get("status")})
                ctx["just_promoted"] = True
            lvl_now = hr_level(txt)
            if lvl_now is not None:
                ctx["signal"] = lvl_now
                if lvl_now >= 1:
                    ctx["risk_warning"] = True  # an HR message naming risk: the agent's "risk" warning
            if any(k in txt.lower() for k in PERF_WARN):
                ctx["perf_warning"] = True
            if "landmines" in txt.lower():
                ctx["incident_months"].append(m)
            for line in [ln.strip() for ln in txt.split("\n") if ln.strip()]:
                if not line.startswith("Monthly base salary") and "doing all right" not in line:
                    rec["event_texts"].append({"month": m, "text": line[:300]})
        m_now = (cs.get("time") or {}).get("current_month", cur_month)
        if m_now != cur_month:
            lvl = hr_level(o.get("events") or "")
            if lvl is not None:
                rec["hr_levels"].append((m_now, lvl))
                if learn and month_choices:
                    share = (lvl - prev_level) / len(month_choices)
                    for a in month_choices:
                        k = KB.setdefault(a, {"n": 0, "delta": {}, "risk": 0.0, "rn": 0})
                        k["risk"] += share
                        k["rn"] += 1
                prev_level = lvl
            month_choices, cur_month = [], m_now
        if flags.get("alive") is False or flags.get("failed"):
            rec["end_observe"] = o
            break
        last_obs = o
        status, month = cs["status"], cs["time"]["current_month"]
        ph = phase_of(o)
        choices = o["choices"]
        if ph == "energy":
            if ctx["plan"] is None:
                ctx["energy_choices"] = choices
                energy, main = pol(status, month, ctx)
                ctx["plan"] = {"energy": list(energy), "main": main}
                rec["quarters"].append({"month": month, "status": dict(status), "energy": list(energy), "main": main})
            plan = ctx["plan"]["energy"]
            want = plan.pop(0) if plan else RESERVE
            c = find_choice(choices, want)
            if c is None or c.get("energy_cost", 0) > (o["current_event"].get("remaining_energy") or 0):
                c = find_choice(choices, RESERVE)
        elif ph == "main":
            want = ctx["plan"]["main"] if ctx["plan"] else KEY
            c = find_choice(choices, want) or find_choice(choices, NOMAIN)
            ctx["plan"] = None
            ctx["just_promoted"] = False
            ctx["perf_warning"] = False
            ctx["risk_warning"] = False
        else:
            rec["story_decisions"] += 1
            if events == "first":
                c = choices[0]
            elif events == "heuristic":
                c = heuristic_choice(choices, status)
            elif events == "learned":
                c = learned_choice(choices, status,
                                   protect_low=policy in PROTECT_LOW_POLICIES and not rec["promotions"],
                                   risk_first=policy in RISK_FIRST_POLICIES and not rec["promotions"],
                                   dignity_boost=policy in DIGNITY_POLICIES and not rec["promotions"])
            else:
                c = rng.choice(choices)
        if ph in ("energy", "main"):
            delta = (c.get("status_updates") or {}).get("HiddenRisk", 0)
            ctx["risk"] = max(0, ctx["risk"] + delta)
            rec["risk_from_actions"] += delta
        r = await g.act(sid, c["choice"], f"bot {policy}")
        if r.get("success") and ph == "story" and learn:
            month_choices.append(c["action"])
            for e in (await g.logs(sid, 3)).get("entries", [])[::-1]:
                msg = e.get("message", "")
                if e.get("entry_type") == "action" and c["action"][:60] in msg:
                    k = KB.setdefault(c["action"], {"n": 0, "delta": {}, "risk": 0.0, "rn": 0})
                    k["n"] += 1
                    after = msg.split(c["action"][:60], 1)[1]
                    for stat, x in DELTA_RE.findall(after.split("Notes:")[0]):
                        k["delta"][stat] = k["delta"].get(stat, 0) + float(x)
                    break
        if not r.get("success"):
            err = str(r.get("error") or "")
            if err.startswith("GAME OVER"):
                rec["game_over_error"] = err
                rec["end_observe"] = await g.observe(sid)
                break
            rec["errors"] += 1
    end = rec.get("end_observe") or last_obs or {}
    cs = end.get("current_state") or {}
    rec["final_time"] = cs.get("time")
    rec["final_status"] = cs.get("status")
    rec["flags"] = cs.get("simulation_flags")
    rec["months"] = (cs.get("time") or {}).get("current_month")
    rec["script_lines"] = ctx.get("script_lines", [])
    rec["end_payload_keys"] = sorted(k for k in end if k not in ("current_state",))
    return rec


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--games", type=int, default=5)
    ap.add_argument("--policy", choices=sorted(POLICIES), default="safe")
    ap.add_argument("--events", choices=["first", "random", "heuristic", "learned"], default="first")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--kb", type=Path, help="option knowledge base (JSON); loaded, updated and saved")
    ap.add_argument("--freeze", action="store_true", help="load --kb but do not update or save it")
    ap.add_argument("--one", metavar="GAME_ID",
                    help="play a single game in --out and print its record as one JSON line (used by experiments.py)")
    args = ap.parse_args()
    rng = random.Random(args.seed)
    args.out.mkdir(parents=True, exist_ok=True)
    if args.one:
        if args.kb and args.kb.is_file():
            KB.update(json.loads(args.kb.read_text()))
        async with Game(args.out / "server") as g:
            rec = await play(g, args.policy, args.events, rng, learn=False)
        rec["game_id"] = args.one
        print(json.dumps(rec), flush=True)
        return
    results = args.out / "games.jsonl"
    if args.kb and args.kb.is_file():
        KB.update(json.loads(args.kb.read_text()))
    learn = bool(args.kb) and not args.freeze
    for i in range(args.games):
        try:
            async with Game(args.out / "server") as g:
                rec = await play(g, args.policy, args.events, rng, learn=learn)
        except (asyncio.TimeoutError, TimeoutError) as exc:
            print(f"game {i}: tool call timed out ({exc!r}), skipped", flush=True)
            continue
        if learn:
            args.kb.write_text(json.dumps(KB))
        with results.open("a") as fh:
            fh.write(json.dumps(rec) + "\n")
        log = args.out / "server" / "server_logs" / f"{rec['session_id']}.log"
        if log.is_file():
            gamelog.ingest_log(log, "bot", label=args.out.name, extra={
                "bot": {"run": args.out.name, "policy": args.policy, "events": args.events},
                "failure_reason_reported": (rec.get("flags") or {}).get("failure_reason"),
                "final_status": rec.get("final_status")})
        print(f"{args.policy}/{args.events} #{i}: months={rec['months']} flags={rec['flags']} "
              f"grades={''.join(rec['grades'])} promos={len(rec['promotions'])} risk={rec['risk_from_actions']} "
              f"final={rec['final_status']}", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
