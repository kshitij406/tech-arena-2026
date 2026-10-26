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
3. **Just promoted** (promotion in the last 3 months): Prepare report materials, Network maintenance, and Health recovery if Health is below 8, otherwise a second Prepare report materials. This rebuilds Output and Network at the new level.
4. **Deadline quarter** (the last quarter end before the next expected review, see `state-assessment`): Prepare report materials, Network maintenance, and Prepare report materials again if Health and Dignity are both 7+, otherwise the recovery action for the lower one.
5. **Skill is the clear laggard, after month 12**, with Health 7+ and not falling: Skill learning (2) plus Health recovery (1).
6. **Default**: three 1-point actions on the weakest areas: Network maintenance if Network is the lowest growth stat; Prepare report materials if Output is; Health recovery if Health is below 8; Mental recovery if Dignity is below 8.

Hard rules:
- **Months 1 to 12: no 2-point action that costs Health or Dignity** (Skill learning, High-intensity work). The opening has the least margin.
- **High-intensity work** only in PUSH, after month 12, with R at 0, no incident yet, and never in two quarters running. It adds hidden risk; in most quarters the 1-point Output action is the better trade.
- Never go two quarters in a row without Network maintenance unless REC rules took every point.
- The reserve option only when every remaining action would hurt you.

## Step 3: choose the main action

First match wins:

| Situation | Main action |
| --- | --- |
| R 3+, signal crit, or Health 4 or lower | Lay low and reduce risk |
| Deadline quarter, or last grade C or D | Report results to your manager (Showcase results if Network is far above Dignity) |
| Network 4 or lower, or Dignity is the stat behind REC | Repair a key relationship |
| Skill clearly lags Network and Output | Apply for rotation or Build a mentorship, whichever shown effects suit the second-weakest stat |
| Default, including right after a promotion | Apply for a key project |

Apply for a key project is the default because it adds to all three growth stats at once. Treat Fight for resources as a possible source of friction; use it only when its shown effects are clearly best and nothing is at risk. Taking no main action wastes the quarter.

## Step 4: record

In the main-action note record the quarter in short form, for example `Q6 E:PR,NM,HR main:KeyProj`. At the next quarter end compare stats with that note. If an action did not do what it showed, add ` | L: <action> <effect>`.

## Across the 48 months

- **Months 1 to 12**: protect Health and Dignity, grow Skill and Network with 1-point actions and key projects, and get out of the entry level at the first or second review. Being stuck at the entry level makes weak grades likely, and weak grades end runs.
- **Months 13 to 36**: each review is a deadline. Over each half-year, grow Skill and Network in the build quarter and push Output in the deadline quarter, rebuild Output and Network after each promotion, and add Skill learning when Health allows.
- **Months 37 to 48**: once the last review that can still change the level is near, stop adding risk. Use Defuse legacy risk, recovery and relationship repair so health, dignity, network and risk control finish strong.
- If `duration_in_level` keeps growing with no promotion, put two quarters in a row into the weakest of Skill, Network and Output instead of spreading thinly.

All numeric bands here are our own safety margins on the published scales, not simulation thresholds.

## Reference

`reference/public_rules.md` restates the published tables (actions, salary, grades, failure directions). Read it only if you have not seen the employee handbook in this game.
