# Skills design (preliminary)

Team PHP Security. Submission `php-career-survival`. JiuwenSwarm `0.2.4b3`, single-agent mode (`"mode": "agent"`), designated model `deepseek-v4-flash`.

This is our initial working design. The Skills in `skills/` are the version described here. We will tune them from measured runs and keep this document consistent with them.

## 1. Our understanding of the task

The agent plays a new engineer for 48 simulated months through five MCP tools. Each month brings up to three story events, each with a few text options whose effects are not shown in advance. At every quarter end the agent spends 3 Energy on Energy actions and picks one main action. Every six months there is a performance review with a bonus and a promotion window. The run ends early on any of the published failure directions (health, sustained low dignity, hidden-risk blow-up, repeated weak reviews, isolation, sustained debt, falling behind in skill). Otherwise it ends at month 48 with a 0 to 100 score over six dimensions: level, wealth, health and dignity, skill, risk control and network.

What makes this hard:

- **Long horizon.** About 230 decisions, so about 460 tool calls. Small leaks, such as one stat neglected or risky shortcuts piling up, end runs late.
- **Incomplete information.** Thresholds, formulas and hidden risk are not published. Story effects are unknown until chosen. Official evaluation uses a different dataset and possibly different parameters.
- **Scoring rewards consistency and economy.** Live play is the mean of three runs, so one failure costs a lot. Token efficiency is measured per surviving month, and the whole conversation is resent on each call.

Our strategy therefore has four priorities, in order: survive to month 48; keep every dimension away from persistent weakness; climb levels early because salary compounds with level; finish with health, dignity and risk control protected.

## 2. The Skills and their responsibilities

| Skill | Responsibility | When it is used |
| --- | --- | --- |
| `career-run-loop` | Entry point. Turn protocol (observe, decide, take_action, one game call per turn), phase detection and routing, note format, when to measure, error recovery, end detection, token discipline. | Loaded first, at the start of every game and after any context reset. |
| `state-assessment` | Turns the current state into five outputs: mode (RECOVER, BALANCED, PUSH), weakest growth dimension, wellbeing trend, calendar position, risk flags. Holds the near-limit response for every failure direction, and what to do after a review grade or promotion. | Before every decision, and at once after a grade, promotion or warning. |
| `event-choice` | Picks a story option: estimates each option's likely effect from its text, flags hidden-risk cues, applies the mode rule and tie-breakers, measures effects when unsure. | Every story event and follow-up step. |
| `quarterly-plan` | Spends the 3 Energy points one action at a time and picks the main action, using the effects shown in the observation, the mode and the 48-month plan. Holds `reference/public_rules.md`, a compact restatement of the published tables. | Each quarterly Energy phase and main action phase. |

The split follows the decision types the game presents. Each Skill can be judged on its own, and each body stays short, which matters because a loaded body is resent on every later call.

We use no scripts. The state is a handful of numbers that the model can compare. Scripts would add tool calls and rule risk without a clear gain. We will revisit this only if logs show repeated arithmetic or tracking errors.

## 3. Information the agent uses

All of it comes from public documents or from the official interface during the current run:

- **Visible stats** from `observe`: Health, Dignity, Skill, Network, Output, Wealth, Level, months at level, Energy, and the month and quarter.
- **Event and choice text** from `observe`, read fresh every decision.
- **The `events` text** in `observe`: salary, half-year talk, review grade, promotion notice, warnings.
- **Quarterly option effects**: in the Energy and main action phases the observation lists each option's cost and stat changes for this run. The agent reads these instead of carrying numbers in the Skills.
- **Measured story effects**: `check_latest_logs` returns the exact effect of a recent choice. The agent calls it only when a choice was uncertain or a stat moved unexpectedly.
- **Its own notes**: a fixed terse format (month, level, mode, stats, own risk count, last grade, reason, optional lesson learned). Notes come back through `check_latest_logs`, so the agent can rebuild its state after a context reset.
- **Public handbook**: read once per game through `show_employee_handbook`, or from the reference file.

The Skills contain no event names, quoted situations, dataset outcomes or unpublished thresholds. The numeric bands they use (for example "Health 3 or lower means RECOVER") are stated in the Skills as our own safety margins on the published 0 to 10 scales, not as game rules.

## 4. How the outputs combine into a decision

1. `career-run-loop` observes and detects the phase.
2. `state-assessment` produces mode, weakest dimension, trend, calendar and risk flags from the observation and recent notes.
3. The phase Skill decides:
   - story event: `event-choice` estimates each option's effects from cue types, rejects hidden-risk options, then picks by mode: RECOVER protects the weakest wellbeing stat, BALANCED grows the weakest of Skill, Network and Output, PUSH favours Output before a review. Ties go to wellbeing, then avoiding risk, then the weakest growth stat;
   - quarter end: `quarterly-plan` reads the shown effects, spends Energy (by default three positive 1-point actions aimed at the weakest areas; 2-point actions only when justified), then picks the main action from a situation table.
4. `career-run-loop` sends `take_action` with the choice number and a note, then repeats.

Example: month 14, Health 5 and falling for two quarters, Network lowest. State assessment says RECOVER, weakest Network. At the quarter end this gives Health recovery, Mental recovery or Health recovery, then Network maintenance, and the main action Repair a key relationship. In story events it gives the option that protects Health and keeps relationships, with no shortcuts.

### Planning across 48 months

- Months 1 to 18: build Skill and Network so promotions come early.
- Months 19 to 36: convert into Output before each review.
- Months 37 to 48: stop taking risk; defuse, recover and repair so the ending dimensions finish strong.

The review cycle shapes the middle: the two quarter ends before a review favour Output and visibility. A weak grade switches the next half-year to performance recovery, because the handbook says two weak reviews end the run.

## 5. Main risks and how the design addresses them

| Risk | Mitigation |
| --- | --- |
| The agent stops before month 48 | Run loop and manifest: never stop until the game-over signal; if a turn would end, observe. The runner also re-prompts. |
| Token growth over ~460 calls (no history compression at a 1M context) | Two calls per decision, one-line reasoning, notes under 40 words, logs only when needed, never the full log resource, Skills loaded once, compact bodies. |
| Malformed or racing actions | Choice numbers only from the current observation; one game tool call per turn; retry once after an error, then the safest valid option. |
| Hidden risk building up silently | Own risk count in every note, refusal of shortcut-type options, Defuse legacy risk and Lay low when the count rises, periodic defusing in the second half. |
| Wellbeing eroded by 2-point actions | Default is three 1-point actions; 2-point actions are gated on comfortable, non-falling Health and Dignity. |
| Weak reviews | Grade tracked in notes; one weak grade triggers a performance-first half-year. |
| Overfitting to the dev dataset | Decisions use option-text cue types and in-run measurements, never event recognition. Numbers come from the current observation. |
| Docs drifting from Skills | This document is updated with every Skill change and checked before each submission. |

## 6. Next steps

Measure the first full runs with the competition model: survival, score by dimension, tokens per month, and where decisions went wrong. Change one thing at a time and record each change with its log evidence.
