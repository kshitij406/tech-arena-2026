# V6 analysis: six completed DeepSeek runs (read-only, 27 Oct)

Runs: v4.1 run 1 (`434f2555`), v4.1-C, v4.1-D, v4.1-E, v5.2-A and v5.4-A. All six reached month 48.

Sources (our own outputs only): `gamelogs/games/*.json`, `tools/analyze_run.py` on each runner folder, and `results/logs/<run>-watchdog.log`.
- Stats at a review are the agent's last note before the grade arrives.
- "Level highs" are the highest Skill, Network and Output seen in any note at that level across all six runs. They are observations, not engine numbers, and stay out of `solution/`.
- No paid calls, no engine internals, no Skill edits.

## 1. Score breakdown

| Run | Score | Level /30 | Wealth /20 | Health & dignity /15 | Skill /15 | Risk /10 | Network /10 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v4.1 run 1 | 72.3 | 15.0 (L5) | 9.1 (36.5) | 15.0 | 14.5 (116) | 10.0 (0) | 8.7 (52) |
| v4.1-C | 60.9 | 12.0 (L4) | 7.9 (31.6) | 15.0 | 10.0 (80) | 10.0 (0) | 6.0 (36) |
| v4.1-D | 56.6 | 15.0 (L5) | 4.4 (17.7) | 15.0 | 12.0 (96) | 4.0 (6) | 6.2 (37) |
| v4.1-E | 71.8 | 15.0 (L5) | 9.3 (37.2) | 15.0 | 14.9 (119) | 10.0 (0) | 7.7 (46) |
| v5.2-A | 64.9 | 15.0 (L5) | 6.7 (26.7) | 14.2 | 15.0 (128) | 5.0 (5) | 9.0 (54) |
| v5.4-A | 65.7 | 15.0 (L5) | 6.2 (24.8) | 15.0 | 14.1 (113) | 8.0 (2) | 7.3 (44) |
| **Mean** | 65.4 | 14.5 | 7.3 | 14.9 | 13.4 | 7.8 | 7.5 |
| **Headroom** | | **15.5** | **12.7** | 0.1 | 1.6 | 2.2 | 2.5 |

Raw values are in brackets.

- **Level has the most headroom.** L5 scores only 50% of the level term, and each extra level adds 3.0 points.
- **Wealth is second.** Final wealth tracks level timing, A grades and wealth-costing story choices. v4.1-D lost 8 wealth across 8 story choices and finished on 17.7.
- **Risk control** is either full (raw 0, three runs) or loses 2–6 points after an incident or late build-up.

## 2. Reviews

The table shows stats at each review. **P** = promoted, **miss** = not promoted.

| Run | M6 | M12 | M18 | M24 | M30 | M36 | M42 | M48 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v4.1 run 1 | C L1 S9 N3 O3 **P** | B L2 S21 N6 O6 **P** | B L3 S41 N16 O15 miss | B L3 S42 N21 O16 **P** | B L4 S58 N34 O20 miss | A L4 S75 N36 O26 miss | A L4 S95 N35 O26 **P** | B L5 |
| v4.1-C | C L1 S9 N3 O3 **P** | C L2 S21 N7 O4 miss | C L2 S21 N7 O6 miss | B L2 S21 N5 O6 **P** | B L3 S33 N21 O8 miss | B L3 S42 N19 O16 **P** | B L4 S58 N34 O23 miss | A L4 S76 N35 O21 miss |
| v4.1-D | C L1 S9 N3 O2 miss | C L1 S9 N3 O3 **P** | B L2 S21 N7 O6 **P** | B L3 S34 N21 O16 miss (incident) | B L3 S42 N21 O14 **P** | B L4 S64 N36 O26 miss | B L4 S80 N36 O26 miss | A L4 S94 N36 O26 **P** |
| v4.1-E | C L1 S9 N3 O3 **P** | C L2 S21 N4 O4 miss | B L2 S21 N7 O6 **P** | B L3 S38 N21 O14 **P** | A L4 S65 N33 O24 miss | A L4 S80 N36 O24 miss | A L4 S100 N36 O23 **P** | B L5 |
| v5.2-A | C L1 S9 N3 O3 **P** | C L2 S21 N7 O5 **P** | B L3 S35 N20 O15 **P** | B L4 S52 N21 O18 miss | A L4 S72 N36 O25 miss | A L4 S98 N34 O26 **P** | B L5 (incident) | B L5 |
| v5.4-A | C L1 S9 N3 O3 **P** | B L2 S21 N7 O6 **P** | B L3 S35 N21 O13 miss | B L3 S42 N21 O16 **P** | B L4 S60 N36 O14 miss | B L4 S82 N36 O14 miss | A L4 S96 N34 O26 **P** | B L5 |

