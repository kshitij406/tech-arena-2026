# Decision report

Team PHP Security, submission `php-career-survival`.

This report explains the decision approach behind the four Skills, the information it relies on, what our test runs taught us and how the Skills changed because of it, the principal risks, how the design generalises beyond the development dataset, and where Skills reach their limits. How each Skill is built is in `skills_design.md`.

## 1. The decision approach

The run is scored as a whole: an early exit keeps only the state at exit, and the live score is the mean of three runs. So we play for **reliable completion with balanced growth**, not for the best single run. Four priorities, in fixed order:

1. Survive to month 48.
2. Keep every scored dimension away from persistent weakness.
3. Climb levels early, because salary grows steeply with level and compounds over the remaining months.
4. Finish safe: protect health, dignity and risk control in the last year.

Every decision follows the same three steps:

1. **Assess** (`state-assessment`): read the hidden-risk position first, then classify the state into a mode (recover, balanced, push), name the weakest growth stat, read the wellbeing trend and place the turn in the review calendar.
2. **Decide** with the Skill for the decision type: `event-choice` for story events, `quarterly-plan` for Energy and the main action. Both use ordered rules with explicit criteria, so the same state gives the same decision.
3. **Record**: a fixed-format note on the action carries the state forward.

### Why modes

The published failure directions are all "something stays bad for too long": health reaching zero, dignity staying low, risk accumulating, weak reviews repeating, network or wealth staying at zero or below, skill falling behind. A mode system turns that into behaviour. Recover mode triggers on low values, on trends (two falls in a row) and on warnings, before a limit is reached, and points every decision at the stat in danger. Balanced mode grows the weakest of Skill, Network and Output, because promotion and reviews weigh all three. Push mode spends wellbeing for visible results, and only when wellbeing is comfortable, risk is low and a review is next.

Where a stat has no published scale (Skill, Network, Output), the triggers are relative to the run: Network counts as low at zero, after two falls in a row, or below half its highest value at the current level. Fixed numbers there would mean different things in a game with different growth rates.

### Why a review calendar and a pre-review window

Reviews every six months decide the bonus and promotion, and the in-game handbook lists repeated weak reviews as a way the run ends. We treat each review as a deadline. The half-year has a build quarter (grow Skill and Network, recover) and a deadline quarter (push Output with 1-point Energy actions). The main action stays Apply for a key project in both, because promotion weighs Skill, Network and Output together.

Our runs showed that the review is decided as much by the story choices in the months just before it as by the quarter-end plan (section 3). So the last months before a review form a **pre-review window**: the filter that strikes options costing Network or Output outranks every preference, the agent starts no formal escalation and avoids flat refusals or stepping away, which usually cost Network, preferring a partial yes, a smaller or later version of the request, or a private word; if every option costs something it gives up Network before Output. The window is computed from the month the last grade actually arrived, and the agent writes the arithmetic in its note so the calculation is visible.

A C grade is a warning that makes the next deadline-quarter push harder. After a D, our policy is to treat the next review as survival-critical: the key project stays the main action until that review even when risk is up, and Energy buys Defuse instead. A second weak review ends the run for certain; a second incident only might. The first year has its own goal: leave the entry level early, because requirements and salary are both tied to level and a stalled career invites repeated weak grades.

### Why a hidden-risk ledger, and why the signal comes first

Risk control is a scored dimension, and accumulated risk is a failure direction; the in-game handbook lists a second serious blow-up as a run ending. The risk measure itself is never shown in the stats, so the agent keeps its own position from what the game does show:

- **Risk signal:** from the latest remark on how things stand, warning or reassuring, so a reassuring remark resets it; it is never copied forward from the last note. A stale warning made the agent lay low for quarters at a time and miss promotion, first in early test games and again in a v6 baseline game.
- **Risk total R:** +1 for each quarterly option taken whose printed HiddenRisk is positive (−1 if negative), whatever the size, and +1 for each story option taken with a risk cue (a shortcut, a cover-up, bending rules, blame-shifting, or betting a known problem will not surface). Counting choices rather than adding printed sizes keeps the measure meaningful if the scale of hidden risk changes.
- **Incidents**, counted only from the game's own incident message, never from story text that sounds bad, and a **caution window** of two quarter ends after each one.

