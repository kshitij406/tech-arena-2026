"""Quarter-end planner for the quarterly-plan Skill.

Reads key=value arguments (state the agent already has from observe and its
notes), prints one plan line. Standard library only: no file, network,
environment or subprocess access. Every band below is our own safety margin on
the published scales, not a simulation threshold.

Example:
    python3 plan_quarter.py M=9 L=1 H=8 D=9 S=5 N=3 O=3 G=C GM=6 R=0 sig=low B=0 q1=H8,D9,S5,N3,O2,L1

Keys (all optional except M, H, D, S, N, O):
    M month, L level, E Energy (default 3), W wealth (unused), dur months at level (unused)
    G last grade (S/A/B/C/D or -), GM month that grade arrived
    R risk total, sig latest risk signal (none/low/high/crit), B incidents, inc month of last incident
    warn warnings since the last quarter end (comma list of health,dignity,risk,perf,rel,money)
    promos promotions so far (default: L-1)
    q1, q2 notes of the last and the previous quarter end, e.g. H8,D9,S5,N3,O2,L1
    lastE Energy codes bought at the last quarter end, e.g. PR,NM,HR
    lim observed limits at this level, e.g. S9,N3 (a stat that did not rise after a spend on it)
    limL level the limits were seen at (default: L)
    hg, dg Health and Dignity gain shown for one recovery point (default 1)
Codes: NM Network maintenance, PR Prepare report materials, HR Health recovery,
MR Mental recovery, SL Skill learning, DF Defuse legacy risk.
"""

import sys

COST = {"SL": 2, "DF": 2, "NM": 1, "PR": 1, "HR": 1, "MR": 1}
LOW_BAND, SAFE_BAND, GOOD_BAND = 4, 5, 8  # our margins on the 0 to 10 wellbeing scale
SIGNALS = ("none", "low", "high", "crit")


def num(text):
    """'L2', 'M9' or '9' -> 9 (a letter prefix copied from a note is allowed)."""
    return int(str(text).strip().lstrip("LMlm") or "x")


ABSENT = ("", "-", "none", "n/a", "na", "?")


def stats(text):
    """'H8,D9,S5,N3,O2,L1' -> {'H': 8, ...}; absent -> {}; unreadable parts are skipped."""
    out = {}
    if str(text or "").strip().lower() in ABSENT:
        return out
    for part in str(text).replace(" ", "").split(","):
        try:
            out[part[0].upper()] = num(part[1:])
        except (ValueError, IndexError):
            continue
    return out


def parse(argv):
    a = {}
    for tok in argv:
        if "=" not in tok:
            raise ValueError(f"expected key=value, got {tok!r}")
        k, v = tok.split("=", 1)
        a[k.strip()] = v.strip()
    for k in ("M", "H", "D", "S", "N", "O"):
        if k not in a:
            raise ValueError(f"missing {k}")
    s = {k: num(a[k]) for k in ("M", "H", "D", "S", "N", "O")}
    s["ignored"] = []

    def opt(key, read, default):
        """An optional key: absent or unreadable values fall back to the default (unreadable ones are reported)."""
        raw = a.get(key, "")
        if raw.lower() in ABSENT:
            return default
        try:
            return read(raw)
        except (ValueError, IndexError):
            s["ignored"].append(key)
            return default

    s["L"] = opt("L", num, 1)
    s["E"] = opt("E", num, 3)
    s["G"] = opt("G", lambda v: v.upper()[0] if v.upper()[0] in "SABCD" else num("x"), "-")
    s["GM"] = opt("GM", num, None)
    s["R"] = max(0, opt("R", num, 0))
    s["sig"] = a.get("sig", "none").lower() or "none"
    if s["sig"] not in SIGNALS:
        raise ValueError(f"sig must be one of {SIGNALS}")
    s["B"] = opt("B", num, 0)
    s["inc"] = opt("inc", num, None)
    s["warn"] = {w for w in a.get("warn", "").lower().split(",") if w not in ABSENT}
    s["promos"] = opt("promos", num, s["L"] - 1)
    s["q1"], s["q2"] = stats(a.get("q1")), stats(a.get("q2"))
    s["lastE"] = {c for c in a.get("lastE", "").upper().split(",") if c.lower() not in ABSENT}
    s["lim"] = stats(a.get("lim")) if opt("limL", num, s["L"]) == s["L"] else {}
    s["hg"], s["dg"] = max(1, opt("hg", num, 1)), max(1, opt("dg", num, 1))
    return s


