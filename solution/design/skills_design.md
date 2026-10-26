# Skills design

Team PHP Security, submission `php-career-survival`. JiuwenSwarm `0.2.4b3`, single-agent mode, model `deepseek-v4-flash`.

This document describes the four Skills as submitted: what each is for, how they divide the work, what information each uses, and how their outputs combine into one decision. The decision approach as a whole, its risks and how it generalises are in `decision_report.md`.

## 1. Why four Skills

The game asks for three kinds of decision, which differ in information and in the stakes of a mistake:

- **story events** (up to three a month): text options with no effects shown, real trade-offs, and a source of hidden risk the agent has to judge from the text;
- **quarterly Energy** (16 times): up to three purchases from seven actions, effects shown in the observation;
- **quarterly main action** (16 times): one of eight actions or none, effects shown.

Behind all three sits one shared judgement: how healthy, how exposed and how close to a review the career is right now. We split the Skills along those lines. One Skill runs the loop, one makes the shared judgement, and one handles each decision type (Energy and main action share a Skill because they are planned together).

Each Skill is under about 1,100 words. A loaded Skill body stays in the conversation and is resent on every later model call, so length has a direct token cost across about 460 calls. The split also lets each Skill be judged on its own: it says what it decides and when to use it, and gives ordered, executable rules.

## 2. The Skills

### `career-run-loop` (entry point)

**Purpose.** Run one complete game reliably and cheaply.

**Responsibilities.**
- Setup: call the game tools directly (they are in the tool list), load the other three Skills once, read the handbook at most once, call `new_game` exactly once.
- Turn protocol: **observe before every decision**, because `take_action` returns no state; **exactly one game tool call per turn**, because calls in the same turn may run concurrently and return a stale state; never two observes in a row.
- Phase detection from the observation's structure (game over, Energy phase, main action phase, story event, acknowledgement) and routing to the right Skill.
- Reading the `events` text each turn (salary, remarks, grades, promotions, warnings, incidents) and passing it to `state-assessment`.
- The fixed note schema: `M<month> L<level> <MODE> H D S N O W | R<risk> <signal> B<incidents> | G<grade> nextRev M<month> | <reason>`, under 40 words, plus an optional lesson.
- When to measure (`check_latest_logs` with a small count) and when not to (never the full log resource).
- Error recovery: observe, retry once, then the safest valid option; never `new_game`.
- End detection from the game's own flags; never stop before it.
- Token discipline: one line of reasoning per decision.

**Uses.** The observation structure, tool results, the other Skills' outputs.

### `state-assessment`

**Purpose.** Turn the current state and recent history into five outputs that every decision uses.

| Output | How it is decided |
| --- | --- |
| Mode: REC, BAL or PUSH | REC on any of: Health or Dignity low or falling twice, Wealth at or below 0, Network low, high risk signal or a recent incident, a weak grade with the deadline quarter next, a warning since the last quarter end. PUSH only when wellbeing is comfortable and steady, risk is low, and the deadline quarter is next. BAL otherwise. |
| Weakest growth stat | The one of Skill, Network and Output that grew least, is named in feedback, or is lowest; Output when close before a review. |
| Wellbeing trend | Health and Dignity over the last two quarter ends, from the notes. |
| Review calendar | Quarter ends every 3 months, reviews every 6. Each half-year has a **build quarter** (right after a review: grow Skill and Network, recover) and a **deadline quarter** (the last quarter end before the next expected review: push Output). C is a warning, D an emergency. |
| Hidden-risk position | **Risk total R** from the HiddenRisk values the game shows on quarterly options taken, plus 1 per story option taken with a risk cue. **Risk signal** (none, low, high, crit) from the severity of the monthly remarks. **Incident count B.** After the first incident the rest of the run is played with much more caution. |

It also holds the near-limit response for each published failure direction (health, dignity, hidden risk, weak reviews, network, wealth, skill), the post-promotion rule (re-baseline, then rebuild Output and Network straight away) and the opening rule (no 2-point Health or Dignity costs in the first two quarters).

Every numeric band and time window in it is stated as our own safety margin on the published scales. Rules that come from the in-game handbook (repeated weak reviews and a second serious blow-up end the run) are attributed to it, and the agent confirms them when it reads `show_employee_handbook`.