A high or critical signal, or an incident inside the window, is **current risk evidence**: the agent switches to recover mode, buys Defuse legacy risk at the next quarter end even when a review is next, and lays low as the main action. A warning at any point during the quarter also buys Defuse at the quarter end, even if the signal has eased by then, but not Lay low. R at 2 or more on its own (our margin) buys Defuse but not Lay low, unless no risk remark at all has arrived for a whole quarter, in which case R stands in for the missing signal.

The order matters. The turn protocol sets the risk signal first and then works the mode out afresh, and every Skill that checks the mode states the risk trigger in full. Section 3 shows why.

### Why 1-point actions first, then Skill learning with recovery

The 1-point actions have only positive published effects; the 2-point actions trade Health or Dignity for growth. Health and Dignity start mid-scale, story events can cost them several times a month, and recovery comes only at quarter ends, so the opening has the least margin. The Skills therefore ban 2-point Health or Dignity costs in the first two quarter ends. After that, the default is Skill learning paired with Health recovery, but only while Health is 6 or higher, not falling, and no risk or performance warning has arrived. High-intensity work is allowed only in narrow conditions, and never when its shown effects add hidden risk.

## 2. Information the approach relies on

**Public documentation.** The time structure, Energy and main action tables, salary by level, review grades and bonuses, promotion windows, failure directions and ending dimensions (restated in `quarterly-plan/reference/public_rules.md` with its source), and the in-game employee handbook.

**In-run feedback, read through the official tools:**
- visible stats and month, every turn (`observe`);
- event and option text, read fresh at each decision;
- the effects shown on quarterly options, including HiddenRisk, read from the observation instead of stored in the Skills;
- the `events` text: salary, remarks, review grade, promotion notices, warnings, incidents;
- the exact effect of recent choices from `check_latest_logs`, used after close calls;
- the agent's own notes, echoed back by `check_latest_logs` after a reset.

The Skills contain no event names, quoted situations, dataset outcomes, unpublished thresholds or score formulas. Their numeric bands, for example "Health 4 or lower means recover", are stated in the Skills as our own safety margins on the published scales.

## 3. What the logs taught us

We tested in three ways, all through the five official game tools:

- a **rule-based bot** with no model calls, to compare quarterly policies over many development games;
- **test games with a smaller model** playing from the Skills alone, to find rules a weaker model skips or misreads;
- **runs on the official setup** (JiuwenSwarm with the designated model), judged on the mean score of several runs and on tokens per month, not on the best run.

A run analyser and a game log record every game the same way: stat trajectory by quarter, grades, promotions, warnings, the agent's risk position, its notes, the failure cause, and tokens per month. Each Skill change below was made in response to something these logs showed, and checked in the next games.

