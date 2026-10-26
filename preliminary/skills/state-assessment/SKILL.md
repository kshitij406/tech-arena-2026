---
name: state-assessment
description: Decides the current play mode (RECOVER, BALANCED or PUSH), the weakest growth dimension, the wellbeing trend, the calendar position and active risk flags in the Career Survival Agent game. Use before every event choice and every quarterly plan, and immediately after any review grade, promotion notice or warning appears in observe.
---

# State assessment

Produce five outputs from the current observation, your recent notes and any warnings. Then pass them to `event-choice` or `quarterly-plan`.

## Inputs

- `status`: Health and Dignity (0 to 10), Skill, Network, Output (0 and up), Wealth (can go negative), Level, `duration_in_level`, Energy.
- `time`: current month and quarter.
- `events` text: review grade, promotion notice, the half-year talk, warnings.
- Your last few notes (in context, or via `check_latest_logs` after a reset).

## Output 1: mode

Every number in this Skill is **our own safety margin** on the published scales. None of them is a simulation threshold; those are not published.

**RECOVER** if any of these holds:
- Health or Dignity is 3 or lower;
- Health or Dignity has fallen at two quarter ends in a row;
- the `events` text contains any warning, or manager feedback that sounds like concern, about health, dignity, performance, relationships, money or risk;
- the last review grade was C or D;
- Network or Wealth is at or below zero.

**PUSH** if all of these hold:
- Health and Dignity are both 7 or higher and not falling;
- no warning in the last two quarters, and the last grade was B or better;
- your own risk count (output 5) is low;
- a review is due within the next two quarter ends.

**BALANCED** otherwise. This is the normal mode.

## Output 2: weakest growth dimension

Compare Skill, Network and Output. Promotion and the review use all three, so the weakest one is the growth target. Judge by:
- which one has grown least over the last two quarters;
- which one the latest manager feedback or review text points at;
- which one is lowest relative to the other two.
If they are close, pick Output in the half-year before a review and Skill otherwise.

## Output 3: wellbeing trend

For Health and Dignity, mark each as rising, flat or falling over the last two quarter ends, from your notes. Two falls in a row is a RECOVER trigger even if the value still looks fine.

## Output 4: calendar position

- Quarter ends: months 3, 6, 9, and so on to 48.
- Formal review, bonus and promotion window: every 6 months. Watch `events` for the grade and any promotion notice, and note the month it arrived. Treat the two quarter ends before that point as the ones that fed the review, and plan the next two the same way.
- Months left: `48 - month`. Count how many review windows remain.
- Phase of the run: **early** (months 1 to 18) build Skill and Network; **middle** (19 to 36) convert into Output and promotions; **late** (37 to 48) protect.

## Output 5: risk flags

Keep a running **own risk count** in your notes:
- +1 for each quarterly action whose shown effects raise hidden risk;
- +1 for each story option that read as a shortcut, hiding a problem, shifting blame, bending rules or ignoring old issues;
- -1 for each quarterly action whose shown effects lower hidden risk (Defuse legacy risk is the published one).
This is our own proxy. The quarterly options name a hidden risk measure, but its value is not shown. The handbook warns that a second serious blow-up ends the run on trust, so keep the count at or near zero.

## Near-limit behaviour for each failure direction

The run ends early in these published directions. Exact conditions are not published, so act on trends.

| Direction | Early sign | Response |
| --- | --- | --- |
| Health reaching zero | Health 4 or lower, or falling | RECOVER. Health recovery Energy first; avoid any option that costs Health; Lay low as the main action if Health is 3 or lower. |
| Dignity critically low for a sustained period | Dignity 4 or lower, or falling | RECOVER. Mental recovery and Network maintenance; prefer options that keep self-respect; Repair a key relationship or Showcase results as the main action. |
| Hidden risk blow-up | Own risk count 2 or more; any risk warning | Defuse legacy risk this quarter; Lay low as the main action if the count is 3 or more; refuse shortcut options until the count is back to 0. |
| Repeated low performance | One C or D grade | Treat the next half-year as critical: Output first (Prepare report materials, Report results to your manager, Apply for a key project), no new risk. The handbook says two weak reviews end the run. |
| Network at zero for a long time | Network 2 or lower | Network maintenance every quarter until it recovers; cooperative story options; Build a mentorship or Repair a key relationship. |
| Wealth below zero for a long time | Wealth falling or at 0 | Refuse options that cost money; keep the level, because salary is the only steady income. |
| Skill behind expectations | Skill growing slower than the others, or feedback about capability | Skill learning or Apply for rotation / Build a mentorship. |

## After a promotion

A promotion may lower some visible stats, and expectations rise with level. After a promotion notice, record the new values as the baseline, do not count the drop as a bad decision, and expect to need more Output and Skill at the new level.

## After a review grade

Record the grade in the next note (`rev A`, `rev C`, ...). S, A or B: keep the plan. C or D: switch to RECOVER for performance at once, as in the table above.

## Output format

Keep it internal and short, for example: `BAL weak=N trend H= D- cal M14 Q5 rev@M18 risk1`.
