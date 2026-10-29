---
name: quarterly-plan
description: Plans the quarter-end turns of the Career Survival Agent game. It spends the 3 Energy points one action at a time and picks the single main action, using the mode, the review calendar, the hidden-risk position and the effects shown in observe. Use whenever observe shows the quarterly Energy allocation or the quarterly main action (months 3, 6, 9 ... 48).
---

# Quarterly plan

Each quarter end gives 3 Energy (unused Energy is lost), then one optional main action. Plan them together. All bands here are our own safety margins, not simulation thresholds.

## 1. Mode

Use `state-assessment`. REC if any: Health or Dignity 4 or lower, or fallen at two quarter ends running; Wealth 0 or lower; Network 2 or lower; current risk evidence; a warning since the last quarter end; a C or D grade with the deadline quarter next. Note the weakest growth stat, `nextRev`, R, risk signal, caution window and promotions so far.

## 2. Options

Use each option's shown `energy_cost` and `status_updates`. A `HiddenRisk` entry changes R (+ adds, - subtracts). Gains on Health or Dignity at 10 are wasted.

## 3. Energy (first matching rule wins)

1. **Health or Dignity REC**: Health and Mental recovery on the lower one until both are above 5; spare points to Network maintenance.
2. **Deadline quarter** (last quarter end before `nextRev`): Network maintenance if Network is still rising; Prepare report materials if Output is still rising ("still rising": up since the last quarter end, or its last action raised it; at the first quarter end count both as rising). Then: Defuse legacy risk if 2 points remain and there is current risk evidence or R is 2+, else recovery for the lower of Health and Dignity.
3. **Risk** (current evidence, caution window, or R 2+): Defuse legacy risk (2) + Health recovery or Network maintenance (1).
4. **Just promoted**: Prepare report materials, Network maintenance, then Health recovery if Health is below 8, else Prepare report materials.
5. **Growth** (not a deadline quarter; after the opening quarters; Health 6+ and not falling; no risk or performance warning since the last quarter end): Skill learning (2) + Health recovery (1).
6. **Steady**: three 1-point actions by need: Health recovery if Health below 8; Mental recovery if Dignity below 8; Network maintenance if Network is weakest; else Prepare report materials.

Hard rules: no 2-point action costing Health or Dignity in the opening quarters (months 3 and 6). High-intensity work only in PUSH, after leaving the entry level, with R 0, no incident yet, not two quarters running, and never if it adds HiddenRisk. Never two quarters running without Network maintenance unless rule 1 took every point. Reserve option only when every remaining action would hurt.

Buy one action per `take_action` (observe, act), checking remaining Energy, until it is 0 or you take the reserve.

## 4. Main action (first matching line wins)

1. Health 4 or lower: Lay low and reduce risk.
2. Not yet promoted: Apply for a key project, every quarter, whatever the risk position.
3. Current risk evidence (signal `high` or `crit` now, or an incident in the caution window): Lay low. A stale signal or R alone never counts.
4. Network 4 or lower, or Dignity is the REC reason: Repair a key relationship.
5. Otherwise: Apply for a key project (also in the deadline quarter, after a weak grade and after a promotion).

A key project grows all three growth stats; push Output with 1-point Energy actions, not by swapping the main action. Take another main action only when its shown effects clearly fix the REC stat better (for example rotation when Skill is far behind). Check every main action for HiddenRisk. Never skip the main action.

## 5. Record

Quarter notes use the run-loop schema with the plan in the reason field, for example `… | E:PR,NM,HR main:KeyProj`. Next quarter, compare stats with it; if an action did not do what it showed, add ` | L: <action> <effect>`.

## Across the 48 months

- **First year**: protect Health and Dignity early, key project every quarter, aim for an early promotion.
- **After a D grade** (our policy): the next review is survival-critical. Push Output and visibility, no optional risk. The handbook lists repeated weak reviews as a run ending.
- **Middle years**: grow Skill in the build quarter, push Output in the deadline quarter, keep key projects, rebuild after each promotion.
- **Last year**: once the last level-changing review is near, add no risk; use Defuse, recovery and relationship repair to finish strong.
- **Stuck**: if a promotion window passes and `duration_in_level` keeps growing, put the next two quarters into the weakest growth stat.

`reference/public_rules.md` restates the published tables; read it only if you have not seen the handbook.
