"""Slide content for the Round 2 video (Skills v5.4, tag round2-final).

All slide text lives here (plain Python strings with light HTML), so
tools/devtext_scan.py can check it. build.py renders it.

Content rules: no event titles, story or option text, or game-log quotes; no
game-internal values (stat limits, effect sizes, thresholds, months of specific
events). Aggregate results of our own experiments are allowed, labelled as ours.
Real panels (Skill text, the git diff, agent notes, charts) are re-rendered from
real files and logs; agent notes have stat values masked and story reasons blanked.
The chart data is in assets/data.json, with its source.
"""

import html
import json
from pathlib import Path

TEAM = "PHP Security"
FOOTER = "PHP Security · Career Survival Agent · Skills v5.4"
DATA = json.loads((Path(__file__).resolve().parent / "assets" / "data.json").read_text())


def heading(q, title, sub):
    return {"kind": "heading", "q": q, "title": title, "sub": sub}


def window(title, body, kind="editor"):
    """A window frame around real text: an editor (Skill file) or a terminal (git, notes)."""
    dots = '<span class="wd r"></span><span class="wd y"></span><span class="wd g"></span>'
    return f'<div class="win {kind}"><div class="wbar">{dots}<span class="wtitle">{html.escape(title)}</span></div><pre>{body}</pre></div>'


def esc(s):
    return html.escape(s, quote=False)


def editor_lines(lines):
    return "\n".join(esc(t) for t in lines)


def token_chart():
    """Input tokens per model call in one real local run (assets/data.json)."""
    t = DATA["tokens"]
    vals, step = t["values"], t["every"]
    w, h, left, bottom, top = 1060, 470, 120, 60, 20
    ymax = 300_000
    xs = [left + (i * step) / (t["calls"] - 1) * (w - left - 20) for i in range(len(vals))]
    xs[-1] = w - 20
    ys = [top + (1 - v / ymax) * (h - top - bottom) for v in vals]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    area = f"{left},{h - bottom} " + pts + f" {w - 20},{h - bottom}"
    grid = ""
    for v in (0, 100_000, 200_000, 300_000):
        y = top + (1 - v / ymax) * (h - top - bottom)
        grid += (f'<line x1="{left}" y1="{y:.0f}" x2="{w - 20}" y2="{y:.0f}" class="gl"/>'
                 f'<text x="{left - 14}" y="{y + 10:.0f}" class="ax" text-anchor="end">{v // 1000}k</text>')
    return (f'<svg class="chart" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{grid}'
            f'<polygon points="{area}" class="area"/><polyline points="{pts}" class="ln1"/>'
            f'<text x="{left}" y="{h - 14}" class="ax">first call</text>'
            f'<text x="{w - 20}" y="{h - 14}" class="ax" text-anchor="end">call {t["calls"]}, month 48</text></svg>')


def runs_chart():
    """Our local paid-run scores, one dot per run, with the mean as a bar."""
    r = DATA["runs"]
    w, h, left, bottom, top = 1000, 470, 110, 70, 20
    lo, hi = 40, 90
    def y(v):
        return top + (1 - (v - lo) / (hi - lo)) * (h - top - bottom)
    out = ""
    for v in (40, 50, 60, 70, 80, 90):
        out += f'<line x1="{left}" y1="{y(v):.0f}" x2="{w - 20}" y2="{y(v):.0f}" class="gl"/><text x="{left - 14}" y="{y(v) + 10:.0f}" class="ax" text-anchor="end">{v}</text>'
    groups = [("Round 1 version (v4.1)", r["v4.1"], 330, "c1"), ("Round 2 version (v5.4)", r["v5.4"], 730, "c2")]
    for name, vals, cx, c in groups:
        mean = sum(vals) / len(vals)
        out += f'<rect x="{cx - 110}" y="{y(mean):.0f}" width="220" height="{y(lo) - y(mean):.0f}" class="bar {c}"/>'
        for i, v in enumerate(vals):
            dx = (i - (len(vals) - 1) / 2) * 44
            out += f'<circle cx="{cx + dx:.0f}" cy="{y(v):.0f}" r="13" class="dot {c}"/>'
        out += f'<text x="{cx}" y="{h - 22}" class="ax" text-anchor="middle">{html.escape(name)}</text>'
    out += (f'<circle cx="{w - 300}" cy="{y(88):.0f}" r="13" class="dot pend"/>'
            f'<text x="{w - 276}" y="{y(88) + 10:.0f}" class="ax">{r["v5.4_pending"]} pending</text>')
    return f'<svg class="chart" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{out}</svg>'