Level highs seen: L1 S9 N3–7 O3; L2 S21 N8 O7; L3 S42 N21 O16; L4 S100 N36 O26.

**20 missed promotions.** By level:
- **L4, 12 misses.** Every miss had Skill 82 or lower, even with N36 O26 and an A grade (run 1 at M36, v4.1-D at M36 and M42). Every promotion had Skill 94 or higher (95, 94, 100, 98, 96). At L4, **Skill is the binding stat**. All six runs spent 12–18 months at L4 (v4.1-C never left it), and the A grades did not help.
- **L3, 4 misses:** N16 (run 1 M18), O8 (C M30), an incident (D M24) and O13 (v5.4 M18). The promotions had N19–21 and O14–16.
- **L2, 3 misses:** C M12 (O4), E M12 (N4 O4) and C M18 (N7 O6, grade C). The promotions had O5–6.
- **L1, 1 miss:** v4.1-D M6 with O2. Every L1 promotion had O3.
- The level highs drift over the game, so "below the high" is an approximation.

## 3. The two months before each missed promotion

| Run, review | Window field | Story choices that cost S/N/O | Rule the note cites |
| --- | --- | --- | --- |
| run 1 M18 | none (v4.1) | O−1 (certification) | building a promotion case |
| run 1 M30, M36 | none | none | — (Skill short, see §2) |
| C M12 | none | O−2, N−1 O−1 | build influence; formal risk assessment |
| C M18 | none | N−2 S−1 | focus on the project |
| C M30 | none | N−1, O−1 | negotiate; hand over cleanly |
| C M42 | none | O−1 | certification |
| C M48 | none | five choices, O−6 N−3 in total | CI gates, family move, guideline |
| D M6 | none | O−1, N−1 | guide a junior; escalate with evidence |
| D M24 | none | S−1 | transfer to a healthier team (crit risk) |
| D M36, M42 | none | N−1 O−1; N−1 | decline swap; block merge |
| E M12 | none | O−2 N−1, O−1 N−2 | CI suite; strict CI gates (notes in Chinese) |
| E M30, M36 | none | N−3; O−3 N−1 | principled-option choices |
| v5.2-A M24, M30 | 6/6 present | none; O−1 | keep the standard |
| v5.4-A M18 | 3/6 | none | — |
| v5.4-A M30, M36 | 1/6, 0/6 | none; O−1 | — |

- **The v5 runs (window field present) paid almost nothing in the window.** They still missed, because Skill was short at L4 (S52–82) or Output was short at L3 (O13).
- **The v4.1 runs (no window field) lost 1–9 points of Network or Output in 12 of 15 windows.** The notes cite principled-option habits: refusing, strict gates, formal reports, certification.
- **Window protection works where it applies, but it is not the main lever any more.** From M18 on, the gap is stat growth between reviews, mostly Skill at L4.

## 4. Deaths and near-misses

No deaths. There were two serious incidents, and both cut the risk score:
- **v4.1-D, about M24 (risk 4.0/10).** The HR signal reached level 3 in M22–23, after the M21 quarter end. No quarter end fell before the blow-up, so Defuse came only after it. Before that, level 2 ran M6–11 and the run defused at M9 and M12. The incident cost the M24 promotion as well.
- **v5.2-A, M42 (risk 5.0/10).** No Defuse or Lay low at all before M42. That was the only run with no risk action in the first 41 months. One level-2 signal came at M41. In the window it also took two Health−2/Dignity story costs (H6 D6 at M41).
- **v5.4-A** got a level-3 remark at M47 and finished with raw risk 2 (8.0/10), despite four Defuse quarters.
- **Runs with risk 0 (run 1, C, E)** answered every level-2 run of signals within a quarter end.

