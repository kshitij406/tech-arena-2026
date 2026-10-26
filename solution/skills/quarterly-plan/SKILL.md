---
name: quarterly-plan
description: Plans the quarter-end turns of the Career Survival Agent game. It runs the quarter planner script once, then spends the 3 Energy points one action at a time and picks the single main action, using the mode, the review calendar, the hidden-risk position and the effects shown in observe. Use whenever observe shows the quarterly Energy allocation or the quarterly main action (months 3, 6, 9 ... 48).
---

# Quarterly plan

At each quarter end you get 3 Energy (unused Energy is lost), then one optional main action. All bands and time windows here are our own safety margins on the published scales, not simulation thresholds.

## Step 1: run the planner (once per quarter end)

At the first Energy observation of the quarter end, call the `bash` tool once:

`python3 <skill_directory>/script/plan_quarter.py M=<month> L=<level> H= D= S= N= O= E=<remaining Energy> G=<last grade or -> GM=<month it arrived or -> R= sig= B= inc=<month of last incident or -> warn=<warnings since the last quarter end: health,dignity,risk,perf, or none> q1=<last quarter-end note as H8,D9,S5,N3,O2,L1> q2=<the one before> lastE=<last E codes> lim=<lim from the last quarter note> hg=<Health gain shown on Health recovery> dg=<Dignity gain shown on Mental recovery>`

- `<skill_directory>` is the `skill_directory` returned when you loaded this Skill. Omit any key you do not have.
- It prints one line: `MODE= nextRev= DEADLINE= TOPUP= ENERGY= MAIN= WHY=`.
- Codes: NM Network maintenance, PR Prepare report materials, HR Health recovery, MR Mental recovery, SL Skill learning, DF Defuse legacy risk; KeyProject = Apply for a key project, LayLow = Lay low and reduce risk, Repair = Repair a key relationship.
- Write MODE and `nextRev` into your notes. Buy the ENERGY codes in order (Step 3), then take MAIN.
- Take MAIN as printed, even if recovery has since raised Health. Replace a planned action with Health recovery only if its shown effects add HiddenRisk, or it is a 2-point action costing Health or Dignity in the opening quarters (months 3 and 6).
- Never run anything else; run it once per quarter end.

If the call fails or prints `ERROR=`, use the fallback rules for this quarter end only; run the planner again at the next one. Write a missing value as `-`.

## Step 2: read the options

1. Each option shows its `energy_cost` and `status_updates`. Use those numbers, not memory.
2. A `HiddenRisk` entry is never visible in your stats: add a + to R, subtract a -.
3. Gains on Health or Dignity already at 10 are wasted.

## Step 3: buy the Energy actions

1. Buy one action per `take_action`: observe, act, observe, act.
2. Check the remaining Energy in each observation.
3. Stop when Energy is 0 or you take the reserve option. The main action phase follows.
4. Then take the main action. Check its shown effects for HiddenRisk first; taking no main action wastes the quarter.

## Step 4: record

1. Every quarterly note uses the run-loop schema. Put the plan and `lim` in its reason field, for example `… | E:PR,NM,HR main:KeyProj lim:N3`.
2. **`lim` (observed limit)**: each growth stat that did not rise after you last spent on it at this level, with the highest value it reached at this level. Clear it after a promotion; drop a stat once it rises above its value.
3. If an action did not do what it showed, add ` | L: <action> <effect>`.

## Fallback rules (only when the planner fails)

Terms:
- Mode from `state-assessment`.
- **Deadline quarter**: the next review is 3 months or less away.
- **Below its limit**: not in `lim`, or under its value there.
- **Capped**: all three growth stats at their limit.

**Energy** (first matching rule wins):
1. **Health or Dignity is the REC reason**: Health recovery or Mental recovery on the lower until both are above 5; then top up as in rule 2 in a deadline quarter; then Network maintenance while Network is below its limit.
2. **Deadline quarter, or any quarter after a D** (our policy: the next review is survival-critical): Network maintenance if Network is below its limit; Prepare report materials if Output is below its limit; then Defuse legacy risk if 2 points remain and there is current risk evidence or R is 2+; after a C or D, Prepare report materials while Output is below its limit; otherwise recovery for the lower of Health and Dignity.
3. **Risk** (current risk evidence, a risk warning, or R 2+): Defuse legacy risk plus Health recovery (Health below 8) or Network maintenance.
4. **Just promoted**: Prepare report materials, Network maintenance, then Health recovery if Health is below 8, otherwise Prepare report materials.
5. **Growth default**: after the opening quarters, Health 6+ and not lower than at the last quarter end, no risk or performance warning since then, Skill below its limit: Skill learning plus Health recovery.
6. **Steady**: per point, Health recovery if Health is below 8; Mental recovery if Dignity is below 8; Network maintenance if Network is the weakest growth stat; otherwise Prepare report materials while Output is below its limit; when capped, recovery for the lower of Health and Dignity.
7. **Last quarter end with no review left before month 48**: Defuse legacy risk if R is above 0, then recovery.

Hard rules:
1. Opening quarters: no 2-point action that costs Health or Dignity.
2. High-intensity work only in PUSH, after leaving the entry level, with R at 0 and no incident yet, never two quarters running, never with HiddenRisk shown.
3. Never two quarters in a row without Network maintenance unless rule 1 took every point.
4. The reserve option only when every remaining action would hurt you.

**Main action** (first match wins):
1. Health 4 or lower at the first Energy observation (before recovery): Lay low and reduce risk.
2. Not yet promoted: Apply for a key project, whatever the risk position.
3. Current risk evidence (signal `high` or `crit`, or an incident inside the caution window): Lay low. R alone never counts.
4. Last quarter end with no review left: Lay low if R is above 0, otherwise Repair a key relationship.
5. Network 4 or lower, or Dignity is the REC reason, except in a deadline quarter after a C or D: Repair a key relationship.
6. Otherwise: Apply for a key project; push Output with 1-point actions, not by swapping the main action.

## Reference

`reference/public_rules.md` restates the published tables. Read it only if you have not seen the employee handbook in this game.
