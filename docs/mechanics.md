# Mechanics of the dev game (development notes)

Qualitative conclusions about how the **development** simulation behaves, from our manual games and bot games played through the official MCP tools. Each conclusion has a confidence and the evidence size.

**Not for the submission.** Nothing here (numbers, event wording, remark wording) may be copied into `solution/` or a `SKILL.md`; the official evaluation uses other data and possibly other parameters. The Skills turn these findings into general strategy only. Raw tables: `tools/bot/results/` (summaries are tracked; `mechanics_draft.md` and the per-game CSV are regenerated locally by `tools/bot/checkpoint.py`).

Confidence: **high** = consistent across many games and policies; **medium** = clear in aggregate but with exceptions or confounds; **low** = suggestive, small or noisy sample.

Evidence base: experiment 1, 1,745 bot games across 17 quarterly policies, 100 per policy (`tools/bot/results/exp1_summary.md`); experiment 2, 640 games of 8 policies with keyword story choices (robustness check, `exp2_summary.md`); about 300 earlier exploratory games; 2 manual games.

## How the bot games were set up, and what they can and cannot tell us

- Every policy uses the **same frozen story-choice table** (learned from earlier dev games: visible effects from the log, risk credit from the monthly risk remark). So story choices follow identical rules in every policy; policies differ only in quarterly Energy and main actions. The game's own draw of events is still random.
- Because the table is learned from the dev dataset, it plays story events better than a naive rule but differently from an LLM reading the text. Absolute completion rates therefore say little about the agent; **differences between policies** are the useful signal.
- **Endings are attributed** before comparing policies (rules in `tools/bot/checkpoint.py`, `attribution`): a trust crisis is quarterly-caused only if the policy's quarterly actions added hidden risk in that game; a blackout is quarterly-caused only if a Health-costing Energy action came in the last two quarters; running out of money is event-caused; dismissals are mixed (reviews depend on growth both shape). Policy comparisons use completion and "score excluding event-caused endings".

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

## Visible stat limits per level (Claude subagent games, 26 Oct)

- **Visible growth stats appear capped per level.** In two entry-level games, story choices added about +50 to +60 Skill in the log, yet visible Skill stayed flat for 20 months. Network and Output behaved the same. In the completed game the values rose only after each promotion. This also explains "grades follow level" and why Skill learning at the entry level gained nothing visible. (medium: 3 games, consistent)
- **Dismissal is not only two Ds.** One game was dismissed on D then C, at the same review that promoted it. The handbook's "two weak half-year reviews" seems to include C. This corrects the "every dismissal had two consecutive Ds" line below, which came from bot games only. (low: 1 game)

## What decides promotion at each window (bot games, 26 Oct)

Source: `tools/bot/promotion_analysis.py exp1 exp3` (2,145 games, 12,410 reviews; status just before each review; "at the limit" = the highest value any game reached at that level). Dev notes only: no value here goes into a Skill.

- **Per-level limits confirmed.** Every level has a hard maximum for Skill, Network and Output. At the entry level 55 to 73% of quarter-end readings sit exactly on it. (high: 1,745 games)
- **Entry level: the grade is decided by time at level, not by stats.** No D in the first 12 months at the entry level (0 of 3,394 reviews); 78 to 84% D after that (n=1,232), even with all three stats at the limit (78%, n=537). A D never comes with a promotion (0 of 997). So entry-level promotion is won or lost in the first two windows. (high)
- **Inside those first two windows, what helps:**
  - all three growth stats at the limit at the review: 68% promoted (n=1,250) vs 22% with two, 11% with one, 2% with none (all windows);
  - Dignity 8 or higher: 32% vs 10% at 5 to 7 (n=118) and 0% at 4 or lower (n=15);
  - no incident in the last 6 months: 33% vs 23% (n=918);
  - a calmer risk remark: 36% (none) down to 25% (worst level), n≈300 to 1,500 per band.
  - Being at the limit for longer (both prior quarter ends) adds nothing over being at it at the review (31% vs 31%). Stats only need to be there when the review comes. (high)
- **Higher levels.** The grade gates promotion: from the second level, B → 100% (n=1,265) vs C → 9%; at the fourth level, A → 50% vs B → 2%. All three stats at the limit: 91% at the second level (n=759), 100% at the third (n=404). From the third level a minimum time at level also applies (29% in the first 6 months vs 82% after). (high)
- **Health** shows no positive link (slightly lower promotion with higher Health at the entry level, likely because policies that keep Health high spend less on growth). Dignity matters more than Health for promotion. (medium)

