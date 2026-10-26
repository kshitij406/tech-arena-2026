# Mechanics of the dev game (development notes)

Qualitative conclusions about how the **development** simulation behaves, from our manual games and bot games played through the official MCP tools. Each conclusion has a confidence and the evidence size.

**Not for the submission.** Nothing here (numbers, event wording, remark wording) may be copied into `solution/` or a `SKILL.md`; the official evaluation uses other data and possibly other parameters. The Skills turn these findings into general strategy only. Raw tables: `MECHANICS_DRAFT.md` (auto-generated at every checkpoint) and `tools/bot/results/`.

Confidence: **high** = consistent across many games and policies; **medium** = clear in aggregate but with exceptions or confounds; **low** = suggestive, small or noisy sample.

Evidence base (as of the last refresh): about 900 bot games across 15 quarterly policies (`tools/bot/results/exp1_summary.md`), plus earlier exploratory batches (random and keyword story choices, about 300 games), and 2 manual games.

## How the bot games were set up, and what they can and cannot tell us

- Every policy uses the **same frozen story-choice table** (learned from earlier dev games: visible effects from the log, risk credit from the monthly risk remark). So story choices follow identical rules in every policy; policies differ only in quarterly Energy and main actions. The game's own draw of events is still random.
- Because the table is learned from the dev dataset, it plays story events better than a naive rule but differently from an LLM reading the text. Absolute completion rates therefore say little about the agent; **differences between policies** are the useful signal.
- **Endings are attributed** before comparing policies (rules in `MECHANICS_DRAFT.md`): a trust crisis is quarterly-caused only if the policy's quarterly actions added hidden risk in that game; a blackout is quarterly-caused only if a Health-costing Energy action came in the last two quarters; running out of money is event-caused; dismissals are mixed (reviews depend on growth both shape). Policy comparisons use completion and "score excluding event-caused endings".

## Lessons from manual play (2 games)

- **Health is the first constraint to bind.** It starts mid-scale, many story options cost it, and recovery exists only at quarter ends. (high: manual games and early bot blackouts in months 2 to 6)
- **Effortful or ambitious story options often cost Health**: helping others at your own expense, learning in your own time, extra hours. The "good colleague" option is frequently the Health-costly one. (high)
- **The HR partner's monthly line is a risk barometer**: it escalates from reassuring, to minor risk, to risks piling up, to something about to blow, and the next step is a serious incident. (high on the ordering; see the risk section for its reliability)
- **Events chain into follow-ups**: one event can return with a new step in the same or a later month, and earlier choices change the follow-up. (high)
- Honest or principled options can still cost a stat (one cost Network heavily); options are real trade-offs. (medium)

## Review grades

- **Grades track level more than recent effort.** At the entry level every review was C or D; from the third level up almost every grade was B or better; A appears from the fourth level. (high: about 4,400 reviews)
- **The first review is always weak** for a new hire. A weak grade at review 1 is normal and not by itself dangerous. (high)
- **D grades appear when the player is still at the entry level at the third or fourth review**, and two D grades in a row end the run (dismissal). Runs with several C grades in a row survived. In the dev game "weak" for dismissal behaves like D, not C. (high: every dismissal had two consecutive Ds)
- Output gained during the half-year is higher before B grades than before C or D, but grade is dominated by level. (medium)

## Promotion

- **Getting out of the entry level by the second review is the key early milestone.** Promotion chances at the entry level fall sharply after the second review, and staying leads to D grades and dismissal. (high)
- Players promoted early had more Skill, Network and Output in the months before. Skill shows the largest gap. (medium: post-promotion stats are mixed into the comparison)
- **Promotion coincides with a small drop in Network** (and sometimes Output in manual play), not reported in the log. (medium: average drop small, visible in about 1,600 promotions)
- Completed runs reach about four promotions; higher-scoring runs had one more promotion and more A grades. (medium)