**Uses.** Visible stats and month from `observe`; the `events` text; the agent's own recent notes.

### `event-choice`

**Purpose.** Choose a story option from text alone, in a way that still works when wording and order change.

**Procedure.** Take the five outputs; read every option; estimate effects per stat from a cue table of general option types in our own words (principled, cooperative, developing ability, effortful or ambitious, open delivery, passive, hostile, risk cue, costs money); a risk cue is a shortcut, cover-up, bending rules, blame-shifting or betting a known problem will not surface; mark risk cues; apply the mode rule; break ties (weaker wellbeing stat, then risk, then weakest growth stat, then relationships); act; add 1 to R if a risk-cue option was taken.

**Special cases.** Before the first quarter end (no recovery yet, so protect Health), after the first incident or with a high signal (no risk cues at all; if every option has one, the one that surfaces the problem openly), low Network (cooperative), last year (safest), follow-up steps (decide afresh, prefer the repairing option).

**Measuring.** After a close call or an unexplained stat move, read the last few log entries, which give the exact effect, and keep one lesson in the next note.

**Uses.** Event and option text; the five outputs; lessons in the notes.

### `quarterly-plan`

**Purpose.** Spend the 3 Energy points and choose the main action as one package.

**Procedure.** Read the shown costs and effects (including HiddenRisk) from the observation. Plan Energy with the first matching rule: recover wellbeing; defuse risk; rebuild after a promotion; deadline-quarter Output push with 1-point actions; after the opening quarters, Skill learning paired with Health recovery while Health is 6+ and no lower than at the last quarter end and no risk or performance warning has arrived since then; otherwise three 1-point actions on the weakest areas. Buy one action per call. Then choose the main action with the first matching row: lay low on moderate risk evidence (R 2+, a high signal, an incident in the last 6 months) or low Health; repair a relationship when Network or Dignity is the problem; otherwise apply for a key project, including in the deadline quarter and after a weak grade.

**Hard rules.** No 2-point Health or Dignity costs in the first two quarter ends. High-intensity work only in PUSH, after leaving the entry level, with zero risk and no incident, never twice running, and not when its shown effects add HiddenRisk. Network maintenance at least every other quarter. Reserve only if every action would hurt.

**48-month plan.** First year: protect wellbeing in the opening quarters, then pair Skill learning with recovery whenever the state allows it, aim to leave the entry level early, and answer the first weak grade at once. Middle two years: build quarters grow Skill, deadline quarters push Output, key projects throughout, rebuild after each promotion. Last year: stop adding risk; defuse, recover and repair so the ending dimensions finish strong.

**Reference.** `reference/public_rules.md` restates the published tables with a source line, for use only when the handbook has not been read in the run.

**Uses.** Quarterly options with their shown effects; the five outputs; the note from the previous quarter end.

## 3. How the outputs combine into a decision

```
observe ──> career-run-loop: phase?
              │
              ├─ events text ──> state-assessment ──> mode, weakest stat, trend, calendar, risk (R, signal, B)
              │                                              │
              ├─ story event ──────────> event-choice <──────┤  cue estimates → reject risk → mode rule → tie-breaks
              └─ Energy / main action ─> quarterly-plan <────┘  shown effects → first matching rule → one buy per call
                                               │
                         take_action(choice, note in schema) ──> next observe
```

Example. Month 12, quarter end. The review that arrived this month gave B and a promotion, Health is 6 and falling, Network is the lowest growth stat, R is 1 and the risk signal is low. State assessment gives BAL, weakest Network, Health falling, the build quarter (the next review is expected at month 18, so month 15 will be the deadline quarter), risk moderate. Quarterly plan: the promotion rule applies first (Prepare report materials, Network maintenance, Health recovery because Health is below 8), bought one per call, then Apply for a key project. In story events that month, event choice picks options that advance Network without lowering Health further and rejects any risk cue.

## 4. Information flow and memory

The model keeps the whole run in context only if nothing is lost, so the Skills never rely on that. The **note** written with every action carries the full state (stats, mode, risk, grade, next review, reason). It is echoed back by `check_latest_logs`, so after a context reset or a continuation message the agent reads the last few entries and continues with the same state and policy. The policy itself lives in the Skills and in the manifest instruction, which the platform keeps in the system prompt.