Implication for the Skills (general strategy, no values): before the first promotion, get every growth stat to the point where it stops rising before each review; once a stat stops rising, stop spending on it; keep Dignity high and avoid incidents; treat the first windows at a level as the ones that count.

## Promotion

- **Getting out of the entry level by the second review is the key early milestone.** Promotion chances at the entry level fall sharply after the second review, and staying leads to D grades and dismissal. (high)
- Players promoted early had more Skill, Network and Output in the months before. Skill shows the largest gap. (medium: post-promotion stats are mixed into the comparison)
- **Promotion coincides with a small drop in Network** (and sometimes Output in manual play), not reported in the log. (medium: average drop small, visible in about 1,600 promotions)
- Completed runs reach about four promotions; higher-scoring runs had one more promotion and more A grades. (medium)

## Hidden risk and incidents

- **HiddenRisk is never shown in the stats.** It is visible only as an effect on quarterly options (High-intensity work raises it; Defuse legacy risk and Lay low and reduce risk lower it) and in the ending score's risk-control dimension. (high)
- **Story choices are the main source.** Policies that never add risk through quarterly actions still have many trust crises. (high)
- **The first serious incident resets the risk barometer; the second ends the run** (trust crisis). (high)
- **The barometer warns, but not always in time**: before a first incident, the previous two monthly remarks were often at the most severe level, but in a large share of cases they were reassuring right up to the incident. (medium: about 600 incidents)
- Lay low and reduce risk as the main action reduces trust crises at little cost; Defuse legacy risk helps less per Energy point. Taking it on moderate risk evidence (risk total 2+, a high signal, or an incident in the last 6 months) is the best trade: taking it on any risk at all costs too much growth (more dismissals), and taking it only at high risk is too late when story choices are risky. (medium-high: experiments 1 and 2)

## Which quarterly choices pay off over 48 months (from policy comparison)

Rank by completion and score excluding event-caused endings (see `tools/bot/results/exp1_summary.md` for the live table):

- **Skill learning paired with Health recovery, with Apply for a key project as the main action, is the best simple policy** (58% completion; standard error about 5 points at 100 games). Our revised rules built on it reach 61 to 63%, against 53% for our first rules and 15% for the Output-push policy. (high for the ordering of good vs bad policies; medium for differences under 5 points)
- **Keep Apply for a key project as the main action in nearly every quarter.** Policies that replace it before reviews (Report results, Lay low, alternating) promote less and are dismissed more. (medium)
- **High-intensity work is a net loss.** The Output-push policy has by far the most quarterly-caused trust crises, and the greedy policy almost never finishes. (high)
- **Mentorship as the default main action** gives more D grades than key project. (medium)
- **Routine Defuse legacy risk** is roughly neutral: fewer incidents but slower growth. It is worth it when risk signals are up, not as a routine. (low-medium)
- Our own Skill rules as bot policies: v1 53%; v2 (key project every quarter, Skill learning with recovery from month 9, 1-point Output push in the deadline quarter) 61%; v3 (v2 without the push) 53%; v4 (Lay low on any risk) 57%; v5 (v2 plus endgame defuse and recovery from month 39) 56%, no gain in score; **v6 (v2 plus Lay low on moderate risk evidence) 63%**, adopted as the Skill rules. (medium)
- **State-based Skill-learning gate (v7, Skills v3)**: Skill learning only while Health is not falling and no performance warning is active. Same completion as v6 (52% vs 52%, 200 games each, `exp3_summary.md`) with half the Skill learning. The same v6 policy completed 63% in exp1 and 50% in exp3, so batch-to-batch noise at 100 games is about ±7 points, not ±5. (medium)
- **Endgame protection from month 39 did not raise the ending score** in the dev game: the health, dignity and risk-control dimensions were already near their best for completed runs. (low-medium)

## Robustness: does the ranking hold if story choices are worse?

Experiment 2 replaces the learned story table with a crude keyword rule (closer to reading option text cold). Almost every game then ends early from story-driven trust crises (55 to 72 of 80 per policy), so it cannot rank most policies. Two results stand out: the always-Lay-low policy and v6 complete 8 to 9% against 1% for v2 and v1, and they score best excluding event-caused endings. **When story choices carry more risk, cheap risk reduction on the main action matters most.** That is why the Skill rules adopt the v6 trigger: it costs nothing measurable when story choices are good and helps clearly when they are not. (medium)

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