def window_timeline():
    """The published calendar from the last quarter end to the review, with the window shaded."""
    w, h = 1680, 230
    x0, x1 = 80, 1600
    band0 = x0 + (x1 - x0) * 0.34
    return (f'<svg class="chart" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x="{band0:.0f}" y="40" width="{x1 - band0:.0f}" height="110" class="band"/>'
            f'<text x="{(band0 + x1) / 2:.0f}" y="105" class="bandt" text-anchor="middle">pre-review window: story choices protect Network and Output</text>'
            f'<line x1="{x0}" y1="150" x2="{x1}" y2="150" class="axis"/>'
            f'<circle cx="{x0}" cy="150" r="16" class="node"/><circle cx="{x1}" cy="150" r="16" class="node rev"/>'
            f'<text x="{x0}" y="205" class="lab" text-anchor="start">last quarter end: plan done</text>'
            f'<text x="{x1}" y="205" class="lab" text-anchor="end">review: promotion decided</text>'
            + "".join(f'<circle cx="{x0 + (x1 - x0) * f:.0f}" cy="150" r="9" class="ev"/>' for f in (0.12, 0.2, 0.42, 0.55, 0.63, 0.78, 0.9))
            + f'<text x="{x0 + (x1 - x0) * 0.16:.0f}" y="28" class="ax" text-anchor="middle">story events</text></svg>')


NOTES = "\n".join(
    esc(n).replace("(3mo) win no", '<b class="hl no">(3mo) win no</b>')
          .replace("(2mo) win yes", '<b class="hl yes">(2mo) win yes</b>')
          .replace("(1mo) win yes", '<b class="hl yes">(1mo) win yes</b>')
          .replace("(6mo) win no", '<b class="hl no">(6mo) win no</b>')
    for n in DATA["notes"])

DIFF = "\n".join([
    '<span class="dim">commit 15f8be2 · v5.4: numeric window, deadline-quarter clause removed</span>',
    '<span class="hunk">@@ state-assessment/SKILL.md · Step 5: review calendar @@</span>',
    esc(' 2. Before any grade has arrived: month 0 is the start, so the first'),
    esc('    review is due at month 6, not month 7. …'),
    '<span class="del">' + esc('-4. The deadline quarter is the last quarter end before nextRev:') + '</span>',
    '<span class="del">' + esc('-   push Output, not itself the pre-review window.') + '</span>',
    '<span class="add">' + esc('+4. The deadline quarter is the last quarter end before nextRev:') + '</span>',
    '<span class="add">' + esc('+   push Output.') + '</span>',
    esc('    Pre-review window (show the arithmetic): months to review =') ,
    esc('    nextRev minus the current month. Window = yes only when …'),
])

