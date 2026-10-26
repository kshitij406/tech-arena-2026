---
name: quarterly-plan
description: Plans the quarter-end turns of the Career Survival Agent game: the 3 Energy points and the one main action, from the mode, review calendar, risk position and shown effects. Use when observe shows the quarterly Energy allocation or main action.
---

# Quarterly plan

Each quarter end gives 3 Energy (unused Energy is lost), then one main action. Bands and windows are our own safety margins, not simulation thresholds.

## Step 1: read the state and options

1. From `state-assessment`: mode, weakest growth stat, `nextRev`, R, risk signal, caution window, promotions so far.
2. Use each option's shown `energy_cost` and `status_updates`, not memory. A `HiddenRisk` entry changes R (+ adds, - subtracts). Gains on Health or Dignity at 10 are wasted.

## Step 2: plan the Energy (first matching rule wins)

1. **Health or Dignity in REC**: Health recovery and Mental recovery on the lower one until both are above 5; any point left to Network maintenance.
2. **Deadline quarter** (`nextRev` 3 months or less away): first Network maintenance if Network is still rising, and Prepare report materials if Output is still rising. "Still rising" = up since the last quarter end, or raised by the last action spent on it (at the first quarter end, both count). Points left: Defuse legacy risk if 2 remain and there is current risk evidence or R is 2+, otherwise recovery for the lower of Health and Dignity. **Performance push** (last grade C or D): points left go to Prepare report materials, and the main action is Apply for a key project.
3. **Risk** (current risk evidence, caution window, or R 2+): Defuse legacy risk (2) plus Health recovery or Network maintenance (1).
4. **Just promoted** since the last quarter end: Prepare report materials, Network maintenance, then Health recovery if Health is below 8, else Prepare report materials.
5. **Growth default**, never in a deadline quarter, only after the opening quarters with Health 6+ and no lower than at the last quarter end and no risk or performance warning since then: Skill learning (2) plus Health recovery (1).
6. **Capped**: if no growth stat rose when you last spent on it, Mental recovery and Health recovery instead (keeping both high until the promotion is our margin).
7. **Steady default**: three 1-point actions by need: Health recovery if Health is below 8; Mental recovery if Dignity is below 8; Network maintenance if Network is the weakest growth stat; otherwise Prepare report materials.

Hard rules:
1. Opening quarters (months 3 and 6): no 2-point action that costs Health or Dignity.
2. High-intensity work only in PUSH, after leaving the entry level, with R 0 and no incident yet, never two quarters running, never if it shows HiddenRisk.
3. Network maintenance at least every second quarter unless rule 1 took every point.
4. The reserve option only when every remaining action would hurt.

## Step 3: buy the Energy

The options and costs do not change while you buy. So plan all points from the first Energy observation, then buy one action per `take_action`, back to back, without observing in between, counting the remaining Energy from the shown `energy_cost`. Stop at 0 or after the reserve option, then observe for the main action. After any `success: false`, observe first.

## Step 4: main action (first matching line wins)

1. **Health 4 or lower**: Lay low and reduce risk.
2. **Not yet promoted**: Apply for a key project, every quarter, whatever the risk position.
3. **Current risk evidence** (never a stale signal or R alone): Lay low and reduce risk.
4. **Network 4 or lower, or Dignity is the REC reason**, outside a performance push: Repair a key relationship.
5. **Otherwise**: Apply for a key project.

A key project adds to all three growth stats, which promotion weighs; push Output with 1-point Energy, not the main action. Take another main action only when its shown effects clearly fix the stat behind REC better (for example rotation when Skill is far behind), check every main action for HiddenRisk, and never skip the main action.

## Step 5: record and adjust

1. Put the plan in the note's reason, for example `E:PR,NM,HR main:KeyProj`. At the next quarter end, compare; if an action did not do what it showed, add ` | L: <action> <effect>`.
2. **Stuck**: if a promotion window passes with no promotion and `duration_in_level` keeps growing, put the next two quarters into the weakest growth stat.
3. **Last year**: once the last review that can change the level is near, add no risk; use Defuse, recovery and relationship repair to finish strong.

`reference/public_rules.md` restates the published tables; read it only if you have not seen the employee handbook in this game.