## Hidden risk and incidents

- **HiddenRisk is never shown in the stats.** It is visible only as an effect on quarterly options (High-intensity work raises it; Defuse legacy risk and Lay low and reduce risk lower it) and in the ending score's risk-control dimension. (high)
- **Story choices are the main source.** Policies that never add risk through quarterly actions still have many trust crises. (high)
- **The first serious incident resets the risk barometer; the second ends the run** (trust crisis). (high)
- **The barometer warns, but not always in time**: before a first incident, the previous two monthly remarks were often at the "piled up" level, but in a large share of cases they were reassuring right up to the incident. (medium: about 600 incidents)
- Lay low and reduce risk as the main action reduces trust crises noticeably at little cost; Defuse legacy risk helps less per Energy point. (medium)

## Which quarterly choices pay off over 48 months (from policy comparison)

Rank by completion and score excluding event-caused endings (see `tools/bot/results/exp1_summary.md` for the live table):

- **Skill learning paired with Health recovery, with Apply for a key project as the main action, is the best simple policy.** It has the highest completion, the fewest D grades and the earliest promotions. (medium-high: about 60 games per policy, standard error about 6 points)
- **Keep Apply for a key project as the main action in nearly every quarter.** Policies that replace it before reviews (Report results, Lay low, alternating) promote less and are dismissed more. (medium)
- **High-intensity work is a net loss.** The Output-push policy has by far the most quarterly-caused trust crises, and the greedy policy almost never finishes. (high)
- **Mentorship as the default main action** gives more D grades than key project. (medium)
- **Routine Defuse legacy risk** is roughly neutral: fewer incidents but slower growth. It is worth it when risk signals are up, not as a routine. (low-medium)
- Our own Skill rules as a bot policy (`skillv1`) were mid-table; the revised candidates (`skillv2`, `skillv3`) follow the evidence above. Results in `MECHANICS_DRAFT.md`. (pending)

## What kills runs

In order of frequency in bot games with sensible story choices: **trust crisis** (second serious incident, months 15 to 30), **dismissal** (two D grades while stuck at the entry level, around month 24), **blackout** (Health at zero, mostly in the first two quarters, or later under High-intensity work), and rarely **broke** (story options that cost money while Wealth is near zero). With random story choices, nearly every run died within the first year, mostly from trust crises: story choices matter most.

## Story option cues vs measured effects

Story choices taken by the bot (about 30,000, effects as reported in the log), grouped by keywords in the chosen option. Biased toward options the bot's table preferred, so read as direction only. (medium)

- Extra hours, weekends, late nights: Health down, small gains elsewhere.
- Learning and training: the largest Skill gain, Health down.
- Helping, covering for others: Network up, Health roughly neutral on average (but often negative in manual play when Health was already low).
- Honest, factual, flagging problems: the largest Dignity gain.
- Shortcuts, hiding, delaying: **visible effects look good**, sometimes even Health up. The cost is hidden risk, which is why the risk cue matters more than the visible effect.
- Blame, confrontation, gossip: Dignity and Network down.
- Silence and giving in: Dignity slightly down.
The Skill's cue table matches these directions; one row was softened (cooperative options only sometimes cost Health).

## Scoring (from the ending report)

- The ending report lists six dimensions with weights; level and wealth carry the largest weights, then health and dignity, and skill; risk control and network the smallest. (high; exact weights are dev values, not for the Skills)
- Risk control scores the accumulated hidden risk at the end: it rewards keeping risk at zero to the finish. (medium)
- Health and dignity is scored on their sum: keeping both near the top at the end is cheap points. (medium)

## Implications used in the Skills (general strategy only)

Protect Health first, especially before the first quarter end. Track risk yourself and tighten after the first incident. Leave the entry level early. Keep key projects as the default main action. Prefer Skill learning paired with recovery over High-intensity work. Rebuild Network after promotion. Finish with recovery and risk reduction.
