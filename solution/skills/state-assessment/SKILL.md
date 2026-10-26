---
name: state-assessment
description: Works out the current play mode (REC, BAL or PUSH), the weakest growth stat, the wellbeing trend, the review calendar and the hidden-risk position in the Career Survival Agent game. Use before every event choice and quarterly plan, and at once whenever observe's events text shows a review grade, a promotion, a warning, a risk remark or a serious incident.
---

# State assessment

Turn the observation and your recent notes into five outputs, then hand them to `event-choice` or `quarterly-plan`. Every number and time window in this Skill is **our own safety margin** on the published scales. None is a simulation threshold; those are not published.

Inputs: `status` and `time` from `observe`, the `events` text, and your last notes (from `check_latest_logs` after a reset).

## Output 1: mode

**REC** (recover) if any of these holds:
- Health or Dignity is 4 or lower, or has fallen at two quarter ends in a row;
- Wealth is 0 or lower, or Network is 2 or lower;
- the risk signal (output 5) is high, or a serious incident has happened in the last 6 months;
- the last review grade was C or D and the next quarter end is the deadline quarter;
- any warning about health, dignity, performance, relationships, money or risk since the last quarter end.

**PUSH** if all of these hold:
- Health and Dignity are both 7 or higher and not falling;
- risk signal none or low, no incident yet;
- the next quarter end is the deadline quarter (output 4).

**BAL** (balanced) otherwise. This is the normal mode.

## Output 2: weakest growth stat

Of Skill, Network and Output (reviews and promotions weigh all three), the one that grew least over the last two quarters, that feedback points at, or that is lowest relative to the others. Prefer Output when close and a review is next.

## Output 3: wellbeing trend

For Health and Dignity, mark rising, flat or falling over the last two quarter ends (from notes). Story events can cost Health several times a month while recovery comes only at quarter ends, so a falling trend matters even when the value looks fine.

## Output 4: review calendar

- Quarter ends: months 3, 6, 9 ... 48. A formal review and promotion window follow every 6 months. The grade and any promotion appear in `events`; note the month they arrive and expect the next one 6 months later.
- **Treat each review as a deadline.** Each half-year has two quarter ends. The **build quarter** comes right after a review: grow Skill and Network, recover. The **deadline quarter** is the last quarter end before the next expected review (about 3 months before it): push Output. Story choices in between should keep Output growing.
- Grades: S, A or B keep the plan. **C is a warning**: push Output harder in the next deadline quarter. **D is an emergency**: everything goes to performance and no new risk. The in-game handbook lists repeated weak reviews as a run ending (confirm in `show_employee_handbook`), so never let a weak grade be followed by another.
- `nextRev` in the note is the month you expect the next review.

## Output 5: hidden risk

Keep three items in every note:

- **Risk total `R`**: start at 0. Add the HiddenRisk change shown in `status_updates` of every quarterly option you take (positive adds, negative subtracts). Add 1 for each story option you take that carries a risk cue (`event-choice`): a shortcut, a cover-up, bending rules, blame-shifting, or betting that a known problem will not surface. Never let it go below 0.
- **Risk signal**: `none`, `low`, `high` or `crit`, from remarks and warnings in `events`. Judge severity, not wording: no risk mentioned = none; small or passing = low; building or serious = high; harm close at hand = crit.
- **Incidents `B`**: count of serious incidents, meaning messages that problems have turned into actual damage. The in-game handbook lists a second one as a run ending (confirm in `show_employee_handbook`).

Response (R levels are our margins):
- R at 2 or more, or signal high: Defuse legacy risk this quarter, Lay low and reduce risk as the main action, and refuse shortcut options.
- Signal crit, or R at 3 or more: treat as an emergency: the same actions, and safest story options only.
- **After the first incident (B1)**: much more caution for the rest of the run. Refuse every option with a risk cue even at a cost elsewhere, Defuse legacy risk and Lay low at every quarter end until at least two quarter ends have passed and the signal is none, and keep R at 0.

## Near-limit behaviour for each failure direction

| Direction | Early sign | Response |
| --- | --- | --- |
| Health reaching zero | Health 4 or lower, or falling | REC: Health recovery first; refuse Health-costing options; Lay low if Health is 3 or lower |
| Dignity critically low for a sustained period | Dignity 4 or lower, or falling | REC: Mental recovery and Network maintenance; options that keep self-respect; Repair a key relationship |
| Hidden-risk incident | R 2+, signal high or crit, first incident | Risk responses above |
| Repeated weak reviews | One C or D, or no promotion while `duration_in_level` passes a year | Output push with 1-point actions in the deadline quarter, key projects every quarter, Skill learning with recovery, no new risk |
| Network at zero for long | Network 2 or lower | Network maintenance every quarter; cooperative options; Repair a key relationship |
| Wealth below zero for long | Wealth 1 or lower, or any money worry in remarks | Refuse options that cost money; protect the level, salary is the steady income |
| Skill behind expectations | Skill lagging, feedback about capability | Skill learning with Health recovery; rotation if Skill is far behind |

## After a promotion

Expectations rise with the level. If visible stats drop around a promotion, take the new values as the baseline (not a mistake) and **rebuild Output and Network straight away**: the next quarter end follows the post-promotion plan in `quarterly-plan`.

## Opening phase (the first two quarter ends)

Read the starting Health and Dignity in your first observation; recovery only arrives at quarter ends. In the first two quarters protect wellbeing in story choices, and take no 2-point action that costs Health or Dignity. Aim to move up a level early, and answer any weak grade with the rules above.

## Output format

One short internal line, for example `BAL weak=N H= D- nextRev M18 R1 low B0`.
