# Decision report

Team PHP Security, submission `php-career-survival`.

## 1. The decision approach

The run is scored as a whole: an early exit keeps only the state at exit, and the live score is the mean of three runs. So we play for **reliable completion with balanced growth**, not for the best single run. Four priorities, in fixed order:

1. Survive to month 48.
2. Keep every scored dimension away from persistent weakness.
3. Climb levels early, because salary grows steeply with level and compounds over the remaining months.
4. Finish safe: protect health, dignity and risk control in the last year.

Every decision follows the same three steps:

1. **Assess** (`state-assessment`): classify the state into a mode (recover, balanced, push), name the weakest growth stat, read the wellbeing trend, place the turn in the review calendar, and update the hidden-risk position.
2. **Decide** with the Skill for the decision type: `event-choice` for story events, `quarterly-plan` for Energy and the main action. Both use ordered rules with explicit criteria, so the same state gives the same decision.
3. **Record**: a fixed-format note on the action carries the state forward.

### Why modes

The published failure directions are all "something stays bad for too long": health reaching zero, dignity staying low, risk accumulating, weak reviews repeating, network or wealth staying at zero or below, skill falling behind. A mode system turns that into behaviour. Recover mode triggers on low values, on trends (two falls in a row) and on warnings, before a limit is reached. It points every decision at the stat in danger. Balanced mode grows the weakest of Skill, Network and Output, because promotion and reviews weigh all three. Push mode spends wellbeing for visible results, and only when wellbeing is comfortable, risk is low and a review is next.

### Why a review calendar

Reviews every six months decide the bonus and promotion, and the in-game handbook lists repeated weak reviews as a way the run ends. We treat each review as a deadline. The half-year has a build quarter (grow Skill and Network, recover) and a deadline quarter (push Output). The main action stays Apply for a key project in both quarters, because promotion weighs Skill, Network and Output together; the Output push is done with 1-point Energy actions. In the **pre-review window** (the last two months before a review is due, and any month at or past it until the grade arrives), story choices protect Network and Output first: the growth filter ranks above every mode preference, and no optional new commitment or formal escalation is taken on. Test games showed reviews missed by one point of Network or Output lost to a story choice in the months just before. A C grade is a warning that makes the next deadline-quarter push harder. After a D, our policy is to treat the next review as survival-critical: push Output and visibility and take no optional risk. The first year has its own goal: leave the entry level early, because requirements and salary are both tied to level and a stalled career invites repeated weak grades.

### Why a hidden-risk ledger

Risk control is a scored dimension, and accumulated risk is a failure direction. The in-game handbook lists a second serious blow-up as a run ending, and the agent confirms this when it reads the handbook. The risk measure itself is never shown in the stats. The agent therefore keeps its own ledger from what the game does show. It adds the HiddenRisk value printed on each quarterly option it takes. It counts story options it took that carry a risk cue: a shortcut, a cover-up, bending rules, blame-shifting, or betting a known problem will not surface. It takes the risk signal from the most recent risk remark only, and it counts incidents. A risk total of 2 (our margin) triggers Defuse legacy risk. Lay low and reduce risk replaces the key project only on current risk evidence: the latest remark describes serious risk, or an incident happened within the caution window (two quarter ends). A stale signal never counts, and before the first promotion the key project stays. In test games, a stale risk signal had made the agent lay low for quarters at a time and miss promotion.

### Why 1-point actions first, then Skill learning with recovery

The 1-point actions have only positive published effects. The 2-point actions trade Health or Dignity for growth. Health and Dignity start mid-scale, story events can cost them several times a month, and recovery comes only at quarter ends, so the opening has the least margin. The Skills therefore ban 2-point Health or Dignity costs in the first two quarter ends. After that, the default is Skill learning paired with Health recovery, but only while the state allows it: Health 6 or higher and no lower than at the last quarter end, and no risk or performance warning since then. The recovery cancels the Health cost and Skill compounds into reviews and promotions. High-intensity work is allowed only in narrow conditions, and not when its shown effects add hidden risk.

## 2. Information the approach relies on

**Public documentation.** The time structure, Energy and main action tables, salary by level, review grades and bonuses, promotion windows, failure directions and ending dimensions (restated in `quarterly-plan/reference/public_rules.md` with its source), and the in-game employee handbook.

**In-run feedback, read through the official tools:**
- visible stats and month, every turn (`observe`);
- event and option text, read fresh at each decision;
- the effects shown on quarterly options, including HiddenRisk, read from the observation instead of stored in the Skills;
- the `events` text: salary, remarks, review grade, promotion notices, warnings, incidents;
- the exact effect of recent choices from `check_latest_logs`, used after close calls;
- the agent's own notes, echoed back by `check_latest_logs` after a reset.

The Skills contain no event names, quoted situations, dataset outcomes, unpublished thresholds or score formulas. Their numeric bands, for example "Health 4 or lower means recover", are stated in the Skills as our own safety margins on the published 0 to 10 scales.

## 3. How we developed it

