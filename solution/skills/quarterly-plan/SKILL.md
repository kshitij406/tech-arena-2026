---
name: quarterly-plan
description: Plans the quarter-end turns of the Career Survival Agent game. It spends the 3 Energy points one action at a time and picks the single main action, using the mode, the review calendar, the hidden-risk position and the effects shown in observe. Use whenever observe shows the quarterly Energy allocation or the quarterly main action (months 3, 6, 9 ... 48).
---

# Quarterly plan

At each quarter end you get 3 Energy (unused Energy is lost), then one optional main action. Plan both as one package. All bands and time windows here are our own safety margins on the published scales, not simulation thresholds.

## Step 1: mode check

Take the mode (REC, BAL or PUSH) from `state-assessment` Step 2. Also note: weakest growth stat, the growth trend, `nextRev`, R, risk signal, caution window, risk duty, and your promotions so far.

## Step 2: read the options

1. Each option shows its `energy_cost` and `status_updates`. Use those numbers, not memory.
2. A `HiddenRisk` entry is never visible in your stats: add a + to R, subtract a -.
3. Gains on Health or Dignity already at 10 are wasted.

## Step 3: plan the 3 Energy points (first matching rule wins)

1. **Risk duty** (`state-assessment` Step 6.5): Defuse legacy risk (2), then 1 point: Health recovery if Health or Dignity is in REC, else Network maintenance. This outranks the Health-first rule below (Health still gets the third point), and it applies before the first promotion too: the duty is paid in Energy, and the main action stays the key project (Step 5.2).
2. **Health or Dignity in REC**: Health recovery and Mental recovery on whichever is lower, until both are above 5; any point left goes to Network maintenance.
3. **Deadline quarter top-up** (the last quarter end before `nextRev`). Top up first:
   - Network maintenance if Network is still rising;
   - Prepare report materials if Output is still rising;
   - "still rising" = trend `+` (`state-assessment` Step 3.4);
   - then the points left: Skill learning if rule 6 applies; else Defuse legacy risk if 2 remain and there is current risk evidence or R is 2+; otherwise the recovery action for the lower of Health and Dignity.
4. **Risk** (current risk evidence, inside the caution window, or R 2+): Defuse legacy risk (2) plus Health recovery or Network maintenance (1).
5. **Just promoted** (a promotion since the last quarter end): Prepare report materials, Network maintenance, then Health recovery if Health is below 8, otherwise Prepare report materials.
6. **Skill at the level limit** (from L3 on): Network and Output are both at this level's limit (`state-assessment` Step 3.4), Health is 6+ and not falling, and the risk signal is `none` or `low`. Then: Skill learning (2), plus Health recovery if Health is below 8, else Network maintenance.
7. **Growth default** (not in a deadline quarter): use it only if all are true:
   - the opening quarters are over;
   - Health is 6+ and no lower than at the last quarter end;
   - no risk or performance warning since the last quarter end.
   Then: Skill learning (2) plus Health recovery (1).
8. **Steady default** (anything else): three 1-point actions, in this order of need:
   - Health recovery if Health is below 8;
   - Mental recovery if Dignity is below 8;
   - Network maintenance if Network is the weakest growth stat;
   - otherwise Prepare report materials.

Hard rules:
1. Opening quarters (the first two quarter ends, months 3 and 6): no 2-point action that costs Health or Dignity.
2. High-intensity work only in PUSH, after leaving the entry level, with R at 0 and no incident yet, never two quarters running, and never if its shown effects add HiddenRisk.
3. Never go two quarters in a row without Network maintenance unless rule 2 took every point.
4. The reserve option only when every remaining action would hurt you.

## Step 4: buy the Energy actions

1. Buy one action per `take_action`: observe, act, observe, act.
2. Check the remaining Energy in each observation.
3. Stop when Energy is 0 or you take the reserve option. The main action phase follows.

## Step 5: choose the main action (first matching line wins)

1. **Health 4 or lower**: Lay low and reduce risk.
2. **Not yet promoted at all**: Apply for a key project. Before the first promotion this is the default every quarter, whatever the risk position (Energy rules 1, 3 and 4 handle risk).
3. **Current risk evidence** (risk signal `high` or `crit` now, or an incident inside the caution window): Lay low and reduce risk. A stale signal or R alone never counts.
4. **Network 4 or lower, or Dignity is the REC reason**: Repair a key relationship.
5. **Otherwise**: Apply for a key project, including the deadline quarter, after a weak grade and after a promotion.

Notes on the main action:
- A key project adds to all three growth stats, and promotion weighs all three. Do the Output push with the 1-point Energy actions, not by swapping the main action.
- Use another main action only when its shown effects clearly fix the stat behind REC better (for example Apply for rotation when Skill has fallen far behind).
- Check every main action's shown effects for HiddenRisk before taking it.

## Step 6: record

1. Every quarterly note uses the run-loop schema. Put the quarter plan in its reason field, for example `… | E:PR,NM,HR main:KeyProj`.
2. At the next quarter end, compare stats with that note. If an action did not do what it showed, add ` | L: <action> <effect>`.

## Across the 48 months

1. **First year**: protect Health and Dignity in the opening quarters, take a key project every quarter, and aim to be promoted early.
2. **After a D grade**: see `state-assessment` Step 5.5.
3. **Middle years**: each review is a deadline. Grow Skill in the build quarter, push Output with 1-point actions in the deadline quarter, keep key projects as the main action, and rebuild after each promotion.
4. **Last year (the quarter ends up to month 48)**: once the last review that can still change the level is near, stop adding risk. Use Defuse legacy risk, recovery and relationship repair so health, dignity, network and risk control finish strong.
5. **Stuck**: if a review passes with no promotion, Energy rule 6 or the weakest growth stat decides the next two quarters.

## Reference

`reference/public_rules.md` restates the published tables (actions, salary, grades, failure directions). Read it only if you have not seen the employee handbook in this game.
