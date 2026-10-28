# Skills design

Team PHP Security, submission `php-career-survival`. JiuwenSwarm `0.2.4b3`, single-agent mode, model `deepseek-v4-flash`.

This document describes the four Skills as submitted: what each is for, how they divide the work, what information each uses, and how their outputs combine into one decision. The decision approach as a whole, the evidence behind it, its risks and how it generalises are in `decision_report.md`.

## 1. Why four Skills

The game asks for three kinds of decision, which differ in information and in the stakes of a mistake:

- **story events** (up to three a month): text options with no effects shown, real trade-offs, and the main source of hidden risk, which the agent has to judge from the text;
- **quarterly Energy** (16 times): up to three purchases from seven actions, with effects shown in the observation;
- **quarterly main action** (16 times): one of eight actions or none, with effects shown.

Behind all three sits one shared judgement: how healthy, how exposed and how close to a review the career is right now. We split the Skills along those lines. One Skill runs the loop, one makes the shared judgement, and one handles each decision type. Energy and the main action share a Skill because they are planned together.

Two design choices run through all four:

- **Numbered steps, one rule per line, filters before preferences.** Test games with a smaller model showed that rules written as prose were skipped. A numbered step is harder to skip, and a filter that runs first cannot be undone by a later preference.
- **The deciding condition is written where it is used.** Each decision Skill starts with the same mode check and lists the recover conditions in full, including the risk trigger, instead of pointing to a definition elsewhere. Test games showed a model recording a high risk signal in its note for months without switching mode when the trigger was only a cross-reference.

A loaded Skill body stays in the conversation and is resent on every later model call (about 460 calls in a full game), so length has a direct token cost. Each Skill is about 1,000 to 1,150 words; when a rule was added, a duplicate elsewhere was removed so the Skills did not grow.

## 2. The Skills

### `career-run-loop` (entry point)

**Purpose.** Run one complete game reliably and cheaply.

**Responsibilities.**
- **Setup:** call the game tools directly (they are in the tool list), load the other three Skills once, read the handbook at most once, call `new_game` exactly once.
- **Turn protocol**, five numbered steps: observe; read `events` and update the state; **mode check**; decide with the Skill for the phase; act.
  - The mode check sets the risk signal first, from the latest remark whether it warns or reassures (a reassuring one resets it), then works the mode out afresh from `state-assessment`. Neither is copied from the last note. A signal of high or crit means recover mode with `risk` as the reason.
  - **Observe before every decision**, because `take_action` returns no state.
  - **Exactly one game tool call per turn**, because calls in the same turn may run concurrently and return a stale state. Never two observes in a row.
- **Phase detection** from the observation's structure (game over, Energy phase, main action phase, story event, acknowledgement) and routing to the right Skill.
- **Note schema**, one form for every action, under 40 words:
  `M<month> L<level> <MODE> H D S N O W | R<risk> <signal> B<incidents> | G<grade> nextRev M<month> (<months to review>) win <yes/no> | <reason>`.
  Recover mode carries its reason (`REC(H4)`); at a quarter end the reason also carries the plan (`E:PR,NM,HR main:KeyProj`). The months-to-review figure makes the agent show the arithmetic behind the pre-review window.
- **Measuring:** `check_latest_logs` with a small count only after a close call, an unexplained stat move or a resume; never the full log resource.
- **Errors:** observe, retry once, then the safest valid option; never `new_game`.
- **Ending:** only on the game's own flags. If a turn would end early, observe instead.
- **Token discipline:** one line of reasoning per decision; never restate the observation or the rules.

**Uses.** The observation structure, tool results, the other Skills' outputs.

### `state-assessment`

**Purpose.** Turn the current state and recent history into the outputs every decision uses. Seven numbered steps; the risk position comes first because the mode depends on it.

