---
name: quarterly-plan
description: Plans the quarter-end turns of the Career Survival Agent game. It spends the 3 Energy points one action at a time and picks the single main action, using the mode, the review calendar, the hidden-risk position and the effects shown in observe. Use whenever observe shows the quarterly Energy allocation or the quarterly main action (months 3, 6, 9 ... 48).
---

# Quarterly plan

At each quarter end you get 3 Energy (unused Energy is lost), then one optional main action. All bands and time windows here are our own safety margins on the published scales, not simulation thresholds.

## Step 1: mode check

Take the mode from `state-assessment` Step 2 (REC only for low or falling Health or Dignity, or current risk evidence; never for a weak grade). Also note: weakest growth stat, `nextRev`, R, risk signal, caution window, and your promotions so far.

## Step 2: read the options

1. Each option shows its `energy_cost` and `status_updates`. Use those numbers, not memory.
2. A `HiddenRisk` entry is never visible in your stats: add a + to R, subtract a -.
3. Gains on Health or Dignity already at 10 are wasted.

## Step 3: plan the 3 Energy points (first matching rule wins)

1. **Health or Dignity in REC**: Health recovery and Mental recovery on whichever is lower, until both are above 5; any point left goes to Network maintenance.
2. **Deadline quarter top-up**. A quarter end is a deadline quarter when `nextRev` is 3 months or less away. Top up first:
   - Network maintenance if Network is still rising;
   - Prepare report materials if Output is still rising;
   - "still rising" means it went up since the last quarter end, or the last action spent on it raised it (at the first quarter end, count both as rising);
   - then the points left: Defuse legacy risk if 2 remain and there is current risk evidence or R is 2+; otherwise the recovery action for the lower of Health and Dignity;
   - **performance push** (last grade C or D): the points left go to Prepare report materials, and the main action is Apply for a key project.
3. **Risk** (current risk evidence, inside the caution window, or R 2+): Defuse legacy risk (2) plus Health recovery or Network maintenance (1).
4. **Just promoted** (a promotion since the last quarter end): Prepare report materials, Network maintenance, then Health recovery if Health is below 8, otherwise Prepare report materials.
5. **Growth default** (never in a deadline quarter): use it only if all are true:
   - the opening quarters are over;
   - Health is 6+ and no lower than at the last quarter end;
   - no risk or performance warning since the last quarter end.
   Then: Skill learning (2) plus Health recovery (1).
6. **Capped**: if no growth stat rose when you last spent on it (all look capped at this level), buy Mental recovery and Health recovery instead. Keeping both high until the promotion is our own margin.
7. **Steady default** (anything else): three 1-point actions, in this order of need:
   - Health recovery if Health is below 8;
   - Mental recovery if Dignity is below 8;
   - Network maintenance if Network is the weakest growth stat;
   - otherwise Prepare report materials.

Hard rules:
1. Opening quarters (the first two quarter ends, months 3 and 6): no 2-point action that costs Health or Dignity.
2. High-intensity work only in PUSH, after leaving the entry level, with R at 0 and no incident yet, never two quarters running, and never if its shown effects add HiddenRisk.
3. Never go two quarters in a row without Network maintenance unless rule 1 took every point.
4. The reserve option only when every remaining action would hurt you.

## Step 4: buy the Energy actions

1. Plan all 3 points from the first Energy observation; the options and costs do not change while you buy.
2. Buy one action per `take_action`, back to back, without observing in between. Count the remaining Energy from the shown `energy_cost`.
3. Stop at 0 or after the reserve option, then observe: the main action phase follows. After any `success: false`, observe first.

## Step 5: choose the main action (first matching line wins)

1. **Health 4 or lower**: Lay low and reduce risk.
2. **Not yet promoted at all**: Apply for a key project. Before the first promotion this is the default every quarter, whatever the risk position (Energy rule 2 handles risk).
3. **Current risk evidence** (risk signal `high` or `crit` now, or an incident inside the caution window): Lay low and reduce risk. A stale signal or R alone never counts.
4. **Network 4 or lower, or Dignity is the REC reason** (not in a performance push): Repair a key relationship.
5. **Otherwise**: Apply for a key project, including the deadline quarter, after a weak grade and after a promotion.

Notes on the main action:
- A key project adds to all three growth stats, and promotion weighs all three. Push Output with the 1-point Energy actions, not the main action.
- Use another main action only when its shown effects clearly fix the stat behind REC better (for example Apply for rotation when Skill has fallen far behind).
- Check every main action's shown effects for HiddenRisk before taking it.
- Taking no main action wastes the quarter.

## Step 6: record

1. Every quarterly note uses the run-loop schema. Put the quarter plan in its reason field, for example `… | E:PR,NM,HR main:KeyProj`.
2. At the next quarter end, compare stats with that note. If an action did not do what it showed, add ` | L: <action> <effect>`.

## Across the 48 months

1. **First year**: protect Health and Dignity in the opening quarters, take a key project every quarter, aim to be promoted early.
2. **After a D grade**: our policy is to treat the next review as survival-critical. Push Output and visibility, and avoid optional risk until it has passed. The in-game handbook lists repeated weak reviews as a run ending.
3. **Middle years**: grow in the build quarter, top up in the deadline quarter, rebuild after each promotion.
4. **Last year**: once the last review that can change the level is near, stop adding risk; use Defuse legacy risk, recovery and relationship repair to finish strong.
5. **Stuck**: if a promotion window passes with no promotion and `duration_in_level` keeps growing, put the next two quarters into the weakest growth stat.

## Reference

`reference/public_rules.md` restates the published tables (actions, salary, grades, failure directions). Read it only if you have not seen the employee handbook in this game.
