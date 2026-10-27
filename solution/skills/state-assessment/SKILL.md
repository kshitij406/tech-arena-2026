---
name: state-assessment
description: Works out the current play mode (REC, BAL or PUSH), the weakest growth stat, the wellbeing trend, the review calendar and the hidden-risk position in the Career Survival Agent game. Use before every event choice and quarterly plan, and at once whenever observe's events text shows a review grade, a promotion, a warning, a risk remark or a serious incident.
---

# State assessment

Work through the steps in order. Result: one line, for example `BAL weak=N H= D- nextRev M18 R1 low B0`, ending with the required field `Pre-review window: yes/no (next review month N)` (Step 5).

Every number and time window here is **our own safety margin** on the published scales, not a simulation threshold.

## Step 1: risk position (first: the mode depends on it)

1. **Risk signal = the most recent remark about risk** in `events`. Older remarks never count.
   - Reassuring or silent on risk: `none`.
   - It mentions risk as small or passing: `low`.
   - It describes risk as building or serious: `high`.
   - It describes harm as close at hand: `crit`.
   - A remark more worrying than the previous one counts at least as `high`.
2. **Incidents `B`**: add 1 for each message that problems have turned into actual damage. A second serious blow-up ends the run (confirm in `show_employee_handbook`).
3. **Caution window**: from an incident until two quarter ends have passed.
4. **Risk total `R`** (start at 0, never below 0):
   - add the `HiddenRisk` shown in each quarterly option you take (negative subtracts);
   - add 1 for each story option you take that carries a risk cue (see `event-choice`).
5. **Current risk evidence**: risk signal `high` or `crit`, or an incident inside the caution window. Nothing else counts.

## Step 2: mode

REC (recover) if **any** line is true:
1. Health or Dignity is 4 or lower.
2. Health or Dignity has fallen at two quarter ends in a row.
3. Wealth is 0 or lower.
4. Network is 2 or lower.
5. There is current risk evidence (Step 1.5).
6. A warning about health, dignity, performance, relationships, money or risk has arrived since the last quarter end.
7. The last grade was C or D and the next quarter end is the deadline quarter.

PUSH if **all** are true:
1. Health and Dignity are both 7 or higher and not falling.
2. Risk signal `none` or `low`, and no incident yet.
3. The next quarter end is the deadline quarter.

Otherwise BAL (balanced), the normal mode.

Name the REC line in the reason, e.g. `REC(H4)`.

## Step 3: weakest growth stat

1. Of Skill, Network and Output, take the one that grew least over the last two quarter ends.
2. If feedback names one, take that one.
3. If two are close and a review is next, take Output.
4. **Growth trend** (each quarter end): for Skill, Network and Output write `+` if it rose since the last quarter end at this level, else `lim` (this level's limit), e.g. `trend S+ Nlim Olim`. At the first quarter end and after a promotion, all are `+`.

## Step 4: wellbeing trend

For Health and Dignity, mark rising (`+`), flat (`=`) or falling (`-`) from the last two quarter ends.

## Step 5: review calendar

1. Quarter ends are months 3, 6, 9 … 48. A review and promotion window follow every 6 months.
2. Before any grade has arrived: month 0 is the start, so the first review is due at month 6, not month 7. After that, note the month each grade arrives in `events`; the next is due 6 months later. Write it as `nextRev`.
3. The **build quarter** is the first quarter end after a review: grow and recover.
4. The **deadline quarter** is the last quarter end before `nextRev`: push Output.
   **Pre-review window** (show the arithmetic): months to review = `nextRev` minus the current month. Window = yes only when months to review is 0, 1 or 2, or the current month is at or past `nextRev` and that review's grade has not arrived. At 3 or more months to review it is no.
5. Grades:
   - S, A or B: keep the plan.
   - C: push Output harder in the next deadline quarter.
   - D: treat the next review as survival-critical. Push Output and visibility and take no optional risk until it passes.
6. Repeated weak reviews end the run (confirm in `show_employee_handbook`): answer every weak grade at once.

## Step 6: risk response

1. Current risk evidence: refuse every risk-cue option (Defuse: see 5).
2. Signal `crit`: also take only the safest story options.
3. R at 2 or more (our margin): Defuse at the next quarter end, but do not lay low for R alone.
4. Inside the caution window: refuse every risk-cue option and keep R at 0. Defuse at each quarter end in the window, and Lay low as the main action (before your first promotion the key project comes first).
5. **Risk duty**: after any `high` or `crit` signal, Defuse legacy risk at the very next quarter end, even if the signal has eased and before the first promotion; and at least once every 4 quarter ends (our margin). Write `duty` in the note when due.

## Step 7: near-limit checks

| Direction | Early sign | Response |
| --- | --- | --- |
| Health reaching zero | Health 4 or lower, or falling | REC: Health recovery first; refuse Health-costing options; Lay low if Health is 3 or lower |
| Dignity low for a sustained period | Dignity 4 or lower, or falling | REC: Mental recovery and Network maintenance; Repair a key relationship |
| Repeated weak reviews | any C or D, or a year in one level unpromoted | Step 5.5; key project every quarter |
| Network at zero for long | Network 2 or lower | Network maintenance every quarter; cooperative options |
| Wealth below zero for long | Wealth 1 or lower, or money worries in remarks | refuse options that cost money; protect the level |
| Skill behind expectations | feedback about capability, or Network and Output at `lim` | Skill learning with Health recovery; rotation if Skill is far behind |

## After a promotion

1. If visible stats drop around a promotion, take the new values as the baseline.
2. Rebuild Output and Network straight away.

## Opening phase (the first two quarter ends)

Recovery only arrives at quarter ends: protect wellbeing in story choices and aim to be promoted early.