Health lows: H3 in the first quarter (v4.1-E M2–6, v5.2-A M5, v5.4-A M3). None followed through. Dignity low: v5.2-A D6–7 at M41, inside the window.

## 5. Tokens

| Run | Tokens/month | Calls | M1–12 | M13–24 | M25–36 | M37–48 | Input per call |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v4.1-C | 1.42M | 413 | 7.9M | 13.6M | 19.7M | 27.1M | 50k → 280k |
| v4.1-D | 1.56M | 423 | 8.6M | 14.1M | 23.1M | 29.1M | 49k → 298k |
| v5.2-A | 1.49M | 413 | 7.7M | 14.4M | 22.3M | 27.3M | 49k → 299k |
| v5.4-A | 1.49M | 422 | 8.1M | 14.6M | 21.2M | 27.6M | 50k → 279k |

Watchdog samples, one per minute. v4.1-E's log holds two watchdogs and run 1 has none, so both are left out; their totals are 1.46M and 1.55M per month.

- **Calls per month are flat** at about 100 per game year. Cost grows because each call resends the whole history: about 50k tokens at the start, plus about 550 per call. Year 4 costs 3.5 times year 1 and makes up 38–39% of all tokens.
- **Where the tokens go:** about 30% is the fixed base (system prompt, tool schemas, Skills) times about 420 calls. About 70% is accumulated history: about 208 `observe` results, 201 `take_action` calls with notes, and reasoning.
- **Output is 0.2%** (146k of 71.4M in v5.4-A).
- **The Skills cost little.** About 4,300 words is roughly 6k tokens per call, around 2.5M per run (3.5%). Cutting 1,000 words saves under 1% of tokens.
- **Two calls per decision is the floor** (`take_action` returns no state). Compression fires only near 838k, so it never fires.
- **The token score barely moves** with any Skill-side change: 60.5 at 1.49M per month, and 100 needs 0.5M per month. Each 0.1M per month is worth about 0.4 token-score points, which is 0.04 on the final score.

## Top 3 changes for v6, by expected gain

1. **From L3 on, put leftover Energy into Skill learning whenever Network and Output have stopped rising** (expected +3 to +6 points).
   - Evidence: all 12 L4 misses had Skill 82 or lower, all 5 L4 promotions had Skill 94 or higher, and A grades with N and O at their highs were still refused.
   - Every run spent 12–18 months at L4. One review earlier at L4 moves L5 forward 6 months; a second could reach L6 by M48 (+3.0) and raises salary, which feeds wealth.
   - Generic wording, no numbers: "a stat that no longer rises after growth actions has reached this level's limit; put Energy into the ones still rising, Skill first after the second promotion". Test it on the bot first, since the bot replays Energy policy for free.
2. **Defuse after any "piled up" or worse remark at the very next quarter end, even before the first promotion or in a deadline quarter. If no Defuse has happened for 4 quarter ends, spend 1 Energy on Defuse** (expected +1 to +2 points mean).
   - Evidence: risk raw 0 in the three runs that answered every signal. 4.0 and 5.0 in the two runs with an incident: v5.2-A did nothing for 41 months, and v4.1-D had no quarter end between the crit signal and the blow-up.
   - The incident also cost v4.1-D a promotion.
   - This also settles a rule conflict both Haiku testers reported (key project or Health first vs Defuse).
3. **Treat a Wealth cost like a Network or Output cost in the story filter: avoid it when a no-cost option exists** (expected +0.5 to +1.5 points).
   - Evidence: final wealth 17.7–37.2. The worst run (D) made 8 wealth-costing choices (−8). The two best (run 1, E) made 1 and 3.
   - Wealth is the second-largest headroom (12.7/20). Most of it comes from level timing and A-grade bonuses (change 1), so this is the part the story filter controls.

Not ranked:
- **Window-field drift** (the field is dropped after M12 in v5.4-A). The window months already cost almost nothing in v5.
- **Token cuts.** At most +0.1 on the final score.