- Read the official documentation and the participation repository. Played the development game through the official MCP tools to learn the interface formats.
- Built a rule-based test bot that plays the development game through the same five MCP tools, with no model calls. We compared simple quarterly policies (only safe actions, adding Skill learning, key project versus mentorship, pushing Output before reviews, defusing regularly or never) over many games. We also encoded our own Skill rules as a bot policy and revised them where a simpler policy did better. The conclusions shaped the general rules: protect wellbeing in the opening quarters, then pair Skill learning with recovery; keep key projects as the main action even before reviews; push Output with 1-point actions in the deadline quarter; rebuild after promotion; keep a risk ledger and tighten after an incident; avoid High-intensity work. Dataset-specific details from those games stay in our development notes and are not in the Skills.
- Played test games with a small language model as the agent, using only the five game tools and the Skills, to see how a weaker model follows them. It skipped rules buried in prose, kept a stale risk signal and took recover actions too often, and it was not promoted in time. So each Skill became numbered steps with filters first, the risk signal became "latest remark only", and laying low now needs current evidence. A retest showed Network or Output one point short at every review because story choices ate the quarter's gains, so until the first promotion, and later in every pre-review window, event-choice also filters out options that cost Network or Output.
- Ran the agent on the official setup (JiuwenSwarm with the designated model) and compared candidate versions over paid runs, judged on the mean live score and token efficiency, not on the best run. Candidates that removed safety nets (recover mode after a weak grade, the risk triggers) did worse, so those nets stay.
- The logs of the runs that missed the first promotion showed the same cause: one or two story choices in the months before the review cost the Network or Output point the review needed. This version adds the pre-review window: a numeric yes/no test from the review calendar, recorded in every note, during which the growth filter outranks every mode preference. It also states that month 0 is the start, so the first review is due at month 6, and adds a boundary cue (declining or putting off a request likely costs Network or Output). Both of its paid runs completed, with a higher mean live score than the previous submission, so it is the one submitted.
- Built a run analyser and a game log that record every game the same way (agent, bot or manual): survival, stat trajectory per quarter, grades, promotions, warnings, the risk ledger, failure cause, tokens per month and cost. Each Skill change is recorded with the log evidence behind it.

### Development findings (our observations)

These are our own observations from development runs and test games, not game rules.

- **Where the first promotion is decided.** The logs of the previous submission showed that the first promotion was won or lost between the last quarter end and the review. The quarterly plan had already brought Network and Output to where the review needed them; what followed was a run of story events, and one or two choices that cost Network or Output were enough to miss the promotion. This is why we added the pre-review window.
- **Making the window work.** Our first version described the window in words, and the agent often marked it wrongly. So the rule became explicit arithmetic (months to review, from the review calendar), shown in every note. The model then counted the first review from month 1 instead of the start, so the window came one month late. Stating that month 0 is the start fixed this. An extra clause about the deadline quarter, placed beside the window rule, led the agent to mark that quarter as inside the window, so we removed it.
- **What we tried and dropped.** We also tried rules that need the agent to carry state across quarters, such as trend marks for the growth stats and a count of periodic risk reduction, and a stronger precedence for the window over every other preference. The agent did not apply them reliably, and the extra note fields made every later call longer. None of them is in this submission.
- **Lesson.** A Skill rule is followed reliably when the state it depends on is computed and written into the note on every turn. A rule that asks the model to remember or infer that state from earlier turns is not.

## 4. Principal risks and mitigations

| Risk | Mitigation in the Skills |
| --- | --- |
| The agent stops before month 48 | Never stop until the game's own end flags; if a turn would end, observe. The manifest instruction repeats this and stays in the system prompt. |
| Token growth: ~460 calls, history resent every call; token efficiency (tokens per month survived) is 10% of the automated score | Two calls per decision, one line of reasoning, notes under 40 words, logs only after close calls, never the full log, Skills loaded once and kept short. |
| Stale state or malformed actions | Observe before every decision; one game call per turn; choice numbers only from the current observation; retry once, then the safest valid option. |
| Hidden risk building silently | Risk ledger in every note; risk-cue options filtered out before any preference; Defuse on a rising ledger; Lay low on current evidence; a fixed caution window after an incident. |
| Early collapse of Health or Dignity | A numbered Health filter in event-choice that runs before any preference; opening-quarters ban on 2-point Health or Dignity costs; Skill learning only while Health holds; Health-protective story choices before the first quarter end; recover mode on trends, not only on values. |
| Repeated weak reviews | Build and deadline quarters; key project every quarter (always before the first promotion); a pre-review window in which story choices protect Network and Output first; a C makes the next Output push harder; after a D the next review is treated as survival-critical; leaving the entry level early is a stated goal. |
| A smaller model skipping rules | Every Skill is numbered steps with one rule per line; the mode check, with its REC conditions listed, is the first step of each decision. |
| Overfitting to the development dataset | No event recognition; cue types instead of event knowledge; numbers read from the run; our bands stated as margins. |
| Design documents drifting from the Skills | Both documents describe the Skills as submitted and are checked against them before every submission. |

## 5. How the design generalises

The official evaluation uses a different dataset and possibly different parameters. The design is built to adapt:

- **No event knowledge.** Story decisions use the kind of option (honest, cooperative, risky, costly) and the current mode, so new events, new wording and a new order are handled the same way.
- **Numbers come from the run.** Quarterly effects, including hidden risk, are read from each observation; story effects are measured from the log when it matters. If magnitudes change, the agent's choices change with them.
- **State, not schedules.** Apart from the published calendar (quarters, six-monthly reviews, month 48), rules switch on state: wellbeing trends, warnings, the risk ledger and time at level. None is keyed to a month number taken from development games.
- **Trends and warnings, not thresholds.** Recover mode reacts to falling values and to warnings as well as to our own margins. It does not depend on where the simulation's real thresholds sit.
- **Calendar from the run.** The agent notes when reviews actually arrive and plans the build and deadline quarters, and the pre-review window, from that.
- **State survives context loss.** The note schema lets the agent rebuild its state from the last log entries, so long or interrupted runs behave the same as short ones.

The main limit is the cue table for story options: it is a prior, not knowledge. If the evaluation dataset uses options whose effects run against their wording, the agent relies on measurement and on recover mode to correct course, which costs some score before it adapts.
