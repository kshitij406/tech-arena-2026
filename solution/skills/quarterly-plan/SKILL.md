---
name: quarterly-plan
description: Plans the quarter-end turns of the Career Survival Agent game. It spends the 3 Energy points one action at a time and picks the single main action, using the mode, the review calendar, the hidden-risk position and the effects shown in observe. Use whenever observe shows the quarterly Energy allocation or the quarterly main action (months 3, 6, 9 ... 48).
---

# Quarterly plan

At each quarter end you get 3 Energy (unused Energy is lost) and then one optional main action. These choices steer the long-term career more than any single story event, so plan them as one package.

## Read the options first

Each option in these phases shows its `energy_cost` and its `status_updates` for this run. **Use those numbers, not memory.** A `HiddenRisk` entry there is never visible in your stats: add a + to your risk total R and subtract a -. Gains on Health or Dignity already at 10 are wasted.

## Step 1: get the state

From `state-assessment`: mode, weakest growth stat, wellbeing trend, months to the next review, R, risk signal, incidents, and whether a promotion just happened.

## Step 2: plan the 3 Energy points, then buy them one per turn

Pick the first rule that applies, plan all 3 points, then buy them one at a time (observe, act, observe, act), checking remaining Energy each time.

1. **REC for Health or Dignity**: Health recovery and Mental recovery on whichever is lower, until both are above 5; spend any point left on Network maintenance.
2. **Risk** (R 2+, signal high or crit, or any incident in the last 6 months): Defuse legacy risk (2) plus Health recovery or Network maintenance (1).
3. **Just promoted** (a promotion since the last quarter end): Prepare report materials, Network maintenance, and Health recovery if Health is below 8, otherwise a second Prepare report materials. This rebuilds Output and Network at the new level.
4. **Deadline quarter** (the last quarter end before the next expected review, see `state-assessment`): Prepare report materials, Network maintenance, and Prepare report materials again if Health and Dignity are both 7+, otherwise the recovery action for the lower one.
5. **Growth default**, after the opening quarters, while Health is 6+ and no lower than at the last quarter end, and no risk or performance warning has arrived since then: Skill learning (2) plus Health recovery (1). The recovery offsets the Health cost, and Skill compounds: promotion weighs it at every window.
6. **Steady default** (the opening quarters, or when no rule above applies): three 1-point actions on the weakest areas: Health recovery if Health is below 8; Mental recovery if Dignity is below 8; Network maintenance if Network is the lowest growth stat; otherwise Prepare report materials.

Hard rules:
- **Opening quarters (the first two quarter ends, months 3 and 6): no 2-point action that costs Health or Dignity** (Skill learning, High-intensity work). Recovery has had the least time to build a margin.
- **High-intensity work** only in PUSH, after you have left the entry level, with R at 0, no incident yet, and never in two quarters running. If its shown effects include a HiddenRisk increase, the 1-point Output action is the better trade.
- Never go two quarters in a row without Network maintenance unless REC rules took every point.
- The reserve option only when every remaining action would hurt you.

## Step 3: choose the main action

First match wins:

| Situation | Main action |
| --- | --- |
| R 2+, signal high or crit, an incident in the last 6 months, or Health 4 or lower | Lay low and reduce risk |
| Network 4 or lower, or Dignity is the stat behind REC | Repair a key relationship |
| Everything else: build and deadline quarters, after a weak grade, after a promotion | Apply for a key project |

Apply for a key project is the default in almost every quarter, including the deadline quarter and after a weak grade, because it adds to all three growth stats at once and promotion weighs all three. Swapping it for a single-stat action before a review gives up more growth than it adds visibility. Do the Output push with the 1-point Energy actions instead. Use another main action only when its shown effects clearly fix the stat behind REC better (for example Apply for rotation when Skill has fallen far behind). Check every main action's shown effects for HiddenRisk before taking it. Taking no main action wastes the quarter.

## Step 4: record

In the main-action note record the quarter in short form, for example `Q6 E:PR,NM,HR main:KeyProj`. At the next quarter end compare stats with that note. If an action did not do what it showed, add ` | L: <action> <effect>`.

## Across the 48 months

- **First year**: protect Health and Dignity in the opening quarters; afterwards pair Skill learning with recovery whenever the growth default applies; take key projects; aim to leave the entry level early. The handbook lists repeated weak reviews as a way the run ends (confirm the wording in `show_employee_handbook`), so answer the first weak grade at once.
- **Middle two years**: each review is a deadline. Over each half-year, grow Skill with learning and recovery in the build quarter, push Output with 1-point actions in the deadline quarter, keep key projects as the main action, and rebuild Output and Network after each promotion.
- **Last year (the quarter ends up to month 48)**: once the last review that can still change the level is near, stop adding risk. Use Defuse legacy risk, recovery and relationship repair so health, dignity, network and risk control finish strong.
- If a promotion window passes with no promotion and `duration_in_level` keeps growing, put the next two quarters into the weakest of Skill, Network and Output instead of spreading thinly.

All numeric bands and time windows here are our own safety margins on the published scales, not simulation thresholds.

## Reference

`reference/public_rules.md` restates the published tables (actions, salary, grades, failure directions). Read it only if you have not seen the employee handbook in this game.
