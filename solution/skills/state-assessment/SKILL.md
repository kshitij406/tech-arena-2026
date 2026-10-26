---
name: state-assessment
description: Works out the mode (REC, BAL or PUSH), weakest growth stat, wellbeing trend, review calendar and risk position in the Career Survival Agent game. Use before every decision and whenever events show a grade, promotion, warning, risk remark or incident.
---

# State assessment

Result: one line, for example `BAL weak=N H= D- nextRev M18 R1 low B0`. Every number and window here is our own safety margin on the published scales, not a simulation threshold.

## Step 1: risk position (first; the mode depends on it)

1. **Risk signal** = the most recent remark about risk only: reassuring or silent `none`; calm and small or passing `low`; building or serious `high`; harm close at hand `crit`. Read the tone as well as the words: a remark that sounds uneasy, frowning or angry, or that withdraws support, is at least `high`, and so is any remark more worrying than the previous one. If unsure between `low` and `high`, choose `high`.
2. **Incidents `B`**: +1 for each message that a problem has turned into actual damage; `B` never goes down. The in-game handbook lists a second serious blow-up as a run ending.
3. **Caution window**: after an incident, until two quarter ends have passed.
4. **Risk total `R`** (from 0, never below 0): add each `HiddenRisk` value shown on a quarterly option you take (negative subtracts), and 1 for each story option you take with a risk cue (`event-choice`).
5. **Current risk evidence** = signal `high` or `crit`, or an incident inside the caution window. Nothing else counts.

## Step 2: mode

**REC** only if one line is true (write which, for example `REC(H4)` or `REC(risk)`):
1. Health or Dignity is 4 or lower.
2. Health or Dignity has fallen at two quarter ends in a row.
3. Current risk evidence.
4. A risk remark above `low` has arrived since the last quarter end, even if a later remark sounds calmer.

A weak grade, low Wealth, low Network or a performance warning never triggers REC; each has its own response below or in the other Skills.

**PUSH** if all are true: Health and Dignity 7 or higher and not falling; signal `none` or `low` and `B` is 0; the next quarter end is a deadline quarter.

Otherwise **BAL**.

## Step 3: weakest growth stat

Of Skill, Network and Output, the one that grew least over the last two quarter ends; one named in feedback overrides; if two are close and a review is next, Output.

## Step 4: wellbeing trend

Mark Health and Dignity rising `+`, flat `=` or falling `-` over the last two quarter ends. A fall matters even when the value looks fine.

## Step 5: review calendar

1. Quarter ends are months 3, 6, 9 … 48; reviews follow the published six-monthly calendar, the first 6 months after the start. Afterwards, `nextRev` is 6 months after the month a grade actually arrived.
2. **Build quarter**: the first quarter end after a review (grow and recover). **Deadline quarter**: a quarter end with `nextRev` 3 months or less away.
3. Grades: S, A or B keep the plan. C or D: make the next deadline quarter a **performance push** (`quarterly-plan` Energy rule 2). After a D, our policy is also to take no optional risk until the next review. The in-game handbook lists repeated weak reviews as a run ending.

## Step 6: risk response

1. Current risk evidence: Defuse legacy risk at the next quarter end; refuse risk-cue options. Signal `crit`: also take only the safest story options.
2. R 2 or more without current evidence: Defuse at the next quarter end, but do not lay low for R alone.
3. Caution window: refuse risk-cue options; Defuse at each quarter end in it, and Lay low as the main action (before the first promotion the key project still comes first).

## Other responses

- Wealth 1 or lower, or money worries: refuse options that cost money; protect the level, since salary is the steady income.
- Feedback about capability: Skill learning with Health recovery; Apply for rotation if Skill is far behind.
- After a promotion, expectations rise: take lower-looking stats as the new baseline and rebuild Output and Network at once.
- Opening phase (the first two quarter ends): recovery arrives only at quarter ends, so protect wellbeing; no 2-point action that costs Health or Dignity; aim for an early promotion.
