---
name: event-choice
description: Chooses one option for a story event in the Career Survival Agent game by estimating each option's effects and hidden risk, then applying the current mode. Use for every story event and follow-up step; not for quarter-end Energy or main actions.
---

# Event choice

Effects are hidden until you choose, and they are real trade-offs: an honest or helpful option can still cost Health, Network or Output. Decide from the text in front of you, never from recognising a particular event. Story events come up to three times a month and recovery only at quarter ends.

## Steps (in order)

1. Take the mode from `state-assessment`.
2. Estimate each option's effects with the cue table.
3. **Health filter**: with Health 5 or lower, strike options that may cost Health (if all may, keep the cheapest in Health).
4. **Risk filter**: strike options with a risk cue (if all remaining have one, keep the one that surfaces or fixes the problem openly).
5. **Money filter**: with Wealth 1 or lower, strike options that cost money, unless that strikes all.
6. **Growth filter** until your first promotion: strike options that may cost Network or Output, unless that strikes all.
7. Choose by your mode rule, then the tie-breakers.
8. Act with a run-loop note. If the choice carries a risk cue, add 1 to R.

## Cue table (our own estimates; correct them with what you measure)

| Option reads as | Likely effects |
| --- | --- |
| Principled: factual, respectful, holding a position politely | Dignity +; can raise Network or Output; can cost Network with someone who loses out |
| Cooperative: supporting colleagues, sharing work and credit | Network +, Dignity +; can cost Health or Output |
| Developing ability: study or a stretch task | Skill +; can cost Health, or Output briefly |
| Effortful: giving up rest to deliver more | Output +; Health -; can cost Dignity |
| Open delivery: making progress and problems visible | Output +, Dignity +, Network + |
| Passive: not responding, going along against your judgement | Dignity -, little gain |
| Hostile: attacking, embarrassing or excluding someone | Network -; can backfire |
| **Risk cue**: shortcut, cover-up, bending rules, blame-shifting, handling known wrongdoing privately instead of through the proper channel, or betting a known problem never surfaces | Looks good now; hidden risk that can surface later |
| Costs money | Wealth - |

## Mode rules

- **REC**: the option that best protects the stat behind REC (Health, Dignity or risk).
- **BAL**: the option that advances the weakest growth stat without taking Health or Dignity to 5 or lower.
- **PUSH**: the strongest Output or visibility gain; a small Health or Dignity cost is fine while both are 7 or higher.

In every mode:
1. Before the first quarter end, choose the option least likely to cost Health.
2. With signal `high` or `crit`, or inside the caution window, never add back a risk-cue option.
3. With Network 2 or lower, prefer cooperative options.
4. After a D grade, until the next review, prefer options that grow Output or make your work visible.
5. In the last year, prefer the safest option unless a stat is clearly behind.
6. Prefer long-term standing (trust, reputation, relationships) over a one-off gain.

Tie-breakers, in order: protect the weaker of Health and Dignity; avoid risk; advance the weakest growth stat (Output if a review is within 3 months); keep relationships intact.

## Follow-up steps

A returning event is a new decision with the current stats. Do not double down on an earlier choice that is now costing you; the open, repairing option is usually right.
