"""Slide content for the Round 2 video (Skills v5.4, tag round2-final).

All slide text lives here (plain Python strings with light HTML), so
tools/devtext_scan.py can check it. build.py renders it.

Content rules: no event titles, story or option text, or game-log quotes; no
game-internal values (stat limits, effect sizes, thresholds, months of specific
events). Aggregate results of our own experiments are allowed, labelled as ours.
"""

TEAM = "PHP Security"
FOOTER = "PHP Security · Career Survival Agent · Skills v5.4"


def heading(n, q, title, sub=""):
    return {"kind": "heading", "q": q, "title": title, "sub": sub}


SLIDES = [
    # 1
    {"kind": "title",
     "title": "Career Survival Agent",
     "lines": ["Team PHP Security · Kshitij and Rutvi",
               "JiuwenSwarm 0.2.4b3, single-agent mode · Skills v5.4",
               "Our local paid runs (not official): 65.66 · 76.88 · V54C_SCORE, mean V54_MEAN · Round 1 version: mean 65.4"]},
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
<div class="code clear"><div class="codehead">event-choice/SKILL.md (v5.4, excerpt)</div><pre>
## Steps (do every step, in order)

1. **Mode check.** Take the mode from `state-assessment` Step 2. …
2. **Read every option** and estimate its effect on each stat
   with the cue table below.
3. **Health filter.** If Health is 5 or lower, strike out every
   option that may cost Health. …
4. **Risk filter.** Strike out every option with a risk cue. …
5. **Money filter.** If Wealth is 1 or lower, strike out options
   that cost money, unless that would strike out everything.
6. **Growth filter (until your first promotion, and in every
   pre-review window).** …
7. **Mode rule.** From the options left, choose with the rule
   for your mode (below).
</pre></div>
"""},
    # 6
    heading(6, "Question 2", "What the logs taught us"),
    # 7
    {"kind": "custom", "title": "The first promotion is decided late", "html": """
<div class="flow">
  <span class="pill">Last quarter end</span><span class="sep">&#8594;</span>
  <span class="pill warn">Story choices</span><span class="sep">&#8594;</span>
  <span class="pill">Review</span>
</div>
<p class="why">The plan has Network and Output where the review needs them. One or two story choices that cost either can miss the promotion.</p>
<div class="fix"><span class="fixlabel">Fix in v5.4</span>
  <ul><li>A pre-review window: story choices protect Network and Output first</li></ul>
</div>
"""},
    # 8
    {"kind": "custom", "title": "Making the window work: three tries", "html": """
<div class="steps4">
  <div class="card bad"><div class="tag">Try 1</div>Window in words: often marked wrongly</div>
  <div class="card"><div class="tag">Try 2</div>Arithmetic in every note: months to review</div>
  <div class="card bad"><div class="tag">Try 2 slips</div>Counted from month 1: a month late. A deadline-quarter clause pulled that quarter in</div>
  <div class="card good"><div class="tag">Try 3</div>Month 0 is the start; the extra clause removed</div>
</div>
<p class="label">Our development observations</p>
"""},
    # 9
    {"kind": "heading", "q": "Replay", "title": "A v5.4 run, month 3 to the first review",
     "sub": ""},
    # 10
    {"kind": "custom", "title": "Tried and dropped", "html": """
<div class="cards two cols">
  <div class="card bad"><div class="tag">Tried</div>
    <ul><li>Trend marks carried across quarters</li><li>A running count of risk reduction</li><li>A window that outranks every preference</li></ul></div>
  <div class="card"><div class="tag">Why dropped</div>
    <ul><li>Not applied reliably</li><li>Extra note fields: every later call longer</li></ul></div>
</div>
<p class="label">Our development observations</p>
"""},
    # 11
    {"kind": "custom", "title": "The window lives in the note", "html": """
<div class="note">
  <div class="seg"><code>GC nextRev M6</code><span>grade, next review</span></div>
  <div class="seg"><code>(2)</code><span>months to review</span></div>
  <div class="seg"><code>win yes</code><span>pre-review window</span></div>
</div>
<p class="why">Computed and written every turn, from the review calendar the game reports.</p>
<p class="label">Invented example values</p>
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
<p class="why clear">Called and followed every quarter on the platform, but story-choice losses remained, so this version keeps rules in Skills.</p>
"""},
    # 15
    heading(15, "Question 4", "How general and robust"),
    # 16
    {"kind": "custom", "title": "Options judged by kind", "html": """
<div class="chips">
  <span class="chip">Principled</span><span class="chip">Cooperative</span><span class="chip">Developing ability</span>
  <span class="chip">Effortful</span><span class="chip">Open delivery</span><span class="chip">Boundary</span><span class="chip">Passive</span>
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
  <div class="seg"><code>GB nextRev M24 (6) win no</code><span>grade, next review, window</span></div>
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
<p class="why">A rule is followed when its state is computed and written in the note every turn.</p>
"""},
    # 20
    {"kind": "title", "title": "Thanks for watching", "lines": ["Team PHP Security"]},
]
