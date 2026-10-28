"""Slide content for the Round 1 video (Skills v4.1, tag round1).

All slide text lives here (plain Python strings with light HTML), so
tools/devtext_scan.py can check it. build.py renders it.

Content rules: no event titles, story or option text, or game-log quotes; no
game-internal values (stat limits, effect sizes, thresholds, months of specific
events). Aggregate results of our own experiments are allowed, labelled as ours.
"""

TEAM = "PHP Security"
FOOTER = "PHP Security · Career Survival Agent · Skills v4.1"


def heading(n, q, title, sub=""):
    return {"kind": "heading", "q": q, "title": title, "sub": sub}


SLIDES = [
    # 1
    {"kind": "title",
     "title": "Career Survival Agent",
     "lines": ["Team PHP Security · Kshitij and Rutvi",
               "JiuwenSwarm 0.2.4b3, single-agent mode · Skills v4.1"]},
    # 2
    heading(2, "Question 1", "How we designed the Skills"),
    # 3
    {"kind": "custom", "title": "Priority order", "html": """
<div class="cards two">
  <div class="card big"><div class="num">1</div><div>Survive all 48 months</div></div>
  <div class="card big"><div class="num">2</div><div>Then grow the career</div></div>
</div>
<p class="why">Why: an early exit is scored at exit, and a version scores the mean of three runs.</p>
"""},
    # 4
    {"kind": "custom", "title": "Four Skills, one shared judgement", "html": """
<div class="arch">
  <div class="box loop"><b>career-run-loop</b><span>routes each phase</span></div>
  <div class="arrow">&#8595;</div>
  <div class="box assess"><b>state-assessment</b><span>mode: REC · BAL · PUSH</span></div>
  <div class="split"><div class="arrow">&#8601;</div><div class="arrow">&#8600;</div></div>
  <div class="pair">
    <div class="box"><b>event-choice</b><span>picks a story option</span></div>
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
<div class="code clear"><div class="codehead">event-choice/SKILL.md (v4.1, excerpt)</div><pre>
## Steps (do every step, in order)

1. **Mode check.** Take the mode from `state-assessment` Step 2. …
2. **Read every option** and estimate its effect on each stat
   with the cue table below.
3. **Health filter.** If Health is 5 or lower, strike out every
   option that may cost Health. …
4. **Risk filter.** Strike out every option with a risk cue. …
5. **Money filter.** If Wealth is 1 or lower, strike out options
   that cost money, unless that would strike out everything.
6. **Growth filter (until your first promotion).** …
7. **Mode rule.** From the options left, choose with the rule
   for your mode (below).
</pre></div>
"""},
    # 6
    heading(6, "Question 2", "What the logs taught us"),
    # 7
    {"kind": "custom", "title": "Before and after, on free test players", "html": """
<div class="ba">
  <div class="bh"></div><div class="bh">Pattern</div><div class="bh"></div><div class="bh">Fix</div><div class="bh"></div><div class="bh">Result</div>
  <div class="who">Cheaper<br>model</div>
  <div class="cell bad">Too cautious; reviews one point short</div><div class="go">&#8594;</div>
  <div class="cell">Deadline top&#8209;up · key&#8209;project default · latest risk signal</div><div class="go">&#8594;</div>
  <div class="cell good">Promoted before the third review<br><small>0 of 4 before, 2 of 2 after</small></div>
  <div class="who">Rule-based<br>bot</div>
  <div class="cell bad">Hidden risk; long stay at entry level</div><div class="go">&#8594;</div>
  <div class="cell">Risk ledger · deadline top&#8209;up</div><div class="go">&#8594;</div>
  <div class="cell good">Completed 55% &#8594; 61%<br><small>200 games each</small></div>
</div>
<p class="label">Our development results</p>
"""},
    # 8
    {"kind": "custom", "title": "The mid-run stop", "html": """
<div class="flow">
  <span class="pill">Decided</span><span class="sep">&#8594;</span>
  <span class="pill">Wrote a summary</span><span class="sep">&#8594;</span>
  <span class="pill warn">Never called the action</span>
</div>
<div class="fix"><span class="fixlabel">Fix in v4.1</span>
  <ul><li>Observe instead of ending a turn</li><li>After a continuation, rebuild from the last note</li></ul>
</div>
"""},
    # 9
    {"kind": "custom", "title": "Variance comes from the first promotion", "html": """
<div class="lanes">
  <div class="lane good"><span class="dot">&#9679;</span><span class="step">First review</span><span class="sep">&#8594;</span>
    <span class="step strong">Promoted on time</span><span class="sep">&#8594;</span><span class="step">Each review builds</span><span class="sep">&#8594;</span><span class="step">Growth</span></div>
  <div class="lane bad"><span class="dot">&#9679;</span><span class="step">First review</span><span class="sep">&#8594;</span>
    <span class="step strong">Missed</span><span class="sep">&#8594;</span><span class="step">Stuck at entry level</span><span class="sep">&#8594;</span><span class="step">Stall</span></div>
</div>
<p class="label">Illustration, not real data</p>
"""},
    # 10
    {"kind": "custom", "title": "We tested our own theories", "html": """
<div class="steps4">
  <div class="card"><div class="tag">Theory</div>Recover mode after a weak grade holds us back</div>
  <div class="card"><div class="tag">Test</div>Later versions removed it</div>
  <div class="card bad"><div class="tag">Result</div>Those runs failed earlier</div>
  <div class="card good"><div class="tag">Decision</div>Keep v4.1: best mean, not best single run</div>
</div>
<p class="label">Our development results: v4.1 completed 4 of 4 paid runs</p>
"""},
    # 11
    {"kind": "custom", "title": "Where the tokens go", "html": """
<div class="bars">
  <div class="row"><span class="name">Model reply before each action</span><span class="bar" style="width:100%"></span><span class="pct">42%</span></div>
  <div class="row"><span class="name">Observation results</span><span class="bar" style="width:56.3%"></span><span class="pct">24%</span></div>
  <div class="row"><span class="name">Fixed platform baseline</span><span class="bar" style="width:48.9%"></span><span class="pct">21%</span></div>
  <div class="row"><span class="name">Model reply before observing</span><span class="bar" style="width:16.9%"></span><span class="pct">7%</span></div>
  <div class="row"><span class="name">Skill bodies and handbook</span><span class="bar" style="width:11.2%"></span><span class="pct">5%</span></div>
  <div class="row"><span class="name">Other</span><span class="bar" style="width:5.3%"></span><span class="pct">2%</span></div>
</div>
<p class="why">Reasoning length isn't controllable by a Skill.</p>
<p class="label">Our development results: share of all tokens in one full run</p>
"""},
    # 12
    heading(12, "Question 3", "Scripts and reference files"),
    # 13
    {"kind": "custom", "title": "One reference file; rules stay in the Skills", "html": """
<div class="cards two">
  <div class="card"><div class="tag">Reference file</div><code>quarterly-plan/reference/public_rules.md</code>
    <p>Published rule tables, with a source line. Read only if the handbook wasn't seen.</p></div>
  <div class="card"><div class="tag">Why rules stay in Skills</div>
    <p>Each file read is another full model call: the whole conversation is sent again.</p></div>
</div>
"""},
    # 14
    {"kind": "custom", "title": "The script prototype", "html": """
<div class="code small clear"><div class="codehead">plan_quarter.py (prototype, abridged)</div><pre>
def plan(s):
    m, h, d = s["M"], s["H"], s["D"]
    # Review calendar: first review 6 months in;
    # then 6 months after the last grade.
    next_rev = (s["GM"] + 6) if s["GM"] else 6
    deadline = next_rev - m &lt;= 3
    ...
</pre><div class="codehead out">Output (invented values)</div><pre class="out">MODE=BAL nextRev=M18 DEADLINE=yes ENERGY=NM,PR,HR MAIN=KeyProject</pre></div>
<p class="why clear">Called and followed every quarter on the platform, but story-choice losses remained, so v4.1 keeps rules in Skills.</p>
"""},
    # 15
    heading(15, "Question 4", "How general and robust"),
    # 16
    {"kind": "custom", "title": "Options judged by kind", "html": """
<div class="chips">
  <span class="chip">Principled</span><span class="chip">Cooperative</span><span class="chip">Developing ability</span>
  <span class="chip">Effortful</span><span class="chip">Open delivery</span><span class="chip">Passive</span>
  <span class="chip">Hostile</span><span class="chip warn">Risky</span><span class="chip">Costs money</span>
</div>
<p class="why big">No event-specific logic.</p>
"""},
    # 17
    {"kind": "custom", "title": "The note: the agent's memory", "html": """
<div class="note">
  <div class="seg"><code>M18</code><span>month</span></div>
  <div class="seg"><code>L2</code><span>level</span></div>
  <div class="seg"><code>BAL</code><span>mode</span></div>
  <div class="seg"><code>H7 D8 S20 N9 O8 W5</code><span>visible stats</span></div>
  <div class="seg"><code>R1 low B0</code><span>risk, signal, incidents</span></div>
  <div class="seg"><code>GB nextRev M24</code><span>grade, next review</span></div>
  <div class="seg"><code>key project, keep risk low</code><span>reason, 3 to 8 words</span></div>
</div>
<p class="why">Rebuilds the agent's state after a reset or restart.</p>
<p class="label">Invented example values</p>
"""},
    # 18
    heading(18, "Question 5", "Agents and Skills"),
    # 19
    {"kind": "custom", "title": "What Skills add, and where they fall short", "html": """
<div class="cards two cols">
  <div class="card good"><div class="tag">Skills add</div>
    <ul><li>A four-year plan</li><li>Fixed priorities</li><li>Tool and token discipline</li><li>A memory format</li></ul></div>
  <div class="card bad"><div class="tag">Skills can't</div>
    <ul><li>Force compliance</li><li>Change model habits</li><li>Cap reasoning length</li><li>Make words free</li></ul></div>
</div>
"""},
    # 20
    {"kind": "title", "title": "Thanks for watching", "lines": ["Team PHP Security"]},
]
