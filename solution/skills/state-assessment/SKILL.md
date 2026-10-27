---
name: state-assessment
description: Works out the current play mode (REC, BAL or PUSH), the weakest growth stat, the wellbeing trend, the review calendar and the hidden-risk position in the Career Survival Agent game. Use before every event choice and quarterly plan, and at once whenever observe's events text shows a review grade, a promotion, a warning, a risk remark or a serious incident.
---

# State assessment

Work through the steps in order. Result: one line, for example `BAL weak=N H= D- nextRev M18 R1 low B0`, always ending with the required field `Pre-review window: yes/no (next review month N)` (Step 5).

Every number and time window here is **our own safety margin** on the published scales, not a simulation threshold.

## Step 1: risk position (do this first; the mode depends on it)

1. **Risk signal = the most recent remark about risk** in `events`. Older remarks never count.
   - The latest remark is reassuring or says nothing about risk: `none`.
   - It mentions risk as small or passing: `low`.
   - It describes risk as building or serious: `high`.
   - It describes harm as close at hand: `crit`.
   - A remark more worrying than the previous one counts at least as `high`.
2. **Incidents `B`**: add 1 for each message that problems have turned into actual damage. The in-game handbook lists a second serious blow-up as a run ending (confirm in `show_employee_handbook`).
3. **Caution window**: after an incident, the window lasts until two quarter ends have passed.
4. **Risk total `R`** (start at 0, never below 0). R counts risky choices, not their size:
   - each quarterly option you take whose `status_updates` show a positive `HiddenRisk`: add 1; a negative one: subtract 1;
   - each story option you take that carries a risk cue (see `event-choice`): add 1.
5. **Current risk evidence** means: risk signal `high` or `crit`, or an incident inside the caution window. A stale remark never counts. **Fallback:** if no remark about risk (not even a reassuring one) has arrived for a whole quarter, R at 2 or more also counts.

## Step 2: mode

REC (recover) if **any** line is true:
1. Health or Dignity is 4 or lower.
2. Health or Dignity has fallen at two quarter ends in a row.
3. Wealth is 0 or lower.
4. Network is low: it is 0, it fell at two quarter ends in a row, or it is below half its highest value at your current level.
5. There is current risk evidence (Step 1.5).
6. A warning about health, dignity, performance, relationships, money or risk has arrived since the last quarter end.
7. The last grade was C or D and the next quarter end is the deadline quarter.

PUSH if **all** are true:
1. Health and Dignity are both 7 or higher and not falling.
2. Risk signal is `none` or `low`, and there has been no incident.
3. The next quarter end is the deadline quarter.

Otherwise BAL (balanced), the normal mode.

Write which REC line fired in the reason, for example `REC(H4)` or `REC(risk)`.

## Step 3: weakest growth stat

1. Of Skill, Network and Output, take the one that grew least over the last two quarter ends.
2. If feedback names one, take that one.
3. If two are close and a review is next, take Output.

## Step 4: wellbeing trend

For Health and Dignity, mark rising (`+`), flat (`=`) or falling (`-`) from the last two quarter ends. A falling trend matters even when the value looks fine.

## Step 5: review calendar

1. Quarter ends are months 3, 6, 9 … 48. A review and promotion window follow every 6 months.
2. Before any grade has arrived, expect the first review 6 months after the start (the published six-monthly review calendar). After that, note the month each grade actually arrives in `events`; the next review is expected 6 months later. Write it as `nextRev`.
3. The **build quarter** is the first quarter end after a review: grow and recover.
4. The **deadline quarter** is the last quarter end before `nextRev`: push Output.
   **Pre-review window** (show the arithmetic): months to review = `nextRev` minus the current month. Window = yes if months to review is 2 or less, or if the current month is at or past `nextRev` and that review's grade has not arrived. Otherwise no.
5. Grades:
   - S, A or B: keep the plan.
   - C: a warning. Push Output harder in the next deadline quarter.
   - D: our policy is to treat the next review as survival-critical. Push Output and visibility and take no optional risk until it has passed.
6. The in-game handbook lists repeated weak reviews as a run ending (confirm in `show_employee_handbook`). Answer every weak grade at once.

## Step 6: risk response

1. Current risk evidence: Defuse legacy risk at the next quarter end and refuse every risk-cue option.
2. Signal `crit`: also take only the safest story options.
3. R at 2 or more (our margin) without current evidence: Defuse legacy risk at the next quarter end. Do not lay low for R alone (except under the Step 1.5 fallback).
4. Inside the caution window: refuse every risk-cue option and keep R at 0. Defuse at each quarter end in the window, and Lay low as the main action (before your first promotion and up to month 12 the key project comes first).

## Step 7: near-limit checks

| Direction | Early sign | Response |
| --- | --- | --- |
| Health reaching zero | Health 4 or lower, or falling | REC: Health recovery first; refuse Health-costing options; Lay low if Health is 3 or lower |
| Dignity low for a sustained period | Dignity 4 or lower, or falling | REC: Mental recovery and Network maintenance; Repair a key relationship |
| Repeated weak reviews | any C or D; no promotion while `duration_in_level` passes a year | Output push with 1-point actions in the deadline quarter, key project every quarter, no new risk |
| Network at zero for long | Network low (Step 2.4) | Network maintenance every quarter; cooperative options |
| Wealth below zero for long | Wealth 1 or lower, or money worries in remarks | refuse options that cost money; protect the level (salary is the steady income) |
| Skill behind expectations | feedback about capability | Skill learning with Health recovery; rotation if Skill is far behind |

## After a promotion

1. Expectations rise with the level. If visible stats drop around the promotion, take the new values as the baseline (not a mistake).
2. Rebuild Output and Network straight away (see `quarterly-plan`).

## Opening phase (the first two quarter ends)

1. Recovery only arrives at quarter ends: protect wellbeing in story choices.
2. Take no 2-point action that costs Health or Dignity.
3. Aim to be promoted early.