SLIDES = [
    # 1
    {"kind": "custom", "title": "", "html": """
<div class="hero">
  <div class="t-main">Career Survival Agent</div>
  <div class="t-line first">Team PHP Security · Kshitij and Rutvi · Round 2</div>
  <div class="t-line">JiuwenSwarm 0.2.4b3, single-agent mode · Skills v5.4</div>
</div>
<div class="tiles">
  <div class="tile"><b>48</b><span>months, one agent</span></div>
  <div class="tile"><b>4</b><span>Skills</span></div>
  <div class="tile"><b>5</b><span>official game tools</span></div>
  <div class="tile wide"><b>65.66 · 76.88 · V54C_SCORE</b><span>our local paid runs, mean V54_MEAN (not official) · Round 1 version: mean 65.4</span></div>
</div>
"""},
    # 2
    heading("Question 1", "How we designed the Skills", "Scoring first, then the decisions the agent really makes"),
    # 3
    {"kind": "custom", "title": "Start from the scoring", "html": """
<div class="cards two">
  <div class="card big"><div class="num">1</div><div>Survive all 48 months</div></div>
  <div class="card big"><div class="num">2</div><div>Then grow the career</div></div>
</div>
<p class="why">An early exit is scored at exit, and a version scores the mean of three runs.</p>
<div class="dims"><span class="flabel">Scored at the end (published):</span>
  <span class="chip">Career level</span><span class="chip">Wealth</span><span class="chip">Health &amp; dignity</span>
  <span class="chip">Skill</span><span class="chip">Risk control</span><span class="chip">Network</span><span class="chip pref">+ token efficiency</span>
</div>
"""},
    # 4
    {"kind": "custom", "title": "Four Skills, one shared judgement", "html": """
<div class="arch">
  <div class="box loop"><b>career-run-loop</b><span>routes each phase, keeps the note</span></div>
  <div class="arrow">&#8595;</div>
  <div class="box assess"><b>state-assessment</b><span>mode REC · BAL · PUSH · review calendar · window</span></div>
  <div class="split"><div class="arrow">&#8601;</div><div class="arrow">&#8600;</div></div>
  <div class="pair">
    <div class="box"><b>event-choice</b><span>story options, from text alone</span></div>
    <div class="box"><b>quarterly-plan</b><span>Energy and main action</span></div>
  </div>
</div>
<div class="filters"><span class="flabel">Filters first:</span>
  <span class="chip">Health</span><span class="sep">&#8594;</span><span class="chip">risk</span><span class="sep">&#8594;</span>
  <span class="chip">money</span><span class="sep">&#8594;</span><span class="chip">growth</span><span class="sep">&#8594;</span><span class="chip pref">preference</span>
</div>
"""},
    # 5
    {"kind": "custom", "title": "A Skill is a numbered procedure", "html": """
<div class="row2">
""" + window("solution/skills/event-choice/SKILL.md · v5.4", editor_lines([
        "2. Read every option and estimate its effect …",
        "3. Health filter. …",
        "4. Risk filter. Strike out every option with",
        "   a risk cue. …",
        "5. Money filter. …",
        "6. Growth filter (until your first promotion,",
        "   and in every pre-review window). Strike out",
        "   options that may cost Network or Output …",
        "7. Mode rule. …",
    ])) + """
  <div class="stack">
    <div class="card good"><div class="tag">New in v5.4</div><b>Pre-review window</b><p>Right before a review, protect Network and Output first.</p></div>
    <div class="card good"><div class="tag">New in v5.4</div><b>Boundary cue</b><p>Saying no often costs Network or Output: count it.</p></div>
  </div>
</div>
<p class="label">Real Skill text, abridged</p>
"""},
    # 6
    heading("Question 2", "What the logs showed, and what changed", "Where the first promotion is really decided"),
    # 7
    {"kind": "custom", "title": "The first promotion is decided late", "html": """
""" + window_timeline() + """
<div class="row2 tight">
  <div class="card bad"><div class="tag">Round 1 logs</div>The plan had Network and Output ready. One or two story choices that cost either were enough to miss the promotion.</div>
  <div class="card good"><div class="tag">Fix in v5.4</div>A pre-review window, worked out each turn and written in the note.</div>
</div>
"""},
    # 8
    {"kind": "custom", "title": "Making the window work: three tries", "html": """
<div class="steps4 short">
  <div class="card bad"><div class="tag">Try 1</div>In words: often marked wrongly</div>
  <div class="card"><div class="tag">Try 2</div>Arithmetic in every note</div>
  <div class="card bad"><div class="tag">Try 2 slips</div>Counted from month 1; a clause pulled the deadline quarter in</div>
  <div class="card good"><div class="tag">Try 3</div>Month 0 is the start; clause removed</div>
</div>
<div class="clear2">""" + window("git show 15f8be2 (abridged)", DIFF, "term") + """</div>
"""},
    # 9
    {"kind": "custom", "title": "Replay: watch the note", "html": """
""" + window("agent notes, local paid run v5.4-A, months 3 to 6", NOTES, "term wide") + """
<div class="row2 tight">
  <div class="card"><div class="tag">Next</div>Replay clip of the same run, months 3 to 6</div>
  <div class="card"><div class="tag">Watch</div>months to review, then <b>win yes</b> until the grade arrives</div>
</div>
<p class="label">Real notes · stat values masked (▒) · story reasons hidden (⋯)</p>
"""},
    # 10
    {"kind": "custom", "title": "Tried and dropped", "html": """
<div class="cards two cols">
  <div class="card bad"><div class="tag">Tried</div>
    <ul><li>Trend marks carried across quarters</li><li>A running count of risk reduction</li><li>A window that outranks everything</li></ul></div>
  <div class="card"><div class="tag">Mean words per note</div>
    <div class="hbar"><span class="hn">v5.4</span><span class="hb" style="width:""" + f'{DATA["note_words"]["v5.4"] / 45 * 100:.0f}' + """%"></span><span class="hv">""" + f'{DATA["note_words"]["v5.4"]:.0f}' + """</span></div>
    <div class="hbar"><span class="hn">with tracking</span><span class="hb bad" style="width:""" + f'{DATA["note_words"]["with state-tracking fields"] / 45 * 100:.0f}' + """%"></span><span class="hv">""" + f'{DATA["note_words"]["with state-tracking fields"]:.0f}' + """</span></div>
    <p>Not applied reliably, and every note is resent on every later call.</p></div>
</div>
<p class="label">Our development results</p>
"""},
    # 11
    {"kind": "custom", "title": "Judged on the average, not the best run", "html": """
<div class="row2">
""" + runs_chart() + """
  <div class="stack narrow">
    <div class="card"><div class="tag">Rule</div>Keep a change only when the mean over several runs says it helped.</div>
    <div class="card good"><div class="tag">Every run so far</div>completed all 48 months</div>
  </div>
</div>
<p class="label">Our local paid runs on the development game, not official scores · bar = mean</p>
"""},
    # 12
    heading("Question 3", "Scripts and reference files", "Every call resends the whole conversation"),
    # 13
    {"kind": "custom", "title": "Every call carries the whole history", "html": """
<div class="row2">
""" + token_chart() + """
  <div class="stack narrow">
    <div class="card"><div class="tag">So</div>A script call or a file read is another full call.</div>
    <div class="card"><div class="tag">One reference file</div><code>public_rules.md</code><p>Published tables, with a source. Read only if the handbook wasn't.</p></div>
  </div>
</div>
<p class="label">Our local paid run v5.4-A: input tokens per model call</p>
"""},
    # 14
    {"kind": "custom", "title": "A script fixes the wrong moment", "html": """
<div class="lanes">
  <div class="lane bad"><span class="dot">&#9679;</span><span class="step strong">Planner script</span><span class="sep">&#8594;</span>
    <span class="step">runs at quarter ends</span><span class="sep">&#8594;</span><span class="step">called and followed every time</span><span class="sep">&#8594;</span><span class="step">losses remained</span></div>
  <div class="lane good"><span class="dot">&#9679;</span><span class="step strong">Window in the note</span><span class="sep">&#8594;</span>
    <span class="step">every story choice</span><span class="sep">&#8594;</span><span class="step">arithmetic the model does itself</span><span class="sep">&#8594;</span><span class="step">no script needed</span></div>
</div>
<div class="tiles small">
  <div class="tile"><b>0</b><span>scripts in v5.4</span></div>
  <div class="tile"><b>1</b><span>reference file, unchanged</span></div>
  <div class="tile"><b>0</b><span>numbers from the dev game</span></div>
</div>
"""},
    # 15
    heading("Question 4", "How general and robust", "Kinds of options, numbers from the run, a calendar the game reports"),
    # 16
    {"kind": "custom", "title": "Options judged by kind, not by event", "html": """
<div class="chips">
  <span class="chip">Principled</span><span class="chip">Cooperative</span><span class="chip">Developing ability</span>
  <span class="chip">Effortful</span><span class="chip">Open delivery</span><span class="chip new">Boundary · new</span><span class="chip">Passive</span>
  <span class="chip">Hostile</span><span class="chip warn">Risky</span><span class="chip">Costs money</span>
</div>
<div class="clear2">""" + window("solution/skills/event-choice/SKILL.md · cue table (v5.4)", editor_lines([
        "| Boundary: declining a request, protecting rest or",
        "|   personal time, a polite \"not now\"",
        "|   → Health + or Dignity +; likely costs Network with",
        "|     the person turned down, or Output for the work put off",
    ])) + """</div>
<p class="label r">Real Skill text, wrapped · no event-specific logic</p>
"""},
    # 17
    {"kind": "custom", "title": "The window comes from the run", "html": """
<div class="flow calc">
  <span class="pill">last grade month (or 0)</span><span class="sep">+ 6 =</span><span class="pill">nextRev</span>
  <span class="sep">&#8722; current month =</span><span class="pill">months to review</span><span class="sep">&#8594;</span><span class="pill ok">win yes / no</span>
</div>
<div class="cards three">
  <div class="card"><div class="tag">No dataset months</div>If reviews moved, the window would move with them.</div>
  <div class="card"><div class="tag">Conventions written down</div>"Month 0 is the start", or the model picks its own.</div>
  <div class="card"><div class="tag">Rebuilds after a reset</div>The note carries the whole state.</div>
</div>
<p class="why">Weak point: the cue table is a prior. An option that acts against its wording is only found by measuring.</p>
"""},
    # 18
    heading("Question 5", "Agents and Skills", "What this round taught us"),
    # 19
    {"kind": "custom", "title": "Rules the agent follows, and rules it drops", "html": """
<div class="cards two cols">
  <div class="card good"><div class="tag">Followed</div>
    <ul><li>The window: a number in every note</li><li>Filters in fixed order</li><li>One game call per turn</li></ul></div>
  <div class="card bad"><div class="tag">Slipped</div>
    <ul><li>State carried across quarters</li><li>Rules buried in prose</li><li>Anything about reasoning length</li></ul></div>
</div>
<div class="banner">A rule is followed when its state is computed and written in the note every turn.</div>
"""},
    # 20
    {"kind": "custom", "title": "Thanks for watching", "html": """
<div class="row2">
""" + window("solution/ (Round 2 submission)", "\n".join(esc(x) for x in [
        "solution/",
        "├── manifest.json            team, mode: agent",
        "├── skills/",
        "│   ├── career-run-loop/",
        "│   ├── state-assessment/",
        "│   ├── event-choice/",
        "│   └── quarterly-plan/  (+ reference/public_rules.md)",
        "└── design/",
        "    ├── skills_design.md",
        "    └── decision_report.md",
    ]), "term") + """
  <div class="stack narrow"><div class="card"><div class="tag">More detail</div>The design documents describe each Skill.</div>
  <div class="card"><div class="tag">Team</div>PHP Security · Kshitij and Rutvi</div></div>
</div>
"""},
]