def plan(s):
    m, h, d = s["M"], s["H"], s["D"]
    q1, q2, lim = s["q1"], s["q2"], s["lim"]
    why = []

    # Review calendar: first review 6 months in; then 6 months after the last grade.
    next_rev = (s["GM"] + 6) if s["GM"] else 6
    deadline = next_rev - m <= 3
    final = next_rev > 48
    weak = s["G"] in ("C", "D")
    after_d = s["G"] == "D"

    # Risk position.
    in_window = s["inc"] is not None and m // 3 - (s["inc"] - 1) // 3 <= 2
    risk_now = s["sig"] in ("high", "crit") or in_window

    def falling(k):
        return k in q1 and k in q2 and s[k] < q1[k] < q2[k]

    # Mode: REC only on Health, Dignity or risk, never on a grade.
    rec = None
    if h <= LOW_BAND:
        rec = f"H{h}"
    elif d <= LOW_BAND:
        rec = f"D{d}"
    elif falling("H"):
        rec = "H-"
    elif falling("D"):
        rec = "D-"
    elif risk_now:
        rec = "risk"
    elif s["warn"] & {"health", "dignity", "risk"}:
        rec = "warn-" + sorted(s["warn"] & {"health", "dignity", "risk"})[0]
    hd_rec = rec is not None and rec != "risk" and not rec.startswith("warn-risk")
    not_falling = h >= q1.get("H", h) and d >= q1.get("D", d)
    if rec:
        mode = f"REC({rec})"
    elif min(h, d) >= 7 and not_falling and s["sig"] in ("none", "low") and s["B"] == 0 and deadline:
        mode = "PUSH"
    else:
        mode = "BAL"

    def below(k):
        """Still below its observed limit at this level (no limit seen counts as below)."""
        return k not in lim or s[k] < lim[k]

    capped = not any(below(k) for k in "SNO")
    budget = s["E"]
    out = []
    sim = {"H": h, "D": d}

    def add(code):
        nonlocal budget
        if COST[code] <= budget:
            out.append(code)
            budget -= COST[code]
            if code == "HR":
                sim["H"] = min(10, sim["H"] + s["hg"])
            elif code == "MR":
                sim["D"] = min(10, sim["D"] + s["dg"])
            return True
        return False

    def recover():
        """Recovery for the lower of Health and Dignity; NM if both are full."""
        if min(sim["H"], sim["D"]) >= 10:
            return add("NM")
        return add("HR" if sim["H"] <= sim["D"] else "MR")

    def spare():
        """A leftover point: a growth stat still below its limit, else wellbeing."""
        if below("O"):
            return add("PR")
        if below("N"):
            return add("NM")
        return recover()

    def fill(step):
        while budget > 0 and step():
            pass

    # Weakest growth stat: least growth over the last two quarter ends; ties go to Output.
    base = q2 or q1
    grow = {k: s[k] - base.get(k, s[k]) for k in "SNO"}
    weakest = min(("O", "N", "S"), key=lambda k: grow[k])
    topup = [k for k in "NO" if below(k)]

    if final:
        why.append("last reviews done: risk and wellbeing")
        if (s["R"] >= 1 or s["sig"] != "none") and budget >= 2:
            add("DF")
        fill(recover)
    elif hd_rec:
        why.append(f"recover {rec}")
        # At least one point on the stat behind REC, then the lower one until both are above the band.
        add("HR" if rec[0] == "H" or rec == "warn-health" else "MR")
        while budget > 0 and min(sim["H"], sim["D"]) <= SAFE_BAND:
            recover()
        if deadline or after_d:
            for k in topup:
                add("NM" if k == "N" else "PR")
        fill(lambda: add("NM") if below("N") else spare())
    elif deadline or after_d:
        why.append("after D: review critical" if after_d else "deadline top-up")
        for k in topup:
            add("NM" if k == "N" else "PR")
        if budget >= 2 and (risk_now or s["R"] >= 2):
            add("DF")
        fill(lambda: add("PR") if weak and below("O") else recover())
    elif risk_now or s["R"] >= 2 or "risk" in s["warn"]:
        why.append("risk: defuse")
        add("DF")
        fill(lambda: add("HR") if sim["H"] < GOOD_BAND else (add("NM") if below("N") else recover()))
    elif q1 and s["L"] > q1.get("L", s["L"]):
        why.append("just promoted: rebuild")
        add("PR")
        add("NM")
        fill(lambda: add("HR") if sim["H"] < GOOD_BAND else add("PR"))
    elif (m > 6 and h >= 6 and h >= q1.get("H", h) and not s["warn"] & {"perf", "risk"}
          and below("S") and budget >= 3):
        why.append("build quarter: skill")
        add("SL")
        add("HR")
    else:
        why.append("capped: wellbeing" if capped else "steady")

        def steady():
            if sim["H"] < GOOD_BAND:
                return add("HR")
            if sim["D"] < GOOD_BAND:
                return add("MR")
            if weakest == "N" and below("N"):
                return add("NM")
            return spare()

        fill(steady)

    # Never two quarters running without Network maintenance (unless all went to recovery).
    if ("NM" not in s["lastE"] and s["lastE"] and "NM" not in out
            and not (hd_rec and all(c in ("HR", "MR") for c in out))):
        for i in range(len(out) - 1, -1, -1):
            if COST[out[i]] == 1:
                out[i] = "NM"
                why.append("NM rule")
                break

    # Main action (first match wins); Health as observed before this quarter's Energy.
    if h <= LOW_BAND:
        main = "LayLow"
    elif s["promos"] == 0:
        main = "KeyProject"
    elif risk_now:
        main = "LayLow"
    elif final:
        main = "LayLow" if s["R"] >= 1 else "Repair"
    elif (s["N"] <= LOW_BAND or rec == f"D{d}" or rec == "D-") and not (deadline and weak):
        main = "Repair"
    else:
        main = "KeyProject"

    return (f"MODE={mode} nextRev=M{next_rev} DEADLINE={'yes' if deadline else 'no'} "
            f"TOPUP={','.join('Network' if k == 'N' else 'Output' for k in topup) if deadline or after_d else '-'} "
            f"ENERGY={','.join(out) or '-'} MAIN={main} WHY={'; '.join(why)[:80]}"
            + (f" IGNORED={','.join(s['ignored'])}" if s["ignored"] else ""))


def main(argv):
    try:
        print(plan(parse(argv)))
        return 0
    except (ValueError, KeyError, IndexError) as exc:
        print(f"ERROR={exc} (use the fallback rules this quarter end; run the planner again at the next one)")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
