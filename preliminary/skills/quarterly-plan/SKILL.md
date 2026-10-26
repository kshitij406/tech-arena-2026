---
name: quarterly-plan
description: Plans the quarter-end turns of the Career Survival Agent game - spends the 3 Energy points one action at a time and picks the single main action - using the mode, weakest dimension, calendar and the effects shown in observe. Use whenever observe shows the quarterly Energy allocation or the quarterly main action (months 3, 6, 9 ... 48).
---

# Quarterly plan

At each quarter end you get 3 Energy (no carry-over) and then one optional main action. These have the largest long-term effect in the game, so plan them deliberately.

## Read the options first

Each quarterly option in `observe` lists its `energy_cost` and its `status_updates` for this run. **Use those numbers, not memory.** Some show a hidden-risk change that is never visible in your stats; treat a + there as adding 1 to your own risk count and a - as removing 1.

Ignore gains on a stat that is already at its cap (Health or Dignity at 10): they are wasted.

## Step 1: get the state

From `state-assessment`: mode, weakest growth dimension, wellbeing trend, months until the next review, own risk count.

## Step 2: spend Energy (one take_action per action)

Plan all 3 points first, then buy them one per turn (observe, act, observe, act ...), checking remaining Energy each time.

Default (BALANCED): three 1-point actions with only positive effects, chosen to fix the weakest areas:
- Network maintenance if Network is the weakest growth stat or 4 or lower (cheap insurance against isolation);
- Prepare report materials if Output is weakest or a review is next;
- Health recovery if Health is below 7; Mental recovery if Dignity is below 7.
Never take Network maintenance zero times in two consecutive quarters.

Use a 2-point action only when it is clearly worth more than two 1-point actions:
- **Skill learning**: Skill is clearly the weakest, Health is 6 or higher and not falling. Pair it with Health recovery.
- **High-intensity work**: only in PUSH, only in the quarter before a review, never when Health or Dignity is falling, and never twice in a row. Check its shown effects for hidden risk.
- **Defuse legacy risk**: when your own risk count is 2 or more, after a risk warning, or once every few quarters in the second half of the run. Risk control is scored at the end.

RECOVER: spend on Health recovery and Mental recovery first, on whichever is lower; then Network maintenance if Network is low.

Use the reserve option only if every remaining action would hurt you.

## Step 3: choose the main action

| Situation | Main action |
| --- | --- |
| RECOVER with Health 4 or lower, or own risk count 3 or more | Lay low and reduce risk |
| Network or Dignity is the problem | Repair a key relationship |
| Last review was C or D | Report results to your manager |
| Review comes next and the mode is BALANCED or PUSH | Report results to your manager, or Showcase results if Dignity is lower than Network |
| Skill is the weakest | Build a mentorship or Apply for rotation (pick the one whose shown effects suit the second-weakest stat) |
| BALANCED default | Apply for a key project |

Treat Fight for resources as a possible source of friction. Use it only when its shown effects are clearly best and nothing is at risk. Taking no main action wastes the quarter; avoid it.

## Step 4: record

In the main-action note record the plan in short form, for example `Q6 E:NM,PR,HR main:KeyProj`. At the next quarter end, compare stats with that note. If an action's effect differed from what was shown, add a `learned:` item.

## Across the 48 months

- **Months 1 to 18**: build Skill and Network so the first promotions come early; keep Health and Dignity at 6 or higher.
- **Months 19 to 36**: convert into Output before each review; push for promotion where the mode allows.
- **Months 37 to 48**: after the last review that can still change the level, stop adding risk. Use Defuse legacy risk, recovery and relationship repair so health, dignity, network and risk control finish strong.
- If `duration_in_level` keeps growing with no promotion, raise the weakest of Skill, Network and Output for two quarters in a row rather than spreading thinly.

All numeric bands here are our own safety margins on the published scales, not simulation thresholds.

## Reference

`reference/public_rules.md` restates the published tables (actions, salary, review grades, failure directions). Read it only if you have not seen the employee handbook in this game.