| What the logs showed | What we changed |
| --- | --- |
| A smaller model skipped rules written as prose, and later preferences undid earlier cautions. | Every Skill became numbered steps, one rule per line, with filters (Health, risk, money, growth) before any preference. |
| A stale risk remark kept the agent laying low for quarters, and it missed promotion. | The risk signal comes from the latest remark only; Lay low needs current evidence; R alone buys Defuse, not Lay low. |
| Network or Output was just short at reviews because story choices ate the quarter's gains. | Until the first promotion, story options that may cost Network or Output are struck while another option remains. |
| Bot policies that pushed with High-intensity work or skipped recovery early ended more often. | No 2-point wellbeing costs in the opening quarters; Skill learning only paired with recovery; High-intensity work only in narrow conditions. |
| The agent sometimes ended its turn mid-game, and every restart re-read logs and cost tokens. | The run loop and manifest forbid stopping before the game's own end flags; a turn that would end calls `observe` instead. |
| Across our official runs, the runs promoted at the first review were the ones that took at most one Output-costing story choice before it. Two later candidates that had removed some recover triggers ended early, but their logs diverged from the completed runs at that first review, before those triggers could matter. | We kept the recover triggers and added the pre-review window: in the months before each review, Network and Output are protected in story choices, no new commitments or escalations, Network given up before Output. A "boundary" option type in the cue table warns that declining a request usually costs Network or Output. |
| A model misjudged whether the window was open, writing it as closed just before a review. | The note shows the arithmetic (`nextRev` minus the current month) next to the window field. |
| A review of every number in the Skills against the published rules found some sized on development values: fixed Network bands on a stat with no published scale, a risk total that added printed sizes, rules that applied "until the first promotion" with no time limit, a risk response that depended on remarks always arriving, and Energy plans that assumed fixed costs. | Network low became relative to the run; R counts choices; the pre-promotion rules also end at month 12; R stands in when no risk remark arrives; Energy rules keep their priority order under other costs. |
| In a test game the agent wrote a high risk signal in its note month after month while its mode stayed balanced; it took key projects instead of Defuse and Lay low and lost the run to a second incident near the end. The trigger was a cross-reference ("current risk evidence"), the mode sat earlier in the note than the signal and was copied forward, and the deadline-quarter top-up outranked Defuse. | Every mode check now states the trigger in full; the turn protocol sets the signal first and recomputes the mode each turn; Defuse on current evidence now outranks the deadline top-up. In the retest game every note with a high signal was in recover mode, and every risky quarter end, including deadline quarters, took Defuse and Lay low; the run completed with no incident. |
| In later test games the agent kept an old warning as its signal for many months after the remarks had turned reassuring, and laid low quarter after quarter without another promotion. The Skill said "the most recent remark **about risk**", and a reassuring remark was not read as one. | The signal is the latest remark on how things stand, warning or reassuring; it is never copied from the last note. In the retest the signal followed the remarks and the long runs of Lay low stopped. |
| A warning came and went between two quarter ends. By the quarter end the signal had eased, nothing was defused, and incidents followed. | A high or critical warning at any point in the quarter buys Defuse at the quarter end, even if the signal has eased, but not Lay low. In the retest Defuse followed almost every warning. |
| Network was lost just before the first review, partly through declines that the agent justified with the window's old "no new commitment" rule. | The window now prefers a partial yes, a smaller or later version of the request, or a private word over a flat refusal. The retest showed that most remaining losses were principled refusals of questionable requests whose alternatives carried a risk cue; the risk filter stays first, and we accept that cost. |
| On the official setup the model counted "six months after the start" from month one and expected the first review a month late; another model counted it correctly. | The first review is stated as month 6, the published six-monthly calendar, as a number. |
| One test game bought a Health-costing 2-point action at an opening quarter end; the growth rule said "after the opening quarters" but defined them only further down. | The growth rule names the opening quarters (months 3 and 6) where it uses them. |
| We asked whether more option types should count as risk cues, comparing the game's risk warnings after each kind of story choice across every game we had logged. | Apart from shortcuts and cover-ups, already cues, no kind of option was followed by noticeably more risk than average, so the cue list was not widened. |
| Most remaining missed Defuse purchases came when a warning had eased by the quarter end and the agent did not look back at its earlier notes. | At each quarter end the agent looks back at its notes and writes `warned` if any showed a high or critical signal. Not yet confirmed: in the next test games every warning was still showing at the quarter end. |
| In two of three test games the agent counted a bad-sounding story outcome as a serious incident, though the game recorded none. The caution window that followed made it lay low for quarters. | Only the game's own incident message in the events text counts; a story situation or outcome never does. |
| In one test game a high risk signal right after a D grade made the agent lay low instead of pushing for the next review. That review was weak too, and the run ended. The Skills said both "after a D, the next review is survival-critical" and "lay low on risk evidence", with the second first. | After a D, the key project stays the main action until the next review, and Energy buys Defuse. |

### Why there are no scripts

We built and tested a quarter-end planner script. On the official platform the model called it exactly once at every quarter end and bought exactly what it printed, so scripts are reliable there. But the scripted policy scored below the same rules written as Skill steps in our bot benchmark, and the run that used it was lost on story choices before the first review, which a quarter-end script cannot reach. The state the rules need is a handful of numbers the model compares easily; a script adds tool calls and tokens to every quarter end without improving the decisions that actually failed. So the submission has no scripts, and the evaluation environment runs no code from us.

## 4. Principal risks and mitigations