| Output | How it is decided |
| --- | --- |
| Hidden-risk position | **Risk signal** (none, low, high, crit) from the **latest** remark on how things stand, warning or reassuring, so reassurance resets it; a remark more worrying than the last counts at least as high. **Warned this quarter:** any note since the last quarter end shows high or crit. **Incident count B**, raised only by the game's own incident message in `events`, never by story text. A **caution window** until two quarter ends have passed after an incident. **Risk total R** counts risky choices, not their size: +1 per quarterly option taken whose shown HiddenRisk is positive (−1 if negative), +1 per story option taken with a risk cue. **Current risk evidence** = signal high or crit, or an incident inside the window. **Fallback:** if no remark about risk has arrived for a whole quarter, R at 2 or more also counts. |
| Mode: REC, BAL or PUSH | **REC** if any of seven lines holds: Health or Dignity 4 or lower; either fallen at two quarter ends in a row; Wealth 0 or lower; **Network low** (0, fallen at two quarter ends in a row, or below half its highest value at the current level); risk signal high or crit, or an incident inside the caution window; a warning since the last quarter end; a C or D grade with the deadline quarter next. **PUSH** only when Health and Dignity are both 7 or higher and not falling, the signal is none or low with no incident, and the deadline quarter is next. **BAL** otherwise. |
| Weakest growth stat | The one of Skill, Network and Output that grew least over the last two quarter ends, or the one feedback names; Output if two are close before a review. |
| Wellbeing trend | Health and Dignity rising, flat or falling over the last two quarter ends. |
| Review calendar | Quarter ends every 3 months and a review every 6 (published). Before the first grade, `nextRev` is month 6, stated as a number so it cannot be miscounted; each later `nextRev` is counted from the month a grade actually arrives. Each half-year has a **build quarter** (grow and recover) and a **deadline quarter** (the last quarter end before `nextRev`: push Output). The **pre-review window** is open when the review is 2 or fewer months away, or due and not yet graded. C is a warning (push harder next deadline quarter); after a D, our policy treats the next review as survival-critical. |

It also holds the **risk response** (Defuse on current evidence, on R at 2 or more, or after a warning during the quarter, but Lay low only on current evidence; only the safest story options at crit; Lay low inside the caution window, except that the key project comes first before the first promotion up to month 12, and after a D until the next review), the **near-limit response** for each published failure direction (health, dignity, weak reviews, network, wealth, skill) and the **post-promotion rule** (take the new values as the baseline, then rebuild Output and Network straight away).

Every numeric band and time window is stated as our own safety margin on the published scales. Rules that come from the in-game handbook (repeated weak reviews and a second serious blow-up end the run) are attributed to it, and the agent confirms them with `show_employee_handbook`.

**Uses.** Visible stats and month from `observe`; the `events` text; the agent's own recent notes.

### `event-choice`

**Purpose.** Choose a story option from its text alone, in a way that still works when wording and order change.

**Procedure: ten numbered steps.**
1. Mode check, with the recover conditions listed in full.
2. Read every option and estimate its effect with the cue table.
3. **Health filter:** with Health 5 or lower, strike every option that may cost Health.
4. **Risk filter:** strike every risk-cue option; if all have one, keep the one that surfaces or fixes the problem openly.
5. **Money filter:** with Wealth 1 or lower, strike options that cost money.
6. **Growth filter:** until the first promotion or month 12, whichever comes first, and in every pre-review window, strike options that may cost Network or Output while another option remains; refusing, declining or stepping away is named as a likely Network cost.
7. Mode rule (REC protects the stat behind REC; BAL advances the weakest growth stat without pushing wellbeing to 5 or lower; PUSH takes the strongest visible gain while wellbeing is 7 or higher).
8. Tie-breakers: weaker wellbeing stat, then risk, then weakest growth stat (Output first close to a review), then relationships.
9. Act; add 1 to R if the option taken carries a risk cue.
10. Measure only when it matters.

**Cue table.** General option types in our own words, each with likely effects: principled, cooperative, developing ability, effortful or ambitious, open delivery, **boundary** (declining a request or protecting rest: helps wellbeing, likely costs Network or Output), passive, hostile, costs money, and the **risk cue** (a shortcut, cover-up, bending rules, blame-shifting, or accepting a known problem in the hope it never surfaces). The table is labelled as our estimates, to be corrected by measurement.

**Pre-review window.** While it is open, the growth filter outranks the mode rule and every preference; the agent starts no formal escalation, avoids flat refusals and stepping away, prefers a partial yes, a smaller or later version of the request, or a private word, and, if every option costs something, gives up Network before Output.

**Special cases.** Before the first quarter end (no recovery yet, so protect Health); low Network (cooperative options); after a D (Output and visible work); the last year (the safest option unless a stat is behind); follow-up steps (a new decision; prefer the open, repairing option).

**Uses.** Event and option text; the state-assessment outputs; lessons kept in the notes.

### `quarterly-plan`

**Purpose.** Spend the 3 Energy points and choose the main action as one package.

