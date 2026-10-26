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
- Turn protocol as five numbered steps: observe; read `events` and update the state; **mode check**; decide with the Skill for the phase; act. **Observe before every decision**, because `take_action` returns no state; **exactly one game tool call per turn**, because calls in the same turn may run concurrently and return a stale state; never two observes in a row.
- Phase detection from the observation's structure (game over, Energy phase, main action phase, story event, acknowledgement) and routing to the right Skill.
- Reading the `events` text each turn (salary, remarks, grades, promotions, warnings, incidents) and passing it to `state-assessment`.
- One note schema for every action, story or quarterly: `M<month> L<level> <MODE> H D S N O W | R<risk> <signal> B<incidents> | G<grade> nextRev M<month> | <reason>`, under 40 words. REC carries its reason (`REC(H4)`); at a quarter end the reason field also carries the plan (`E:PR,NM,HR main:KeyProj`).
- When to measure (`check_latest_logs` with a small count) and when not to (never the full log resource).
- Error recovery: observe, retry once, then the safest valid option; never `new_game`.
- End detection from the game's own flags; never stop before it.
- Token discipline: one line of reasoning per decision.

**Uses.** The observation structure, tool results, the other Skills' outputs.

### `state-assessment`

**Purpose.** Turn the current state and recent history into the outputs every decision uses. It is written as seven numbered steps so a smaller model cannot skip one. The risk position comes first because the mode depends on it.

| Output | How it is decided |
| --- | --- |
| Mode: REC, BAL or PUSH | REC on any of seven listed lines: Health or Dignity low, or falling twice; Wealth at or below 0; Network low; current risk evidence; a warning since the last quarter end; a weak grade with the deadline quarter next. PUSH only when wellbeing is comfortable and steady, risk is low, and the deadline quarter is next. BAL otherwise. |
| Weakest growth stat | The one of Skill, Network and Output that grew least, is named in feedback, or is lowest; Output when close before a review. |
| Wellbeing trend | Health and Dignity over the last two quarter ends, from the notes. |
| Review calendar | Quarter ends every 3 months, reviews every 6, with the first review expected six months after the start (the published calendar) and each later `nextRev` counted from the month the grade actually arrived. Each half-year has a **build quarter** and a **deadline quarter** (the last quarter end before `nextRev`: push Output). C is a warning. After a D, our policy is to treat the next review as survival-critical: push Output and visibility and take no optional risk. |
| Hidden-risk position | **Risk total R** from the HiddenRisk values the game shows on quarterly options taken, plus 1 per story option taken with a risk cue. **Risk signal** (none, low, high, crit) from the **most recent** risk remark only; older remarks never count. **Incident count B** and a **caution window** that lasts until two quarter ends have passed after an incident. **Current risk evidence** = signal high or crit, or an incident inside the window; R alone triggers Defuse, never Lay low. |

It also holds the near-limit response for each published failure direction (health, dignity, hidden risk, weak reviews, network, wealth, skill), the post-promotion rule (re-baseline, then rebuild Output and Network straight away) and the opening rule (no 2-point Health or Dignity costs in the first two quarters).

Every numeric band and time window in it is stated as our own safety margin on the published scales. Rules that come from the in-game handbook (repeated weak reviews and a second serious blow-up end the run) are attributed to it, and the agent confirms them when it reads `show_employee_handbook`.

**Uses.** Visible stats and month from `observe`; the `events` text; the agent's own recent notes.

### `event-choice`

**Purpose.** Choose a story option from text alone, in a way that still works when wording and order change.

**Procedure.** Ten numbered steps: mode check (REC conditions listed); read every option; **Health filter** (with Health 5 or lower, strike every option that may cost Health); **risk filter** (strike every risk-cue option); money filter; **growth filter** until the first promotion (strike options that may cost Network or Output while another option remains); mode rule; tie-breakers; act; measure if it matters. Effects per stat come from a cue table of general option types in our own words (principled, cooperative, developing ability, effortful or ambitious, open delivery, passive, hostile, risk cue, costs money); a risk cue is a shortcut, cover-up, bending rules, blame-shifting or betting a known problem will not surface. The filters run before any preference, so no mode rule can bring back a Health-costing or risky option. Ties: weaker wellbeing stat, then risk, then weakest growth stat, then relationships.