| Risk | Mitigation in the Skills |
| --- | --- |
| The agent stops before month 48 | Never stop until the game's own end flags; if a turn would end, observe. The manifest instruction repeats this and stays in the system prompt. |
| Token growth: about 460 calls, history resent every call; tokens per month survived are 10% of the automated score | Two calls per decision, one line of reasoning, notes under 40 words, logs only after close calls, never the full log, Skills loaded once, and a duplicate removed whenever a rule was added. |
| Stale state or malformed actions | Observe before every decision; one game call per turn; choice numbers only from the current observation; retry once, then the safest valid option. |
| Hidden risk building silently | Risk signal set first each turn; high or critical signal forces recover mode, Defuse and Lay low; risk-cue options struck before any preference; a caution window after an incident; R counted from choices. |
| A missed first promotion, then a career stuck at entry level | Key project every quarter before the first promotion (up to month 12); growth filter in story choices; pre-review window before every review; Output pushed with 1-point actions in deadline quarters. |
| Early collapse of Health or Dignity | A Health filter that runs before any preference; no 2-point wellbeing costs in the opening quarters; Skill learning only while Health holds; recover mode on trends, not only on values. |
| Repeated weak reviews | Build and deadline quarters; a C makes the next Output push harder; after a D the next review is treated as survival-critical, and the key project stays the main action until it, even on risk evidence. |
| A model skipping or misreading rules | Numbered steps; conditions written where they are used; the note makes the key judgements visible (mode with its reason, risk signal, window with its arithmetic), so a slip shows in the log. |
| Overfitting to the development dataset | No event recognition; option types instead of event knowledge; numbers read from the run; triggers relative to the run where no scale is published (section 5). |
| Design documents drifting from the Skills | Both documents describe the Skills as submitted and are checked against them line by line before every submission. |

## 5. How the design generalises

The official evaluation uses a different dataset and possibly different parameters. The design is built to adapt:

- **No event knowledge.** Story decisions use the kind of option (principled, cooperative, boundary, risky, costly) and the current mode, so new events, new wording and a new order are handled the same way.
- **Numbers come from the run.** Quarterly effects, including hidden risk, are read from each observation; story effects are measured from the log when it matters. If magnitudes change, the agent's choices change with them.
- **Relative triggers where the scale is not published.** Network low means zero, falling twice, or below half its high at the current level, not a fixed number.
- **Counts, not sizes.** The risk total counts risky choices, so a different scale of printed hidden risk does not shift the Defuse trigger.
- **Time limits on early-game rules.** Rules that hold until the first promotion also end at month 12 (the second review on the published calendar), so a harder promotion rule cannot lock them on for years.
- **Fallbacks for missing feedback.** If risk remarks are rarer or worded differently, the risk total stands in for the signal; if Energy costs or the budget change, the same priorities apply in the same order.
- **State, not schedules.** Apart from the published calendar (quarters, six-monthly reviews, month 48), rules switch on state: wellbeing trends, warnings, the risk position and time at level. The review calendar itself is taken from the months the grades actually arrive.
- **State survives context loss.** The note schema lets the agent rebuild its state from the last log entries, so long or interrupted runs behave like short ones.

The main limit is the cue table: it is a prior, not knowledge. If the evaluation dataset uses options whose effects run against their wording, the agent relies on measurement and on recover mode to correct course, which costs some score before it adapts.

## 6. Agents and Skills: what Skills add and where they fall short

**What Skills add.** Without Skills, a model plays each decision on its own judgement and drifts over about 460 calls. The Skills give it fixed priorities, one shared definition of the state, an order in which conditions are checked, and a memory format that survives context loss. That makes runs more consistent with each other, which matters when the score is the mean of three runs, and it lets us change behaviour precisely: each fix in section 3 is a few lines in one place.

**Where they fall short.** Our logs show the limits clearly:

- **A Skill can say what to do, not make the model do it.** The model recorded a high risk signal correctly and still did not act on it for months. Wording, ordering and visible note fields made the right action far more likely, but compliance stays probabilistic.
- **A model copies its own note fields forward.** With "the most recent remark about risk", one test game kept the signal at high through months of reassuring remarks, because the reassurance was not read as a remark about risk and the note's field was simply carried over. Saying that reassurance resets the signal, and that fields are never copied, is the fix; it is still the model's reading.
- **Ambiguous phrases are read differently by different models.** "Six months after the start" was counted from month 1 by one model and from month 0 by another, shifting the pre-review window by a month. The Skill now states the first review month as a number.
- **Judgement from text is only as good as the model's reading.** The agent rarely labels its own story choices as risky, so the risk total moves less than the true hidden risk, and the remark-based signal carries most of the load. In one test game the agent also counted an incident from story text that the game did not record, and was more cautious than needed.
- **Every word has a price.** Each rule is resent on every call, so explicitness competes with token efficiency. We add rules only with log evidence, and remove a duplicate whenever we add one.

Skills are best at stable policy, ordering and memory; they are weakest exactly where the decision depends on reading meaning into new text. Measuring outcomes during the run, and recovering early when the reading was wrong, is how the design covers that gap.