**Energy, first matching rule wins.** The rules assume the published costs; if the observation shows other costs or another budget, the same priorities apply in the same order. Before planning, the agent looks back at its notes since the last quarter end and writes `warned` in the quarter note if any showed a high or crit signal; that is what rule 2 checks.
1. Health or Dignity in REC: recovery on the lower one until both are above 5.
2. **Risk evidence:** a high or crit signal now or at any point since the last quarter end, or an incident inside the caution window: Defuse legacy risk plus Health recovery or Network maintenance, even in the deadline quarter.
3. **Deadline quarter:** top up Network and Output while they are still rising (judged from the agent's own observations); leftover points to Defuse if R is 2 or more, otherwise recovery.
4. Risk total 2 or more: as rule 2.
5. Just promoted: Prepare report materials, Network maintenance, then Health recovery or another report.
6. Growth default, after the opening quarters and only while Health is 6 or higher, not falling, with no risk or performance warning: Skill learning plus Health recovery.
7. Otherwise three 1-point actions on the greatest need.

**Hard rules.** No 2-point Health or Dignity costs in the first two quarter ends. High-intensity work only in PUSH, after leaving the entry level, with R at 0 and no incident, never twice running, and never when its shown effects add HiddenRisk. Network maintenance at least every other quarter. The reserve option only if every action would hurt. One action is bought per call.

**Main action, first matching line wins.** Health 4 or lower → Lay low and reduce risk. Not yet promoted, up to month 12 → Apply for a key project, unless its shown effects add HiddenRisk. Current risk evidence → Lay low, except after a D grade until the next review (key project; Energy still defuses). Network low, or Dignity the reason for REC → Repair a key relationship. Otherwise → Apply for a key project, including in the deadline quarter and after a weak grade. Every main action's shown effects are checked for HiddenRisk first.

**Across the 48 months.** First year: protect wellbeing, key project every quarter, aim to be promoted early. Middle years: grow Skill in build quarters, push Output with 1-point actions in deadline quarters, rebuild after each promotion. Last year: stop adding risk; defuse, recover and repair so the ending dimensions finish strong. If a promotion window passes and time at level keeps growing, the next two quarters go to the weakest growth stat.

**Reference.** `reference/public_rules.md` restates the published tables with a source line, for use only when the handbook has not been read in the run.

**Uses.** Quarterly options with their shown effects; the state-assessment outputs; the note from the previous quarter end.

## 3. How the outputs combine into a decision

```
observe ──> career-run-loop: phase?
              │
              ├─ events text ──> state-assessment ──> risk (signal, R, B, window) → mode
              │                                       weakest stat, trend, calendar, pre-review window
              │                                              │
              ├─ story event ──────────> event-choice <──────┤  filters (Health, risk, money, growth)
              │                                              │  → mode rule → tie-breaks
              └─ Energy / main action ─> quarterly-plan <────┘  shown effects → first matching rule
                                               │                → one buy per call
                         take_action(choice, note in schema) ──> next observe
```

**Example.** Month 12, quarter end. The review that arrived this month gave B and a promotion. Health is 6 and falling, Network is the lowest growth stat, R is 1, and the latest risk remark mentions a small risk (signal low).
- *State assessment:* no recover line fires, so BAL; weakest stat Network; Health falling; the next review is expected at month 18, so this is the build quarter and month 15 will be the deadline quarter; the pre-review window is closed; no current risk evidence.
- *Quarterly plan:* Energy rules 1 to 4 do not apply (no wellbeing REC, no risk evidence, not a deadline quarter, R below 2), so the promotion rule applies: Prepare report materials, Network maintenance, and Health recovery because Health is below 8, one per call. Main action: already promoted, no risk evidence, Network not low, so Apply for a key project.
- *Story events that month:* options that advance Network without lowering Health further, with every risk cue struck first.

If the next HR remark described risk as building, the following note would show `REC(risk)`, the next quarter end would buy Defuse legacy risk first, and the main action would be Lay low and reduce risk.

## 4. Information flow and memory

The Skills never rely on the model keeping the whole run in context. The **note** written with every action carries the full state: stats, mode, risk position, last grade, next review and the reason. It is echoed back by `check_latest_logs`, so after a context reset or a continuation message the agent reads the last few entries and carries on with the same state and policy. The policy itself lives in the Skills and in the manifest instruction, which the platform keeps in the system prompt.