**Special cases.** Before the first quarter end (no recovery yet, so protect Health); inside the caution window or with a high signal (no risk cues at all; if every option has one, the one that surfaces the problem openly); low Network (cooperative); after a D (prefer Output and visible work); last year (safest); follow-up steps (start again at step 1, prefer the repairing option).

**Measuring.** After a close call or an unexplained stat move, read the last few log entries, which give the exact effect, and keep one lesson in the next note.

**Uses.** Event and option text; the five outputs; lessons in the notes.

### `quarterly-plan`

**Purpose.** Spend the 3 Energy points and choose the main action as one package.

**Script.** At the first Energy observation the agent runs `script/plan_quarter.py` once through the `bash` tool, passing the state it already holds as `key=value` arguments (stats, Energy, last grade and its month, risk total, signal, incidents, warnings, the last two quarter-end notes, last quarter's Energy codes, the observed limits `lim`, and the recovery gains shown on the options). It prints one line: mode, next review, deadline flag, top-up targets, Energy codes in order, main action and a short reason. The script applies exactly the rules below, so the model only executes and checks shown effects (HiddenRisk, opening-quarter costs). Standard library only; no file, network, environment or subprocess access. On an error the agent applies the written rules (fallback section).

**Procedure.** Read the shown costs and effects (including HiddenRisk) from the observation. Plan Energy with the first matching rule: recover wellbeing; in a deadline quarter (next review 3 months or less away) or any quarter after a D, top up whichever of Network and Output is still below its observed limit (`lim`: a stat that did not rise after a spend on it at this level, tracked in the notes); when all growth stats are capped, spare points go to Health and Dignity, with leftover points to risk or recovery; defuse risk; rebuild after a promotion; after the opening quarters, Skill learning paired with Health recovery while Health is 6+ and no lower than at the last quarter end and no risk or performance warning has arrived since then; otherwise three 1-point actions on the weakest areas. Buy one action per call. Then choose the main action with the first matching line: Health 4 or lower → lay low; **not yet promoted → Apply for a key project every quarter**; current risk evidence (never a stale signal or R alone) → lay low; Network or Dignity the problem → repair a relationship; otherwise Apply for a key project, including in the deadline quarter and after a weak grade.

**Hard rules.** No 2-point Health or Dignity costs in the first two quarter ends. High-intensity work only in PUSH, after leaving the entry level, with zero risk and no incident, never twice running, and not when its shown effects add HiddenRisk. Network maintenance at least every other quarter. Reserve only if every action would hurt.

**48-month plan.** First year: protect wellbeing in the opening quarters, take a key project every quarter, pair Skill learning with recovery only when the growth default applies, aim to be promoted early, and answer every weak grade at once (after a D, the next review is treated as survival-critical). Middle two years: build quarters grow Skill, deadline quarters push Output, key projects throughout, rebuild after each promotion. Last year: stop adding risk; defuse, recover and repair so the ending dimensions finish strong.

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

Example. Month 12, quarter end. The review that arrived this month gave B and a promotion, Health is 6 and falling, Network is the lowest growth stat, R is 1 and the latest risk remark mentions a small risk (signal low). State assessment gives BAL (no REC line fires), weakest Network, Health falling, the build quarter (the next review is expected at month 18, so month 15 will be the deadline quarter), no current risk evidence. Quarterly plan: the promotion rule applies first (Prepare report materials, Network maintenance, Health recovery because Health is below 8), bought one per call, then Apply for a key project. In story events that month, event choice picks options that advance Network without lowering Health further and rejects any risk cue.

## 4. Information flow and memory

The model keeps the whole run in context only if nothing is lost, so the Skills never rely on that. The **note** written with every action carries the full state (stats, mode, risk, grade, next review, reason). It is echoed back by `check_latest_logs`, so after a context reset or a continuation message the agent reads the last few entries and continues with the same state and policy. The policy itself lives in the Skills and in the manifest instruction, which the platform keeps in the system prompt.
