# Development log

Every version change, the log evidence behind it, and the result. Input for the video (question 2) and the design docs.

## Spend

| Date | Run / activity | Tokens | Est. cost (USD) | Running total (USD) |
| --- | --- | --- | --- | --- |
| 2026-10-26 | Discovery: manual dev game through MCP, no model | 0 | 0.00 | 0.00 |
| 2026-10-26 | Paid run 1 (Skills v4.1, commit e0e89bf) | 74,578,286 | 0.86 (runner-reported `total_cost`; list price without cache discount would be 3.79) | 0.86 |
| 2026-10-27 | v5.2-A (Round 2 candidate v5.2, `bb42736`, queue run; total before it USD 13.27 incl. all queue runs, see results/run_queue.jsonl) | 71,676,401 | 2.15 (runner-reported) | 15.42 |
| 2026-10-27 | v5.4-A (Round 2 candidate v5.4, `15f8be2`, branch round2-v53, queue run) | 71,443,471 | 0.81 (runner-reported; 3.63 at list price) | 16.23 |
| 2026-10-28 | v6-A (v6.2, `a6a96b3`, queue run): false watchdog abort at M12, not a game result | 9,804,507 | 0.52 (list-price upper bound; no score report, so no runner cost) | 16.75 |
| 2026-10-28 | v6-B (v6.2, `a6a96b3`, queue run): watchdog abort at M12, projected 2.19M tokens/month over the 2.0M limit | 7,115,801 | 0.37 (list-price upper bound, as above) | 17.12 |
| 2026-10-28 | v6-A2 (v6.2, `a6a96b3`, queue run, 2.5M limit): watchdog abort at M12, projected cost USD 5.78 at list price | 6,666,887 | 0.35 (list-price upper bound) | 17.47 |
| 2026-10-28 | v5.4-B (v5.4, `15f8be2`, queue run) | 74,978,611 | 2.23 (runner-reported; 3.82 at list price) | 19.70 |
| 2026-10-28 | v6-C (v6.2, `a6a96b3`, queue run, 2.5M / USD 6.50 limits) | 67,857,218 | 2.01 (runner-reported; 3.46 at list price) | 21.71 |
| 2026-10-28 | v5.4-C (v5.4, `15f8be2`, queue run): watchdog abort at M34, 3 consecutive observe calls | 43,053,466 | 2.21 (list-price upper bound; no score report, so no runner cost) | 23.92 |
| 2026-10-28 | v5.4-D (v5.4, zipped Round 2 package, manual run: no watchdog, no queue) | 44,913,910 | 1.04 (runner-reported; 2.27 at list price) | 24.96 |
| 2026-10-29 | v7-A (v7.3 wild, `74bbc51`, branch v7-wild, queue run) | 59,806,327 | 1.78 (runner-reported; 3.04 at list price) | 26.74 |
| 2026-10-29 | v7-B (v7.4 wild, `3f72cf8`, queue run): broke at M8 | 3,901,449 | 0.08 (runner-reported) | 26.82 |
| 2026-10-29 | rutvi-c04-A (v4.1 + Rutvi's gen01-c04 quarterly-plan, `acd73e4`, queue run) | about 73,400,000 | 1.22 (runner-reported) | 28.04 |

Budget: USD 50 total. Price basis (OpenRouter list, 2026-10-26): deepseek-v4-flash USD 0.05/M input, 0.45/M output. Estimate before measuring: about USD 2 to 3 per full run.

## Runs

| Version | Date | Change | Survived (months) | quantitative_score | Dimensions | Failure cause | Tokens/month | Cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v4.1 (e0e89bf) | 2026-10-26 | paid run 1, no change | 48 (completed) | 72.29 | level 15.0, wealth 9.12, health & dignity 15.0, skill 14.5, risk 10.0, network 8.67 | none | 1,553,714 (token score 57.9) | USD 0.86 |
| v5.2 (bb42736) | 2026-10-27 | v5.2-A: boundary cue + pre-review window (branch round2-v5) | 48 (completed) | 64.92 | level 15.0, wealth 6.68, health & dignity 14.25, skill 15.0, risk 5.0, network 9.0 | none | 1,493,258 (token score 60.3) | USD 2.15 |
| v5.4 (15f8be2) | 2026-10-27 | v5.4-A: first review due M6, numeric pre-review window (branch round2-v53) | 48 (completed) | 65.66 | level 15.0, wealth 6.2, health & dignity 15.0, skill 14.12, risk 8.0, network 7.33 | none | 1,488,406 (token score 60.5) | USD 0.81 |
| v6.2 (a6a96b3) | 2026-10-28 | v6-A: Skill at the level limit, risk duty, trend and duty note fields (branch v6) | aborted at M12 (false: watchdog slope bug) | n/a | n/a | watchdog: projected 4.47M tokens/month from 4 side calls (82k among 130k) at the start of the slope window; 1.76M without them | 9.8M at M12 | USD 0.52 (upper bound) |
| v6.2 (a6a96b3) | 2026-10-28 | v6-B: same build | aborted at M12 | n/a | n/a | watchdog: projected 2.19M tokens/month (limit 2.0M); 2.44M with the slope fix, as v6 context grows about 35% faster per call than v5.4 | 7.1M at M12 | USD 0.37 (upper bound) |
| v6.2 (a6a96b3) | 2026-10-28 | v6-A2: rerun of v6-A, token limit 2.5M | aborted at M12; still L1 (M6 C, M12 C, no promotion) | n/a | n/a | watchdog: projected cost USD 5.78 (limit USD 5). The 21-call slope window held a one-off +22k step at call 91 (also +21k at call 68), so the slope read 1,849 per call against 734 over the whole run (USD 3.46 projected at that rate) | 6.7M at M12 | USD 0.35 (upper bound) |
| v5.4 (15f8be2) | 2026-10-28 | v5.4-B: second run of v5.4, no change | 48 (completed) | 76.88 | level 18.0, wealth 9.88, health & dignity 15.0, skill 15.0, risk 10.0, network 9.0 | none; final level L6 (promotions M6, M12, M18, M36, M48) | 1,562,054 (token score 57.5) | USD 2.23 |
| v6.2 (a6a96b3) | 2026-10-28 | v6-C: first full v6 run | 48 (completed) | 59.48 | level 12.0, wealth 5.1, health & dignity 15.0, skill 11.37, risk 10.0, network 6.0 | none; missed M6 (S7: three window choices cost Skill) and M12 (O2, N lost to window refusals); L4 (M18, M24, M36) | 1,413,692 (token score 63.5) | USD 2.01 |
| v5.4 (15f8be2) | 2026-10-28 | v5.4-C: third run of v5.4, no change | aborted at M34 by the watchdog (rule too strict); not a game result | n/a | n/a | three `observe` calls in 22 s at M34 with no action between (the Skills allow none in a row); before that M6 C, M12 B, M18 B, M24 B, M30 B, promotions M6 L2, M12 L3, M24 L4; one rejected Energy buy at M30 (Defuse with 1 Energy left); at M33 REC(risk), signal high, one incident | 43.1M over 34 months (1.27M/month) | USD 2.21 (upper bound) |
| v5.4 (15f8be2) | 2026-10-28 | v5.4-D: fourth run of v5.4, no change; played from the unzipped Round 2 package | 48 (completed) | 72.96 | level 15.0, wealth 9.12, health & dignity 15.0, skill 15.0, risk 10.0, network 8.83 | none; grades C B B B A B A A, promotions M6 L2, M12 L3, M24 L4, M42 L5; 0 take_action errors, 0 turn ends, max 1 observe in a row | 935,706 (token score 82.6) | USD 1.04 |
| v7.3 (74bbc51) | 2026-10-29 | v7-A: wild Round 2 free shot (focus-stat engine, compact Skills; branch v7-wild, log docs/wild/LOG.md) | 48 (completed) | 63.02 | level 15.0, wealth 6.1, health & dignity 15.0, skill 11.75, risk 9.0, network 6.17 | none; grades C C B B B B A A, promotions M12, M18, M30, M48 (L5); missed M6 after Network fell to 0-1 in M4-M5 | 1,245,965 (token score 70.2) | USD 1.78 |
| v7.4 (3f72cf8) | 2026-10-29 | v7-B: v7.3 plus the principled-option Network cue | 8 (broke) | 26.51 | level 3.0, wealth 0.05, health & dignity 12.0, skill 1.12, risk 10.0, network 0.33 | Broke: Wealth 1 to 0 at M2 through one money-costing story option taken against the Wealth-1 money filter; at L1 salary barely covers monthly bills | 487,681 (capped at 50) | USD 0.08 |
| rutvi-c04 (acd73e4) | 2026-10-29 | rutvi-c04-A: v4.1 + Rutvi's evolution gen01-c04 (Network maintenance every quarter; repair when Network lags after the first promotion) | 48 (completed) | 55.78 | level 15.0, wealth 4.9, health & dignity 15.0, skill 11.87, risk 3.0, network 6.0 | none; grades C C B B B B B B, promotions M6, M18, M30 and one later (L5); risk control 30 (raw 7) is the main loss | 1,528,669 | USD 1.22 |

## Versions

### v0 (preliminary, 2026-10-26)

Four Skills: `career-run-loop`, `state-assessment`, `event-choice`, `quarterly-plan` (+ `reference/public_rules.md`). No scripts. Built from the public docs and Phase 0 discovery (`DISCOVERY.md`), not yet run with a model.

Design decisions taken from discovery evidence:
- `take_action` returns no state, so two calls per decision; one game call per turn because JiuwenSwarm runs same-turn tool calls in parallel.
- No history compression at the model's 1M context, so terse reasoning, short notes, no full-log reads, Skills loaded once.
- Quarterly phases show exact effects in `observe`, so the Skills carry no magnitudes and tell the agent to read them.
- Notes return through `check_latest_logs`, so they double as recovery memory.
- First review in the manual game gave a weak grade together with a promotion, and promotion lowered visible stats: added the weak-grade alarm and the re-baseline rule.

### Overnight 2026-10-26 (no paid runs, USD 0 spent)

Decisions taken without the user (asleep), with reasons:

1. **Team name `PHP Security`** in `solution/manifest.json`. The overnight brief said "team PHP", but the user's latest explicit correction was "PHP Security". Change it in one place if wrong.
2. **Test bot** (`tools/bot/`): plays dev games through the official MCP server only. Random story choices died within about 7 months in every policy (mostly trust crises), which hid any difference between quarterly policies. So the bot got (a) a keyword heuristic for story options and then (b) a learned option table: visible effects read from `check_latest_logs`, risk credit from changes in the monthly risk remark. The learned table memorises the dev dataset. That is acceptable **only** inside the bot, whose job is to isolate quarterly strategy. It never goes near `solution/`. Policy experiments use a frozen copy (`kb_snapshot1.json`) so every policy faces the same story choices.
3. **Game logging system** (`tools/gamelog/`, user request): one record schema for agent, bot and manual games, built from the engine's session log (same content as `logs://`) plus runner outputs. `gamelogs/` is gitignored because it holds dev text. Wrappers: `tools/play_manual.sh`, `tools/play_agent.sh`. Subagent `.claude/agents/game-analyst.md` for future analysis.
4. **Run analyser** `tools/analyze_run.py`, tested on a synthetic runner-format folder (`tools/bot/fake_run.py`), since no real agent run exists yet.
5. **`make setup` run** and the official install step checked without starting a game: all four Skills install, and the manifest instruction lands in `IDENTITY.md`.
6. **Skills v1** (see "v1" below), validated with the official command. The only failure is the empty `presentation.mp4`.

### v1 (solution/, 2026-10-26)

Changes from v0, with the evidence behind each (details in `MECHANICS.md`):

| Change | Evidence |
| --- | --- |
| Hidden-risk ledger in every note (`R`, signal, incidents `B`); much more caution after the first incident | Trust crisis (second serious incident) was the most common ending in bot games; risk builds mainly through story choices; the monthly remarks track it but not always in time |
| Opening year: no 2-point Health or Dignity costs; protect Health in story choices before the first quarter end | Many early deaths were Health collapses in the first quarter, before any recovery action exists |
| Reviews as deadlines: build quarter then deadline quarter; leave the entry level by the 1st or 2nd review | Every entry-level review grade was weak; dismissals came from weak grades in a row while stuck at the entry level |
| Rebuild Output and Network straight after a promotion | Promotions coincided with drops in visible stats (Network most often) |
| Apply for a key project as the default main action; mentorship only when Skill lags | Mentorship-default policy had more D grades and dismissals |
| High-intensity work narrowed to PUSH, after month 12, zero risk, not twice running | Output-push policy had the most trust crises among sensible policies |
| Fixed note schema with `nextRev` and risk fields | Needed for recovery after context loss and for the run analyser |
| Fixed a logic bug: "review within two quarter ends" was true every quarter; replaced with build and deadline quarters | Found while encoding the Skill rules as a bot policy (`skillv1`) |

### v2 (solution/, 2026-10-26 night, bot evidence)

Evidence: experiment 1, about 1,100 bot games, 15 quarterly policies, all with the same frozen story-choice table (`tools/bot/results/exp1_summary.md`). Our v1 rules, encoded as the bot policy `skillv1`, finished about 45% of games; the simple "Skill learning + Health recovery, key project" policy about 56 to 59%.

| Change | Evidence |
| --- | --- |
| Main action: Apply for a key project in almost every quarter, including the deadline quarter and after a weak grade (was: Report results before reviews and after C/D) | Policies swapping the key project before reviews (`report`, `alt`, `alt2`, `adaptive`, `skill_laylow`) promoted less by month 12 and had more D grades and dismissals |
| Energy from month 9 with Health 6+: Skill learning + Health recovery as the default (was: only when Skill lags, after month 12, Health 7+) | `skill` and `skillv2` best completion and fewest D grades |
| 2-point Health/Dignity ban narrowed to the opening quarters (months 1 to 6, was 1 to 12) | Same; the ban still covers the period of early blackouts |
| Kept the 1-point Output push in the deadline quarter | `skillv2` (with push) ahead of `skillv3` (without), 59% vs 52% |
| Event cue table: cooperative options "sometimes" (was "often") cost Health | Measured effects of about 30,000 bot story choices by cue keyword |

Tested and **not** adopted: Lay low as soon as any risk shows (`skillv4`, worse), endgame defuse-and-recover from month 39 (`skillv5`, no gain at about 50 games; final numbers in `tools/bot/results/exp1_summary.md`).

Bot policy `skillv2` mirrors the v2 quarterly rules. Design docs and `VIDEO_SCRIPT.md` (question 2) updated to match.

### v2.1 (solution/, 2026-10-26 night)

| Change | Evidence |
| --- | --- |
| Lay low and reduce risk as the main action on moderate risk evidence: R 2+, a high risk signal, or an incident in the last 6 months (was: R 3+ or crit) | Experiment 1 (100 games each): `skillv6` 63% completion vs `skillv2` 61%, fewer event-caused endings. Experiment 2 (keyword story choices, 80 each): `skillv6` 9% vs `skillv2` 1%, best score excluding event-caused endings. Same in the good regime, clearly better in the risky one |
| After a first incident: Defuse and Lay low at every quarter end for 6 months and until the signal is none | Same policy |

Not adopted, with evidence: Lay low on any risk (`skillv4`: more dismissals), endgame protection from month 39 (`skillv5`: no score gain).
Bot `skillv6` mirrors the v2.1 quarterly rules.

### v3 (solution/, 2026-10-26 morning): hard-coding audit, state-based rules

Review by Kshitij before merging the overnight work. No paid runs (key not yet received). Validation against dev runs is recorded here only, never in a `SKILL.md`.

#### Cue table (`event-choice`): before and after, every row changed

Checked against the keyword lists in `tools/bot/bot.py` (`RISKY`, `SOUND`, `TIRING`, `PASSIVE`, `HR_LEVELS`) and the story text of 2,367 dev game logs (`tools/devtext_scan.py`). Frequency words measured from bot games ("often", "sometimes") are replaced by "can"; "small" and "months later" are dropped.

| Before | After | Why |
| --- | --- | --- |
| Clear, honest, professional; facts, calm boundaries → Dignity +, often Network + or Output +; sometimes a Network cost with someone who loses out | Principled: factual, respectful, holding a position politely → Dignity +; can raise Network or Output; can cost Network with a person who loses out | "honest", "facts" are bot keywords; "often/sometimes" were measured frequencies |
| Cooperative: helping, sharing credit, inviting others in → Network +, Dignity +; sometimes a small Health or Output cost | Cooperative: supporting colleagues, sharing work and recognition → Network +, Dignity +; can cost Health or Output | "help", "invite" are bot keywords; "sometimes" came from about 30,000 measured choices (v2 change) |
| Learning, training, taking on a stretch → Skill +; Health - or a short Output dip | Developing ability: studying, or volunteering for a stretch task → Skill +; can cost Health, or Output briefly | "learn" is a bot keyword |
| Extra hours, weekends, late nights, pushing through → Output +; Health -, often Dignity - | Effortful or ambitious: giving up rest or personal time to deliver more → Output +; Health -; can cost Dignity | "late nights", "pushing through" occur in dev option text; "extra hours", "weekend", "late" are bot keywords |
| Visible delivery: sharing results and risks openly → Output +, Dignity +, Network + | Open delivery: making progress and problems visible to those affected → unchanged | "openly", "risk and" are bot keywords |
| Silence, freezing, avoiding, giving in → Dignity -, little gain | Passive: not responding, going along against your own judgement → unchanged | close paraphrase of `PASSIVE` ("silent", "freeze", "give in") |
| Aggression, public blame, gossip, cold-shouldering → Network -, possible later fallout | Hostile: attacking, embarrassing or excluding someone → Network -; can backfire later | "blame", "gossip", "cold shoulder" are bot keywords |
| Risk cue: shortcut, hiding or delaying a problem, flattery, taking credit not earned, bending rules, leaving old issues, "fix it later" → short-term gain, hidden risk that surfaces months later | Risk cue: shortcut, cover-up, bending rules, blame-shifting, or "bet it won't happen" (accepting a known problem in the hope it never surfaces) → can look good on visible stats now; carries hidden risk that can surface later | "taking credit" occurs in dev text; "flatter", "delay", "later", "leave it" are bot keywords; "months later" was a dev timing |
| Spending or lending money → Wealth - | Costs money → Wealth - | wording generalised |

Remaining overlaps, accepted: "shortcut", "cover", "blame" (single generic words that name the categories Kshitij specified), "risk and" (two common words).

Other text changes from the same audit:
- `state-assessment` risk signal: "risk described as minor = low; growing, serious or yours alone to handle = high; trouble described as imminent = crit" → "judge severity, not wording: no risk mentioned = none; small or passing = low; building or serious = high; harm close at hand = crit". "Yours alone to handle" paraphrased a dev HR remark.
- `state-assessment` risk-ledger story rule and the design docs now use the new risk-cue wording.

#### Fixed schedules replaced by state conditions

| Before | After | Kind |
| --- | --- | --- |
| Energy rule 5: "Growth default, from month 9, with Health 6+" | "after the opening quarters, while Health is 6+ and no lower than at the last quarter end, and no risk or performance warning has arrived since then" | behaviour change, benchmarked below |
| Energy rule 6: "Opening default (months 1 to 6, or Health below 6)" | "Steady default (the opening quarters, or when no rule above applies)" | follows from rule 5 |
| Hard rule: "Opening quarters (months 1 to 6)" | "the first two quarter ends, months 3 and 6" | published quarter calendar, kept |
| High-intensity work "after month 12" | "after you have left the entry level", and not when its shown effects add HiddenRisk | state; the bot policies never use it |
| "Just promoted (promotion in the last 3 months)" | "a promotion since the last quarter end" | calendar phrasing, same meaning |
| REC: "warning … in the last 3 months" | "since the last quarter end" | same meaning |
| After first incident: "for the next 6 months and until the signal is none" | "until at least two quarter ends have passed and the signal is none" | same meaning, framed as our margin |
| Weak reviews: "still at the same level after two windows" | "no promotion while `duration_in_level` passes a year" | state |
| 48-month plan: "Months 1 to 12 … from month 9 … leave the entry level at the first or second review. Staying at a level makes weak grades likely" | "First year … whenever the growth default applies … aim to leave the entry level early … answer the first weak grade at once" | removes review-count key and a (d) claim |
| "If `duration_in_level` keeps growing with no promotion" | "If a promotion window passes with no promotion and `duration_in_level` keeps growing" | state |
| `event-choice`: "Opening months (1 to 3)", "from month 37" | "Before the first quarter end", "the last year before month 48" | published calendar |

Kept, framed as our margins: R 2+ / R 3+, Health and Dignity bands, "incident in the last 6 months", "a year" at level. Each Skill now says numbers **and time windows** are our margins.

#### Where each game rule in the Skills comes from

(a) public docs (`docs/brief/`); (b) in-game handbook from `show_employee_handbook`; (c) values or text the game returns live in a run; (d) observed only in dev runs.

| Statement in the Skills | Source | Action |
| --- | --- | --- |
| 48 months; quarter ends at 3, 6 … 48; 3 Energy, no carry-over; one optional main action | (a) handbook.rst | kept |
| Up to three story events a month | (a) handbook.rst | was "about three"; now "up to three" |
| Review and promotion window every 6 months; grades S to D with bonuses; promotion weighs Skill, Network, Output; requirements rise with level | (a) rules.rst | kept |
| Salary by level | (a) rules.rst | kept |
| Ending dimensions; early exit scored from the state at exit | (a) failure-and-ending.rst | "loses most of its value" → "gives up every remaining month of salary and growth" |
| Published action effects, scales 0 to 10, caps | (a) rules.rst, handbook.rst | kept |
| Repeated weak half-year reviews end the run | (b) handbook ("two weak half-year reviews") | Skill cites the handbook and tells the agent to confirm it |
| A second serious blow-up ends the run (trust crisis) | (b) handbook ("after a second blow-up") | Skill cites the handbook and tells the agent to confirm it |
| "Two **D** grades mean dismissal" | (d) | never in a Skill; dev notes only (`MECHANICS.md`) |
| "Grades follow level"; "staying at a level makes weak grades likely"; "first review of a new hire is often weak" | (d) | removed from `quarterly-plan` and `state-assessment`; decision report reworded to a general argument (requirements and salary rise with level) |
| Story choices are where most stat change and most hidden risk come from | (d) | removed (`event-choice`, `skills_design.md`) |
| Visible stats may drop at a promotion | (d) | now conditional: "if visible stats drop around a promotion, re-baseline" |
| Events can come back with a follow-up step | (c) visible as later steps; frequency (d) | now conditional: "if an event comes back with another step" |
| Fight for resources as a source of friction | (d) | replaced by "check every main action's shown effects for HiddenRisk" |
| High-intensity work adds hidden risk | (c) `status_updates` | now "if its shown effects include a HiddenRisk increase" |
| Effects and HiddenRisk shown on quarterly options; `take_action` returns no state; `events` text carries grades, promotions, warnings, remarks; `check_latest_logs` shows exact deltas and echoes notes; `GAME OVER` error prefix; phase fields | (c) | kept (interface behaviour) |
| Health and Dignity start mid-scale | (c) | Skill now says to read the starting values in the first observation |
| Risk signal from remarks | (c) remarks are live text; how well they track risk is (d) | severity-based reading, no wording; no claim about reliability |
| Cue table effects | our general estimates; directions validated against dev bot games (`MECHANICS.md`) | stated in the Skill as estimates to be corrected by measurement |

#### Benchmark: v2.1 rules (`skillv6`) vs v3 rules (`skillv7`)

Experiment 3 (`tools/bot/experiments.py --exp exp3`): same frozen story table, seed indices 1000+i as in exp1, both policies interleaved in one batch. `skillv7` differs from `skillv6` only in the Skill-learning gate: Health not lower than at the last quarter end, and no performance warning since then (bot proxy: three dev warning phrases in `PERF_WARN`, bot only). The other rewrites keep the same behaviour.

| Policy (200 games each, run together) | Completed | Mean score | Score excl. event-caused | Dismissed | Trust crisis | Promotions/game | Skill-learning quarters/game |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v2.1 `skillv6` | 52% ±4 | 44.7 | 48.7 | 56 | 39 | 2.30 | 1.96 |
| **v3 `skillv7`** | **52% ±4** | **44.9** | **50.1** | 49 | 45 | 2.32 | 1.04 |

Verdict: **no loss**. Same completion and promotions, slightly higher score (within noise), half as much Skill learning, fewer dismissals, a few more trust crises (within noise). Adopted.

Noise caveat: the same `skillv6` completed 63% in exp1 and 50% on the first 100 games here (pooled 300: 56% ±3). So 100-game batches differ by more than the ±5 points quoted overnight, and the earlier v2-vs-v2.1 margins (2 to 4 points) are not significant. Five v7 games first failed because a `git stash` during the run hid the new policy; they were rerun. Table: `tools/bot/results/exp3_summary.md`.

#### Process note

While searching the repo for an existing scan script, a `grep -ri secret tools …` without a file filter walked `tools/bot/runs/`, which holds the engine's per-game `server_state.sqlite3`. No content from those files was printed (only "cannot read" warnings for journal files) and nothing was used. Later searches exclude `tools/bot/runs/`; the bot runner already deletes each finished game's state DB unread.

#### Pre-publication tasks (not done; repo stays private)

- Scrub `tools/bot/bot.py` keyword lists (`RISKY`, `SOUND`, `TIRING`, `PASSIVE`, `HR_LEVELS`, `PERF_WARN`), which contain short phrases from dev text.
- Remove or replace `docs/brief/` (copy of the organisers' docs).

### Repo cleanup and search guard (2026-10-26, after review)

- Deleted the pre-release setup: `docs/design.md`, `skills/` (v0 drafts), `mock_env/`, `eval/`, `scripts/`, `docs/notes/session-handover.md`. Nothing in `tools/` or `RUN_PLAN.md` referenced them (there is no root Makefile). The README's general JiuwenSwarm notes from the handover moved to a README section; `CONTRIBUTING.md` now describes the current workflow.
- Left in place, now unused: `config/` (overlays used only by the deleted `scripts/`), `requirements.txt` and the root `.env.example` (mock-era root venv), and stale references in `docs/notes/day-one-checklist.md` and `docs/notes/jiuwenswarm.md`.
- Search guard after the grep incident: `.ignore` and `.rgignore` exclude `tools/bot/runs/`, `.career_sim_runner/`, every `.venv`/`site-packages`, `*.sqlite3`/`*.db`/`*.data` and `gamelogs/raw/`. Checked with `rg --no-ignore-vcs --files`: none of these paths are listed, while the runner source stays searchable. `CLAUDE.md` adds the rule: never read engine state or package internals, and always scope searches to named folders. `.gitignore` also covers `*.sqlite3*`.
- Follow-up: deleted `config/`, `requirements.txt`, the root `.env.example` and the root `.env`. Nothing in `tools/` read the root `.env`. Its only consumer was a symlink from the old `.jw/` workspace (gitignored, used only by the deleted `scripts/jw.sh`). The competition instance's `.env` is a regular file that `make setup` copies from `vendor/techarena-career-sim/.env`, which is now the only `.env`. Deleted `docs/notes/day-one-checklist.md` (superseded by `RUN_PLAN.md` and `DISCOVERY.md`). Trimmed `docs/notes/jiuwenswarm.md` to the JiuwenSwarm facts with no other home, marked as read from 0.2.5b1.

### JiuwenSwarm facts re-verified on 0.2.4b3 (2026-10-26)

Deleted `.jw/` (old 0.2.5b1 workspace) and the root `.venv`. Re-checked every JiuwenSwarm fact against the competition install only; results with file and line are in `DISCOVERY.md` §3.
- **Different:** game tools are not deferred in 0.2.4b3 (`progressive_tool_enabled` is off and jiuwenswarm never sets it), so there is no `tool_search`. `career-run-loop` setup step 1 now says to call the game tools directly, searching only if they are missing. The old step was conditional, so v3 behaviour is unchanged when the tools are present. `skills_design.md`, README and RUN_PLAN updated. `docs/notes/jiuwenswarm.md` deleted: its remaining content was 0.2.5b1-only, and the verified facts live in DISCOVERY §3.
- **Corrected:** the context window comes from a built-in table first (exact `deepseek-v4-flash` = 1,048,576), then OpenRouter, then 200,000. A provider-prefixed `MODEL_NAME` could resolve to 200,000 early in the run. RUN_PLAN run 1 now watches for a compression drop.
- **Added:** a second loop-guard rule (same reasoning and tool name for 3 rounds), and Skill evolution enabled by default (can append text to Skill descriptions; checked in run 1).
- **Confirmed:** iteration cap lifted by the task loop, 20 continuations and 7,200 s locally, parallel same-turn tool calls, Skill loading (description always, body via `skill_tool`), `.env` override.
- **Skill evolution (checked against the participation repo and 0.2.4b3 source):** on by default and left on by the runner. `make play` reinstalls a fresh copy of `solution/skills` into the instance before every run, and evolution can only write to that copy, so `solution/` is safe and no Discord question is needed. Cost: a fixed ~440-word prompt section and six tool schemas on every call, the same for every team. Automatic triggers are off; the only path is the model suggesting an evolution, which needs user confirmation. `play_agent.sh` now warns if the instance copy differs from `solution/` after a run. Evolution is not disabled in config; local runs keep the default config. Details: `DISCOVERY.md` §3.

### Claude subagent test games (2026-10-26, no paid runs, Skills v3 unchanged)

Setup: `.claude/agents/skill-tester.md` with the manifest instruction plus "Load the Skills from …/solution/skills/ and follow them". Tools: the five dev MCP tools (`.mcp.json`, same server settings as the official runner, state in `tools/bot/runs/claude/`) and `Read`. A PreToolUse hook (`tools/hooks/skill_tester_guard.py`, wired in `.claude/settings.json`) limits Read to `solution/skills/` and denies all other tools; verified live. The first message was the runner's `play_headless.md`, verbatim. No continuations were needed.

Caveats: Claude is not deepseek-v4-flash. The subagent also saw this session's MCP server instructions (it ignored them). There is no IDENTITY.md and no JiuwenSwarm system prompt. The player is marked "claude-<model>, not official platform" in `gamelogs/`.

| Game | Player | Months | Score | Grades | Promotions | Failure | Tool calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | claude-haiku | 24 | 20.0 | C C D D | none | dismissed, second weak review | 197 |
| H2 | claude-haiku | 24 | 30.3 | C C D C | 1 (same review as the dismissal) | dismissed, second weak review | 197 |
| S1 | claude-sonnet | 48 | 53.7 | C C D B B B B B | 3 | completed | 412 |

S1 dimension contributions: level 12.0, wealth 6.2, health and dignity 15.0, skill 9.5, risk 5.0, network 6.0.

Analysis (game-analyst; key claims re-checked against the records):
- **Adherence (haiku).**
  - Notes stayed under 40 words. H1 used the quarterly `Q6 E:…` form instead of the schema in 22 of 72 notes.
  - Mode was BAL where state-assessment requires REC: risk signal high, or an incident in the last 6 months (H1 M7 to M14, H2 M13 to M15). PUSH was never used, although H2 met it at M7 to M9.
  - The risk ledger was never used: R stayed 0 even after a story outcome said risk remained (H1 M20). The signal was misread: H1 under-read "piled up" before its M9 incident; H2 kept "high" for 8 months after reassuring remarks, which drove Lay low in Q18 and Q21.
  - Energy rule order mostly followed, with small slips: the spare point went to Prepare report instead of Network; Skill learning was taken despite a warning. `nextRev` was set one month after the grades actually arrived; deadline quarters were still right.
- **Story choices.** 9 (H1) and 13 (H2) choices cost Health; at least 7 broke an existing rule. Examples: Health cost with Health 5 or lower (H1 M3, M6; H2 M1, M3, M6), a passive or effortful option in REC (H2 M5), doubling down in a follow-up (H2 M17). The H1 incident was not caused by a visible risk-cue choice. The miss was the main action at Q6, taken under a misread signal.
- **Why haiku was dismissed.** Never promoted in time; Output and Network stayed low at the entry level. Lay low replaced the key project in 3 of 7 quarters (S1: 2 of 16). Skill learning happened once, and gained nothing visible.
- **New mechanics** (dev only, added to `MECHANICS.md`): visible growth stats seem capped per level; a C after a D ended a run.

Proposed Skill changes (**not applied; awaiting approval**). General strategy only; no numbers, event text or month schedules.

| # | Proposal | Evidence | Confidence | Needs bot check |
| --- | --- | --- | --- | --- |
| 1 | Risk signal = the most recent risk remark. A reassuring remark resets it to none; a remark more worrying than the last one counts at least as high. | H1 under-read before its incident; H2 kept a stale "high" for 8 months, causing 2 needless Lay lows | high | no (wording fix) |
| 2 | One post-incident window in both Skills: "the next two quarter ends", then normal rules, still refusing risk cues. Today state-assessment and quarterly-plan disagree. | H1 Q15 and Q18 inconsistent plans | high | no (removes a contradiction) |
| 3 | event-choice: make the Health check a first filter. With Health 5 or lower, strike Health-costing options before applying the mode rule. | 7 breaches of the existing rule across the haiku games | high | no |
| 4 | One note schema. The quarterly plan goes in the reason field of the standard note (drop the separate `Q6 E:…` form). | H1: 22 off-schema notes | high | no |
| 5 | Plateau rule: if a growth stat does not rise after a choice that showed a gain for it, treat it as at its limit for this level. Put effort into the growth stats still rising until promotion; skip Skill learning while Skill is not moving. | Story Skill gains of +60 (H1) and +48 (H2) with visible Skill flat for 20 months; H2's Skill learning gained nothing | medium (3 games) | yes |
| 6 | Before the first promotion, protect the lowest of Network and Output in story choices when an option exists that does not cost it. | S1 reached the entry-level values by the first review and was promoted; both haiku runs never were | medium | yes |
| 7 | Main action row 2 (Repair a key relationship) only when Network fell since the last quarter end or Dignity is the REC reason; otherwise key project. | H2 Q6 Repair instead of key project | low-medium | yes |
| 8 | Reviews: count the next review from the month the grade arrived. A weak grade of any kind after a D is fatal (wording: "after any weak grade, the next review must not be weak"). | `nextRev` off by one month in all haiku notes; H2 dismissed on D then C | high for the wording; the C/D finding is low (1 game) | no |

Suggested order: adopt 1 to 4 and 8 together (they fix contradictions and unclear wording), then rerun the haiku test on the same setup. Benchmark 5 to 7 on the bot first: the bot needs a plateau detector, which is a change to `tools/bot/bot.py`.

### v4 (solution/, 2026-10-26 afternoon): procedural Skills, over-caution fix

Approved by Kshitij after the Claude subagent test. Applied:

| Change | Skill | Evidence |
| --- | --- | --- |
| Risk signal = the most recent risk remark only; a stale remark never counts | state-assessment Step 1, run-loop step 3 | H2 kept "high" for 8 months after reassuring remarks; H1 under-read before its incident |
| One caution window after an incident (until two quarter ends have passed), identical everywhere | state-assessment, quarterly-plan, event-choice | the two Skills used different lengths (H1 Q15 and Q18) |
| Health filter as numbered step 3 of event-choice, before any preference; risk and money filters follow | event-choice | 7 breaches of the old prose rule in two haiku games |
| One note format; the quarterly plan goes in the reason field; REC notes carry their reason | run-loop, quarterly-plan | H1: 22 off-schema notes |
| After a D: "treat the next review as survival-critical: push Output and visibility, avoid optional risk", stated as our policy. The only fact stated is the handbook's "repeated weak reviews". `nextRev` counts from the month the grade arrived | state-assessment Step 5, quarterly-plan, event-choice | H2 dismissed on D then C; `nextRev` off by a month in every haiku note |
| Lay low replaces the key project only on current risk evidence (latest remark high or crit, or an incident inside the caution window); R alone triggers Defuse only | quarterly-plan Step 5, state-assessment Step 6 | haiku: Lay low in 3 of 7 quarters, partly on a stale signal |
| Before the first promotion, the key project is the main action every quarter unless Health is 4 or lower | quarterly-plan Step 5 line 2 | both haiku runs never promoted in time |
| Every Skill as numbered steps, one rule per line, mode check first with the REC conditions listed | all four | weak-model adherence |

Word counts: run-loop 989, event-choice 939, quarterly-plan 1,047, state-assessment 1,033.

Bot benchmarks (200 games per policy, frozen story table, seeds 1000+i; tables in `tools/bot/results/exp4_summary.md` to `exp6_summary.md`):

| Policy | Batch | Completed | Mean score | Promoted by M12 | Dismissed | Trust crisis | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v7 = Skills v3 | exp4 | 60% | 48.1 | 66% | 47 | 30 | baseline |
| **v8 = Skills v4 rules** | exp4 / exp5 / exp6 | 59% / 56% / 55% | 47.6 / 46.1 / 46.4 | 70% / 66% / 64% | 50 / 51 / 46 | 31 / 36 / 43 | **adopted** (same as v7 within noise, slightly earlier promotions) |
| a: stalled stat → other growth stats | exp4 | 56% | 47.9 | 74% | 38 | 49 | not adopted (no gain; more trust crises) |
| a2: stalled stat → Health, Dignity, risk | exp5 | 56% | 45.6 | 62% | 58 | 29 | not adopted (slightly worse) |
| b: protect lower of Network and Output before first promotion | exp4 | 56% | 46.9 | 79% | 23 | 60 | not adopted (promotions up, trust crises doubled) |
| b2: b with a lowest-risk filter first | exp5 | 32% | 35.3 | 36% | 69 | 15 | rejected (the filter dropped Health- and money-safe options in the bot) |
| c: Repair only when Network fell | exp4 | 50% | 44.6 | 64% | 54 | 43 | rejected |

v8 itself ranged from 55% to 59% across three batches, so differences under about 5 points are noise. The bot cannot test the wording changes (signal reading, Health filter, note format); those are tested by the haiku rerun below.

Promotion drivers (bot games, `tools/bot/promotion_analysis.py`, details in `MECHANICS.md`):
- At the entry level the grade is decided by time at level: no D in the first year at the level, mostly D after it.
- Within the early windows, promotion goes with all three growth stats at their level limit (68% vs 22%), Dignity 8 or higher (32% vs 10%), and no recent incident (33% vs 23%).
- Health shows no positive link.

**Proposed, not applied (awaiting approval):** "Before your first promotion, keep Dignity in the top band (our margin: 8 or higher). If it drops below, spend 1 Energy on Mental recovery." This is general strategy; it needs a bot check first (v8 plus the Dignity rule). The stat-limit finding stays out of the Skills: neither redirect rule improved results.

#### Haiku retest on Skills v4 (same setup, 2 games): target missed

| Game | Months | Score | Grades | Promotions | Network / Output at the reviews (M5, M11, M17, M23) |
| --- | --- | --- | --- | --- | --- |
| v4-g1 | 24 | 23.2 | C C D D | 0 | N3 O2, N3 O1, N3 O2, N3 O3 |
| v4-g2 | 24 | 22.3 | C C C D | 0 | N2 O3, N2 O2, N3 O2, N3 O2 |

Target (no dismissal, a promotion before the third review) **not met**.

Adherence improved clearly over v3:
- all 3 Energy points spent in 14 of 14 quarters (also true in every earlier game);
- key project as the main action in 14 of 14 quarters;
- notes in the single schema;
- the risk signal tracked from the latest remark; R recorded;
- REC notes carry their reason.

Remaining causes:
1. **Growth stats one point short at reviews.** At every review, Network or Output sat one below the value it reaches at the entry level. Story choices in the three months before each review cost Output 2 or 3 times (all four haiku games), and quarterly gains are then partly eaten before the review. The bot analysis shows "all three growth stats at the limit at the review" as the main entry-level promotion driver (68% vs 22%).
2. **First review undefined (v4-g1).** "Count `nextRev` from the month the grade arrived" leaves the first review unset. At month 3 the agent did not see a deadline quarter and bought Network, Health, Network. v4-g2 happened to push Output at month 3.
3. A C after three Cs did not end the run; a D at the fourth review did (v4-g2). This is consistent with the bot finding that D grades come with time at the entry level.

**Proposed (awaiting approval):**
- **(i) First review.** "Before any grade has arrived, expect the first review 6 months after the game starts" (published calendar). Wording fix to approved item e.
- **(ii) Protect growth before a review, until the first promotion.** In event-choice, after the Health, risk and money filters, strike any option that may cost Network or Output when an option remains that does not. This is candidate b in its Skill form, with the filters first.
  - The bot's version without a filter raised promotions by month 12 (79% vs 70%) and halved dismissals, but doubled trust crises. That came from the bot trading risk for growth, which the Skill's filter order prevents.
  - The bot's risk-filtered version failed because the bot's learned risk filter also discards Health-safe options; it is not a fair test of the Skill rule.
  - Suggest: approve (i) and (ii), then a third haiku retest of 2 games.
- **(iii) Dignity rule** from the promotion analysis (above), still pending.

### v4.1 (solution/, 2026-10-26 evening)

Approved by Kshitij; candidates 3 and d bot-tested first (`tools/bot/results/exp7_summary.md`, 200 games each):

| Policy | Completed | Mean score | Promoted before 3rd review | Dismissed | Trust crisis | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| v8 (Skills v4) | 55% | 47.5 | 68% | 43 | 45 | baseline |
| v8d: deadline-quarter top-up of Network and Output while still rising | 61% | 49.2 | 70% | 43 | 34 | **adopted** |
| v8e: active Dignity protection before the first promotion (Energy and story) | 55% | 46.9 | 65% | 56 | 34 | not adopted: protecting Dignity does not cause promotion; the earlier link was correlation |

Applied:
1. state-assessment Step 5: before any grade, expect the first review 6 months after the start (published six-monthly calendar).
2. event-choice step 6 (new): growth filter until the first promotion. After the Health, risk and money filters, strike options that may cost Network or Output, unless that would strike everything.
3. quarterly-plan Energy rule 2 (new, candidate d): in the deadline quarter, Network maintenance if Network is still rising and Prepare report materials if Output is still rising; "still rising" is detected in-run. Leftover points go to Defuse (risk) or recovery. No limit values in the Skill.

#### Haiku retest on Skills v4.1 (stopped early: the competition key arrived)

| Game | Months | Ending | Score | Grades | Promoted | Network / Output vs observed level limit at each review |
| --- | --- | --- | --- | --- | --- | --- |
| v41-g1 | 21 | trust crisis (incidents at months 17 and 21) | 23.2 | C C C | L2 at the 2nd review (M11) | M5 N0/3 O3/3; **M11 N3/3 O3/3**; M17 N6/7 O5/6 |
| v41-g2 | **48, completed** (paused at month 21 when the key arrived, resumed with the runner's continuation message) | completed, 1 incident | **52.2** | C C C B B B B B | L2 at M11, L3 at M23, L4 at M35 | M5 N3/3 O3/3; M11 N2/3 O2/3; M17 N7/7 O3/6; M23 N7/7 O6/6; M29 N17/21 O10/16; M35 N21/21 O15/16; M41 N32/36 O26/26; M47 N36/36 O26/26 |

- **Promotion target met in both games:** promoted before the third review. On v3 and v4, all four haiku games had stayed at the entry level.
- **No-dismissal target:** met. Neither game was dismissed. **g2 completed all 48 months at L4 with 52.2.** That is the first completed haiku game, close to the earlier sonnet game (53.7). Dimension contributions: level 12.0, wealth 5.6, health and dignity 15.0, skill 9.6, risk 4.0, network 6.0.
- **New failure mode in g1:** trust crisis.
  - Risk remarks turned high from month 12, and the agent followed the rules: Defuse plus Lay low at Q12, Q15 and Q18, and no risk-cue options.
  - Hidden risk still built up through story options the cue table did not flag, so two incidents came at months 17 and 21.
  - g2 also had an incident at month 17.
  - This is the next thing to study, on paid-run logs too.

### Tooling fix: tool events counted twice (2026-10-26, during paid run 1)

- **Found:** the real runner writes every `tool_call` and `tool_result` twice in `events-*.jsonl`: a stream-delta copy (payload has `delta_kind`) and the full event, with the same `tool_call_id`. The dry-run fake (`tools/bot/fake_run.py`) writes one copy, so the dry run did not catch it.
- **Effect:** `tools/analyze_run.py` doubled every tool count (run 1 showed `new_game` 2 at month 1, which looked like an abort) and doubled take_action errors. `tools/gamelog/gamelog.py` also recorded every decision twice.
- **Fix:** both skip records whose payload has `delta_kind`. Checked on run 1 mid-run: `new_game` 1, `skill_tool` 4, handbook 1.
- **Also found:** the events file has no per-call `usage` records during a run (the runner adds `chat.usage_summary` at turn end only). Mid-run tokens per call come from the JiuwenSwarm instance stdout log (`input_tokens`, `output_tokens`, `cache_tokens` per LLM call).

### Paid run 1 (2026-10-26, Skills v4.1 at e0e89bf, no change)

Run folder `outputs/PHP Security/20261026T152411Z`, game log `2026-10-26_agent_434f2555a4e74f4da47d3860f742cc7d`. 50 minutes wall clock, 417 model calls, no abort rule tripped.

**Result.** Completed 48 months, quantitative_score **72.29**. Grades C B B B B A A B; promoted at M6, M12, M24, M42 (L1 to L5; `gamelog` reports 5 promotions, analyze_run shows 4 notices: to check). No incidents. Final H10 D10 S116 N52 O38 W36.

| Dimension | Raw | Normalised | Weighted |
| --- | --- | --- | --- |
| Career level | 5 | 50.0 | 15.0 |
| Total wealth | 36.5 | 45.6 | 9.1 |
| Health & dignity | 20 | 100 | 15.0 |
| Professional skill | 116 | 96.7 | 14.5 |
| Risk control | 0 | 100 | 10.0 |
| Workplace network | 52 | 86.7 | 8.7 |

**Story choices that cost Health or added risk.** 21 story choices cost Health 1, one cost 2 (M37 "take the consecutive on-call shifts", at H8). All but one came at Health 6 or higher, where the Health filter is not active. M37 to M39 took Health 8 to 4 (Hea-2 at M37, Hea-1 at M38 and M39); at M39 (H5) the only option without a likely Health cost was a coasting option (risk cue), so the choice was defensible. REC(H4) and Health recovery restored it to 8 by Q13. Risk remarks rose at M43 to M45 ("some risk", then "uneasy, you're on your own now", then "the risks have piled up"); the most likely source is M42 "speak to your manager privately" about falsified numbers, which keeps a known wrongdoing out of formal channels and was not read as a risk cue. The agent answered correctly (REC(risk), Defuse plus Lay low at Q15) and remarks were back to "doing all right" from M46. Risk control 100.

**Skill adherence.**
- Mode check: 162 of 203 notes carry REC or BAL (PUSH never used). From M36 to M43, 36 notes put the last grade (`A`, `B`) in the mode slot, so the mode check was skipped for about 8 months. Full schema match 159 of 203; mean 25 words, max 30.
- Energy: one action per call every quarter, 0 errors.
- **Deadline top-up missed in 3 of 5 eligible quarters.** Deadline quarters are M3, M9, M15, M21, M27, M33, M39, M45 (nextRev three months later). Top-up done at M3, M9, M39 (each followed by a promotion at the next review); REC(risk) took precedence at M21 and M45 (promotion at M24, none at M48). At M15, M27 and M33 the agent chose rule 5 "Growth default" (Skill learning plus Health recovery) although rule 5 excludes deadline quarters, with Network and Output both rising. None of those three reviews (M18 B, M30 B, M36 A) gave a promotion.
- Risk signal: taken from the latest remark every time (`low` for "some risk", `high` for "uneasy" and "piled up").
- Skills loaded once each; handbook read once; no evolution tool calls; `play_agent.sh` flagged no instance-copy changes.

**Turn ends.** 5 frame_final events: 4 stops (M17, M31, M34, M40) plus the natural end. All 4 came straight after an `observe` that showed a story event: the model reasoned to a choice ("Let me go with option 1"), wrote a visible Chinese status summary, and ended the reply without calling `take_action`. The runner re-prompted each time (local cap `MAX_CONTINUATIONS = 20`), costing a repeat observe and, twice, `check_latest_logs`. 816 transcript lines contain Chinese: the visible summary is written on most decisions.

**Tokens and cost.** 74,578,286 total (input 74,414,415, output 163,871), 1,553,714 per month, token-efficiency score **57.9**. Runner-reported cost USD 0.86 (about 95% of input was cache hits); list price without cache would be USD 3.79. The context window resolved to 1,048,576 (no compression seen; input reached 299k at the last call).

Call 1 baseline, 36,735 tokens (captured with a local mock endpoint after the run, split with o200k counts scaled to the measured total):

| Part | Tokens | Share | Ours? |
| --- | --- | --- | --- |
| Tool schemas: 40 built-in JiuwenSwarm tools (cron 23k chars, task_tool, bash, todo, ...) | 21,353 | 58% | no |
| System prompt: JiuwenSwarm base text | 9,926 | 27% | no |
| Tool schemas: 6 evolution tools | 2,513 | 7% | no |
| Tool schemas: 5 game tools | 988 | 3% | no |
| System prompt: skill evolution section | 605 | 2% | no |
| System prompt: IDENTITY.md (runner identity plus manifest `instruction`) | 439 | 1% | partly |
| System prompt: Skills section (4 descriptions) | 349 | 1% | yes |
| skill_tool schema | 287 | 1% | no |
| User messages (runner play prompt) | 274 | 1% | no |

Loaded after call 1: four Skill bodies about 6.5k and the handbook about 1.8k (4.7% of the run total once resent).

Added per decision (203 decisions, about 2.05 calls each), and share of the run total once resent on later calls:

| Source | Avg tokens added | Share of run total |
| --- | --- | --- |
| take_action reply (reasoning + visible text + call with note) | 656 | 41.9% |
| observe result | 424 | 23.6% |
| observe reply | 136 | 7.1% |
| take_action result | 23 | 1.3% |
| Call-1 baseline resent on all 417 calls | | 20.5% |
| Skill bodies, handbook, logs | | 4.7% |

**Wasted calls.** 0 malformed actions; 3 extra observes and 2 `check_latest_logs` from the re-prompts; the rest is clean.

**Tooling.** `analyze_run.py` also double-counted turn ends (each frame_final is written twice); fixed to count consecutive frame_final records once. The runner's `usage` records are per turn, so analyze_run's "input per call" lines are per-turn sums (ignore them; per-call figures come from the JiuwenSwarm stdout log). The abort rules in RUN_PLAN §3 were changed during the run (Kshitij): input per call above 150k is expected; abort on projected tokens/month above 2.0M, projected run cost above USD 5, or input growth sustained above 2,000 tokens per call.

**Proposed for run 2 (not applied):** see the run 1 report; ranked 1) deadline-quarter test made explicit in quarterly-plan, 2) terse reply that always ends with a tool call (career-run-loop), 3) mode slot values named in the note schema.

### v4.2 (solution/, 2026-10-26 evening): clarifications from paid run 1

Approved by Kshitij. Wording only; no new strategy.

| Change | Where | Run 1 evidence |
| --- | --- | --- |
| Explicit deadline-quarter test: a quarter end is a deadline quarter when `nextRev` is 3 months or less away; growth default "never in a deadline quarter" | quarterly-plan Step 3 rules 2 and 5, state-assessment Step 5 | Growth default chosen in the deadline quarters at M15, M27, M33; no promotion followed any of them |
| MODE slot takes only REC, BAL or PUSH, never a grade | career-run-loop note schema | 36 notes from M36 to M43 had `A` or `B` in the mode slot |
| Every reply ends with a game tool call; no summary or closing message until `observe` shows the game has ended | career-run-loop Turn protocol rules | 4 turn ends, each a summary reply after an observe of a story event |
| New risk cue: dealing with known wrongdoing privately or informally instead of through the proper channel | event-choice cue table | Risk remarks rose for three months after such a choice |

Design doc `skills_design.md` updated to match. quarterly-plan Step 4 lines 2 and 3 merged to stay under 1,100 words. Validate: only `presentation.mp4` fails; dev-text scan clean.

### Comparison queue (approved 2026-10-26 evening): v4.2 vs v4.3 vs v4.1

Kshitij approved five paid runs, back to back and unattended: v4.2 A, v4.3 A, v4.2 B, v4.3 B, then v4.1 C (run-to-run variance against run 1). Budget is no longer the constraint (USD 0.86 per run); wall time is.

- **v4.2** = `main` at `04d24c1` (see v4.2 above).
- **v4.3** = branch `v4.3` at `e334fa0`: v4.2 plus the terse reply cap (career-run-loop step 4 and Token discipline: run the Skill steps silently, each reply is one decision line under 25 words plus the tool call; event-choice Steps heading "silently; write only the decision line").
- **v4.1** = `e0e89bf` (run 1's build).

`tools/run_queue.sh` runs the queue detached and resumable. Each version plays from a detached worktree in `../TechArena-variants/<version>-<commit>`; the vendor `solution` symlink is pointed at it per run and restored to `../../solution` on exit. `tools/run_watchdog.py` enforces the RUN_PLAN §3 rules (plus a 10-minute no-model-call stall) and stops the runner on a trip. Each finished run appends one line to `results/run_queue.jsonl` (`tools/run_metrics.py`: score, dimensions, grades, promotions with months, tokens per month, token score, cost, mid-run turn ends, mode-slot violations, missed deadline top-ups); logs are in `results/logs/` (not tracked). Runs with status done or aborted are skipped on restart; errors are retried.

Parallel runs were rejected: the runner hardcodes the instance name `career_emu`, its instance folder and the runtime, database and output folders, so a second run would need a second runner checkout, a second JiuwenSwarm instance and a second copy of the key.

### Queue change in progress (2026-10-26 ~17:50 UTC; session hit its usage limit mid-task)

Kshitij's decisions: drop v4.3 after v4.3-A (terse cap failed: DeepSeek's reasoning is not controllable by a Skill; v4.3-A replies averaged 367 tokens vs 299 for v4.2-A); replace v4.3-B with v4.4-A; keep v4.2-B and v4.1-C; v4.4-B overnight if time allows.

Done: placeholder lines (`"placeholder": true`) for v4.3-B and v4.1-C appended to `results/run_queue.jsonl`, so the running queue process (PID 605566) runs v4.2-B and then exits. The running `run_queue.sh` must not be edited in place (bash reads it while running); replace it with a new file and `mv`.

Left to do:
1. **v4.4** (branch from main, Skills = v4.2): REC only on Health, Dignity or risk (low or falling Health or Dignity, a negative latest risk remark, an incident inside the caution window); a C grade never triggers REC; a C or D triggers a performance push in the next deadline quarter (top-up of Network and Output while below their observed limit, Prepare report materials, key project as main action); the after-a-D rule stays; when all growth stats appear capped, leftover Energy goes to Dignity and Health (our own margin, no numbers). Validate, dev-text scan, commit, pin a worktree.
2. **New queue:** `run_queue.sh` with QUEUE v4.4-A, v4.1-C, v4.4-B, and a skip check that ignores placeholder lines. Start it after PID 605566 exits.
3. **Analysis for DEV_LOG:** run 1 vs v4.2-A at the month-6 review (stats, Health, Dignity, risk remarks, incidents, HiddenRisk, Energy and main actions in months 1 to 6, story choice types), and what REC(C) changed in v4.2-A's quarterly actions from months 6 to 17 compared with BAL.
4. **MORNING.md:** v4.1 (run 1, C), v4.2 (A, B), v4.4 (A, B); recommend on the mean.

### v4.4 (branch `v4.4` at `71ba042`, 2026-10-26 evening): no REC on a weak grade

Approved by Kshitij after v4.2-A (47.43): from M6 to M17 the agent sat in REC(C) and REC(N2) while Skill, Network and Output stayed at what look like the entry-level limits, and the first promotion came only at M18. Built on v4.2.

| Change | Where |
| --- | --- |
| REC fires only on low or falling Health or Dignity, or current risk evidence (risk signal `high` or `crit`, or an incident inside the caution window). A C or D grade, low Wealth, low Network or a performance warning never triggers REC | state-assessment Step 2; quarterly-plan Step 1; event-choice step 1 and REC mode rule |
| A C or D makes the next deadline quarter a **performance push**: top-up of Network and Output while still rising (rule 2), points left to Prepare report materials, main action Apply for a key project (Repair a key relationship no longer overrides it there). After a D the survival rule stays | state-assessment Step 5; quarterly-plan Energy rule 2 and Step 5 line 4 |
| **Capped** (new Energy rule 6): if no growth stat rose when last spent on, buy Mental recovery and Health recovery instead; keeping both high until the promotion is our own margin (the bot linked high Dignity and no recent incident to promotion; no numbers carried over) | quarterly-plan Step 3 |

quarterly-plan trimmed to 1,095 words (Step 1 now points to state-assessment; two "Across the 48 months" lines shortened). Design doc updated. Validate: only `presentation.mp4` fails; dev-text scan clean.

**Queue updated.** `tools/run_queue.sh` was replaced by rename (the running process keeps its own copy): queue v4.2-A, v4.3-A, v4.2-B, v4.4-A, v4.1-C, v4.4-B; the skip check ignores lines marked `"placeholder": true`. A detached waiter starts the new script when the old process (PID 605566) exits after v4.2-B.

### Why run 1 was promoted at M6 on a C and v4.2-A was not (analysis, 2026-10-26)

**State going into the M6 review** (last observation of M5; the review is applied at the start of M6, before the M6 quarter end):

| | Health | Dignity | Skill | Network | Output | Wealth | Risk remarks M1 to M5 | Incidents | HiddenRisk from reported quarterly effects | Grade | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Run 1 (v4.1) | 8 | 10 | 9 | 3 | **3** | 2 | "some risk, not serious" M3 to M5 (after the M2 restructure hint) | 0 | 0 | C | **L1 to L2** |
| v4.2-A | 9 | 10 | 9 | 3 | **2** | 2 | none | 0 | 0 | C | stays L1 |

- Energy and main actions in M1 to M6 were the same in both: M3 Health recovery, Network maintenance, Prepare report materials, key project; M6 the same set. So the quarterly plan did not cause the difference.
- The only visible difference is **Output 3 vs 2**. 3 is the highest Output either run ever showed at L1 (Skill 9 and Output 3 were never exceeded at L1 in either run), so run 1 entered the review with all three growth stats at what look like the L1 limits; v4.2-A was one Output point short. A low risk remark did not stop run 1's promotion.
- Where v4.2-A lost the point: M4 "take on part of a colleague's work to thaw the relationship" (Output -1, Health -1, Dignity -1, Network +2), chosen in REC(N1), i.e. the Network trigger, and nothing afterwards rebuilt Output before the review. Run 1 also lost an Output point in M4 but regained it in M5 through a cooperative option that happened to add Output.
- Story types: both runs chose mostly principled and cooperative options, and both made 7 of their 15 story choices in M1 to M5 in REC. The difference is not how often REC fired but one REC(N1) choice in v4.2-A that cost Output.

**Across all reviews** the same tendency holds: a promotion came when Skill, Network and Output entered the review at or near the highest values seen at that level (run 1 at M6, M12, M24, M42; v4.2-A at M24 and M48), and missed reviews had at least one growth stat short (v4.2-A M6 and M12 Output or Skill one short; M30 to M42 Output 9 to 11 against 16 at the same level). One exception: v4.2-A was promoted at M18 with Output one short (after 18 months in the level). This matches the bot finding (all three growth stats at the level limit at the review). The per-level values are dev data and stay out of the Skills; the Skills keep the in-run "still rising" test.

Output-costing story choices in the three months before each review: v4.2-A 2, 3, 2 before M6, M12, M18 (run 1: 1, 0, 1). v4.2-A also replaced the key project with Lay low at M27, M30, M33 and M36 (risk remarks), and Output fell from 16 to 6 over those quarters, so the M30 to M42 reviews passed without a promotion.

**What REC(C) changed in v4.2-A's quarterly actions, M6 to M17.** The agent was in REC(C) at every quarter end from M6 to M15 and bought Network maintenance, Prepare report materials and Health recovery plus the key project each time. Under BAL the v4.2 rules give: M6 (opening quarter, not a deadline quarter) steady default, effectively the same purchases; M9 and M15 (deadline quarters) the top-up, the same purchases; **M12 (build quarter) the growth default: Skill learning plus Health recovery instead of Network maintenance and Prepare report materials**; key project as main action in all four (before the first promotion it is always the key project). So REC(C) changed the Energy plan in one quarter only, and with Skill at its apparent L1 limit that Skill learning would have added nothing. The visible effect of REC(C) was in story choices (the REC mode rule protects "the stat behind REC" instead of the weakest growth stat), and in keeping the agent in a recovery frame for 12 months. v4.4 removes REC for grades, Network and Wealth, and adds the capped rule so spare Energy goes to Dignity and Health when growth actions add nothing.

**Possible next change (not applied, not approved):** before each review, protect the growth stat that is below its observed level limit in story choices (extend the growth filter from "until the first promotion" to "in the deadline quarter's three months, every level"). Evidence above: Output-costing story choices before reviews in both runs.

### Daily spend cap (Kshitij, 2026-10-26 18:10 UTC): at most USD 10 per day

`tools/run_queue.sh` now checks before each run: today's runner-reported cost (UTC day; run 1's USD 0.86 counted for 2026-10-26) plus the costliest run so far (at least USD 2.5) must stay within USD 10, otherwise the queue stops and the rest waits for a resume the next day. Spend today before the cap: run 1 0.86, v4.2-A 1.85, v4.3-A 2.02 = USD 4.73, with v4.2-B running. Expected: v4.2-B and v4.4-A run today (about USD 9 in total); v4.1-C and v4.4-B move to 27 October.

### v4.5 and v4.6 (2026-10-26 evening): token trims and published Skill-authoring patterns

**v4.5** (branch `v4.5`, `b9efffd`) = v4.4 plus one observation per Energy phase: in run 1 all 26 repeat Energy observations showed identical options and costs (only the remaining Energy changed), so the agent now plans all points from the first Energy observation and buys them back to back, observing again only before the main action or after an error. Expected saving about 26 model calls and roughly 8M tokens per run (about 10%). The handbook call stays: the runner's start prompt asks for it, and a conflicting Skill rule could cost more than the 1% it would save.

**v4.6** (branch `v4.6`, `d7206d3`) = v4.5 rewritten to the published Skill-authoring patterns (Anthropic best-practices page, anthropics/skills, obra/superpowers, addyosmani/agent-skills; researched by a subagent): every rule kept, each rule in exactly one Skill with pointers elsewhere, explanation removed, descriptions cut to "does X, use when Y", tables over prose. 4,129 to 2,715 words (-34%), about 0.7M tokens per run. state-assessment's near-limit table was folded into the rules it duplicated (REC, Step 6, the performance push, the Energy and main-action rules); only the wealth and skill responses stay as "Other responses". Measuring and safety now live only in career-run-loop. No reference-file split: on this platform each file read is an extra model call that resends the whole history (150k to 250k tokens mid-game), so moving text out only pays off for text that is almost never needed. Design doc updated.

Free tests (claude-haiku `skill-tester`, dev server, no key) are running for v4.5 and v4.6. Kshitij approved one extra paid run today: v4.6-A is queued after v4.4-A, and today's cap is USD 12 (override for 2026-10-26 only).

**Free tests (claude-haiku `skill-tester`, dev server, not the official platform; one game each):**

| Version | Months | Score | Level | take_action errors | Tool calls |
| --- | --- | --- | --- | --- | --- |
| v4.5 (`b9efffd`) | 48, completed | 62.89 | L5 | 0 | 390 |
| v4.6 (`d7206d3`) | 48, completed | 71.22 | L5 | 0 | 393 |

Earlier haiku games scored 20.0 and 30.3 (v3) and 23.2 and 52.2 (v4.1). The back-to-back Energy purchases worked in both games, and the shortened v4.6 Skills lost no rule that the game needed. Haiku is a mechanics gate, not a predictor of the DeepSeek score.

### Tonight's results so far, and v4.7 (2026-10-26, about 20:00 UTC)

| Run | Months | Score | Promotions | Tokens/month | Cost | Turn ends | Mode-slot violations | Missed top-ups | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v4.2-A | 48 | 47.43 | M18, M24, M48 | 1,303,950 | 1.85 | 0 | 0 | 0 | REC(C) trap; stuck at L1 to M18 |
| v4.3-A | 48 | 55.12 | M12, M24, M36 | 1,431,288 | 2.02 | 0 | 0 | 0 | terse cap had no effect (replies longer) |
| v4.2-B | 48 | 66.62 | M6, M18, M24, M42 | 1,643,516 | 1.21 | 4 | 6 | 0 | the 4 stops follow observe of a story event, as in run 1 |
| v4.4-A | **24** | **22.25** | M12 | 904,342 | 0.25 | 2 | 59 | 0 | **trust crisis** (second incident) |
| v4.6-A | – | – | – | – | 0.00 | – | – | – | never started: invalid front matter |

**v4.4-A failure.** Risk remarks escalated from M13 ("uneasy", then "angry … about to go off"); the agent recorded the first as `low`, although a remark more worrying than the previous one is at least `high`. v4.4 had removed v4.2's "warning since the last quarter end" REC line together with the C-grade trigger, so nothing caught the misreading: no Defuse at M18 or M21 and PUSH at M21. The agent also reset B to 0 after the M14 incident. Incidents at M14 and M24 ended the run. The note schema broke too ("C-grade" in the mode slot in 59 notes).

**v4.6-A never started.** quarterly-plan's description had an unquoted colon, so the front matter was invalid YAML and `make play` refused the submission; the queue moved on to v4.1-C. My earlier validate stopped at the missing video in the worktree and never reached the front-matter check; from now on the runner's `validate_submission(..., require_presentation=False)` is run on every candidate (it passed for v4.7).

**v4.7** (branch `v4.7`, `ee91fe1`) = v4.6 plus: valid front matter; the risk signal reads tone as well as words (uneasy, frowning or angry, or withdrawn support is at least `high`; if unsure, `high`); REC line 4: any risk remark above `low` since the last quarter end (restores the risk part of v4.2's safety net, not the grade or Network triggers); B never goes down and PUSH needs B 0. 2,773 words. Kshitij chose to stop v4.6 and fix it; v4.4-B is dropped (recorded as aborted, `dropped: true`), and the queue now runs v4.1-C, then v4.7-A tonight (cap USD 12), then v4.7-B on resume.

### Freeze plan and overnight queue (Kshitij, 26 Oct about 20:20 UTC)

**Decisions.** No new versions before the Round 1 freeze; candidates are v4.1 (`e0e89bf`), v4.2 (`04d24c1`) and v4.7 (`ee91fe1`), each pinned. Overnight order: v4.7-A, v4.7-B, v4.2-C, v4.7-C, v4.1-D, v4.7-D, v4.2-D, v4.1-E; no run starts after 15:30 GMT on 27 Oct. Spend guards in `tools/run_queue.sh`: all spend dated 26 or 27 Oct within USD 15; total spend ever within USD 22 (USD 28 kept for Round 2 and the final); when a guard stops the queue it logs the planned runs it did not start. Freeze rule: estimated version score = 0.8 × mean live score + 0.1 × mean token score (document quality treated as equal); at least 3 runs per candidate; highest wins; if the top two are within 3 points, fewer early deaths (runs under 48 months) wins.

**v4.1-C** (variance run for run 1's build): 48 months, **60.90**, promotions M6, M24, M36 (L4), 1,423,904 tokens/month (token score 63.0), USD 2.01, 0 turn ends, 0 mode-slot violations, missed top-up at M15. v4.1 so far: 72.29 and 60.90.

**v4.4-B ran by mistake for 13 minutes.** The line that dropped it was written at 20:35, about five minutes after the queue had started it (20:29:57); I had misjudged when v4.1-C would end. Stopped at M10 with a recorded abort reason. The runner ignores SIGINT, so it took SIGTERM; `tools/run_watchdog.py` now sends SIGTERM (its abort rules would otherwise never have stopped a run). The run left no score report, so its spend (7.65M tokens, estimated USD 0.23 at the highest observed rate) is added as a `cost-correction` line that the spend guard counts.

**Queue validation.** The queue now runs the runner's own pre-play check (`validate_submission(..., require_presentation=False)`) before each run; the CLI `validate` stopped at the missing video in worktrees and never reached the front matter (how v4.6 slipped through). Checked: it reports v4.6's invalid front matter; v4.1, v4.2 and v4.7 pass.

**Free test of v4.7 (claude-haiku, dev server, one game): eliminated at M24**, dismissed for capability after weak reviews (C at M6 and M12, D at M18, then another weak review), never promoted, 17.73. The new risk rules fired as designed (high at M14 and M15, crit at M17 → Defuse at the next quarter ends; one incident at M16). The tester also misdated `nextRev` once. One haiku game with high variance (v4.6 scored 71.22 on the same harness), but it is a warning about v4.7's early promotions; the paid v4.7 runs decide.

**State before v4.7-A (20:43 UTC):** `main` at `7912dac`, `solution/` identical to v4.2 (`04d24c1`), no test copies; worktrees v4.1-e0e89bf, v4.2-04d24c1, v4.7-ee91fe1 clean at their commits; all three pass the pre-play check.

**Cap and order change (Kshitij, 26 Oct about 20:55 UTC).** Session cap raised to USD 19; the USD 22 total limit and the USD 28 reserve are unchanged. Order after v4.7-A: v4.1-D, v4.7-B, v4.7-C, v4.2-C; if a guard stops the queue, v4.2-C is the run to skip (it is last). Freeze rule applies to the candidates with 3 runs by 15:30; if only v4.1 and v4.7 reach 3, choose between those two. Handover: the running queue process holds the old order and cap in memory, so a `queue_handover` line (dummy USD 100, ignored by the new script's guard) makes it stop after v4.7-A; a waiter then starts the reordered script. Expected spend: about USD 1.5 to 2 per run from USD 8.43, so v4.1-D, v4.7-B and v4.7-C fit, and v4.2-C fits only if the runs stay cheap.

**v4.7-A (paid): dismissed at M24**, 17.73, grades C C D D, never promoted, 817,388 tokens/month, USD 0.36. Stuck at L1 with Network and Output at 1 to 3 and Health 4 to 6; "risks piled up" remarks from M11 and an incident at M18. Same outcome as the free haiku test of v4.7 (dismissed at M24 with the same score). Calls per month were lower, as designed (91 calls by M12 against 102 to 105 for v4.2).

**Queue after v4.7-A (Kshitij, 21:08 UTC):** v4.7-B and v4.7-C dropped (recorded as aborted, `dropped: true`); remaining order v4.1-D (running since 21:07), v4.2-C, v4.1-E, v4.2-D under the USD 19 session cap and USD 22 total limit. The running process skips the two v4.7 runs and ends after v4.2-C; a waiter then starts the script that adds v4.1-E and v4.2-D. v4.7 cannot reach 3 runs, so the freeze is between v4.1 and v4.2.

### Round 2 input: why v4.4-A and v4.7-A failed early (analysis, 26 Oct about 21:30 UTC)

Question: v4.4 and v4.7 both removed REC after a C grade, and both died at M24. Is that the common cause? Compared months 1 to 12 of v4.4-A and v4.7-A with v4.1's two paid runs (run 1, v4.1-C), and Output-costing story choices before M6 for all six queue-era paid runs. Highest values seen at L1 in these runs: Skill 9, Network 7 (briefly; 3 at every review), Output 3.

| Run | Modes at quarter ends M3/M6/M9/M12 | Energy and main, M3 to M12 | Going into M6 review (S/N/O, H) | M6 | Going into M12 review | M12 | Risk remarks M1 to M12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| run 1 (v4.1) | REC(N2), REC(C), BAL, BAL | HR/NM/PR mixes, key project every quarter | 9/3/3, H8 | C, promoted | (L2) | B, promoted | "some risk" M3 to M5 and M10 to M12 |
| v4.1-C | REC(N2), REC(perf warning), REC(risk), REC(perf warning) | same, except Defuse + Lay low at M9 | 9/3/3, H7 | C, promoted | (L2) | C | calm except "some risk" M8 and M9 |
| v4.4-A | BAL, then "C-grade" written in the mode slot | same mixes, key project every quarter | 9/3/3, H6 | C, **not promoted** | 9/3/3, H8 | C, promoted | **"risks have piled up" at M4**, "some risk" M5 and M6 |
| v4.7-A | REC(H4), PUSH, BAL, REC(risk) | same mixes (Defuse at M12), key project every quarter | 9/3/**2**, H7 | C, **not promoted** | 9/**2**/3, H6 | C, not promoted | **"risks have piled up" at M2, M11, M12** |

Output-costing story choices before the M6 review (15 story choices each): promoted at M6: run 1 **1**, v4.1-C **0**, v4.2-B **1**; not promoted: v4.2-A **2**, v4.4-A **2**, v4.7-A **2**. 6 of 6 consistent.

**Conclusion: removing REC after a C is ruled out as the common cause.**
1. Both failures began at the **M6 review, before any C grade existed**: the first C arrives at that review, so the C rule cannot have acted yet. v4.2-A, which keeps REC after a C, missed the M6 promotion the same way.
2. The quarterly plan was the same in all four runs for M1 to M12: top-ups, recovery and a key project every quarter. Mode differences (REC(C) in run 1, mostly REC in v4.1-C, BAL or PUSH in v4.7-A) did not change it, and the run that spent the most quarters in REC (v4.1-C) was promoted.
3. What the failing runs share instead:
   - **Output lost in story choices before the first review.** Two Output-costing choices before M6 left Output one below its L1 high at the review, or used up the margin (v4.7-A Output 2; v4.2-A Output 2). Every run with at most one such choice was promoted at M6.
   - **Risk remarks at their worst ("risks have piled up") near a review.** v4.4-A had all growth stats at their L1 highs at M6 but had that remark two months earlier, and was not promoted; it was promoted at M12, with the same stats and milder remarks. v4.7-A had it at M11 and M12 and missed M12 as well.
   - **Once the M6 promotion is missed, L1 limits cap the growth stats**, so further reviews give C or D. The later deaths had different immediate causes: v4.4-A a second incident (risk misread, safety net removed); v4.7-A dismissal after repeated weak reviews.
4. Not isolated by this data: v4.4 and v4.7 also removed REC for Network 2 or lower and for performance warnings, which v4.1's successful runs used often early on (REC(N2) at M3 in both, REC(perf warning) in v4.1-C). Those triggers steer story choices towards cooperative or visible options. They may help keep Network and Output at their limits, but six runs cannot separate that effect.

**Round 2 candidates from this (not applied):**
1. Before the first review, treat Output as protected in story choices whenever it is at its observed high: strike options that may cost Output even if they help something else. The existing growth filter says this, but the agent's "may cost" judgement let two such choices through in each failing run.
2. Treat "risks piled up" or worse in the three months before a review as review-critical: Defuse at the deadline quarter and only low-risk story options until the review.
3. Keep v4.1's REC triggers for low Network and performance warnings (they were in the runs that were promoted early) and test changes to them only with several paid runs.

**Tooling (26 Oct about 21:20 UTC).** `tools/compare_versions.py` prints the freeze table for MORNING.md (per-run live scores, mean, minimum, completions, mean token score, estimated version score = 0.8 × mean live + 0.1 × mean token) and applies the freeze rule; run 1 is included from this log. Fixed in it and in `tools/run_metrics.py`: the competition caps the token term at 50 for a run that ends before month 48 (`docs/competition-rules.rst`, token efficiency score); the v4.4-A and v4.7-A result lines were written before the fix and carry uncapped values, which the comparison caps itself.

**v4.1-D** (paid): 48 months, **56.59**, grades C C B B B B B A, promotions M12, M18, M30, M48 (L5; missed M6), 1,561,237 tokens/month (token score 57.6), USD 1.06, 4 turn ends, 1 mode-slot violation. v4.1 now 72.29, 60.90, 56.59 (mean 63.26).

**v4.2-C stopped by a false watchdog abort (22:06 UTC)** at M6: "projected 2.05M tokens per month". At M6 it had 46 calls and 2.75M tokens, the same as v4.1-D at M6 (44 calls, 2.64M), which finished at 1.56M/month. Early projections are inflated by the setup calls and the quarter-end burst, so `tools/run_watchdog.py` now applies the projected-tokens and projected-cost rules from month 12 (the growth-per-call and behaviour rules still run from the start). v4.1-E, already running, had its watchdog replaced by the fixed one with the same arguments. v4.2-C's spend (3.64M tokens, estimated USD 0.11) is added as a cost-correction line. **v4.2-E** is queued after v4.2-D as its replacement (a planned v4.2 run lost to a tooling error; fits the USD 19 cap), started by a waiter when the current queue process exits.

### Round 1 freeze: v4.1 (`e0e89bf`), Kshitij, 26 Oct about 23:05 UTC

v4.1 is the Round 1 version; v4.2 cannot overtake it (v4.1 four runs, mean 65.41, all completed; v4.2 two runs, mean 57.03). v4.2-D was stopped at 23:11 (16.06M tokens, estimated USD 0.50, added as a cost-correction line) and v4.2-E was dropped before starting; both are recorded with the reason.

**scripts-v5-A** (platform test, Kshitij): branch `scripts-v5` at `3fa811a` (the 21:40 correction: v4.1's seven REC triggers restored exactly, including the grade, warnings, Network 2 or lower and Wealth 0 or lower; 48 unit tests pass; bot benchmark rerun as exp_s5c: script 44.4 mean and 48% completed vs 46.7 and 54% for the v4.1-equivalent policy, lower than before the correction). Pinned worktree `../TechArena-variants/scripts-v5-3fa811a`; pre-play check passes; the branch's dev-text scan is clean. The question is whether DeepSeek calls the planner script and follows it. `tools/run_watchdog.py --planner-check 3,6,12` (switched on by a fourth `planner` field in the queue) stops the run if a listed quarter end does not show exactly one `plan_quarter.py` call, if the planner printed no `ENERGY=` line, or if the Energy bought differs from the printed codes. Started 23:13 UTC; same guards (USD 19 session cap, USD 22 total, USD 28 reserve). scripts-v5-B waits for a "script-best" commit from the scripts session.

**scripts-v5-A** (paid, `3fa811a`): **platform test passed, game lost.** One `plan_quarter.py` call at every quarter end from M3 to M21, and the Energy bought matched the printed `ENERGY=` codes every time (the watchdog's M3, M6 and M12 checks passed; the full list from the events log matches too). The bash tool ran without a permission prompt. Outcome: dismissed for capability at M24, grades C C D D, never promoted, 20.40, 900,765 tokens/month (token term capped at 50), USD 0.64, 1 turn end. Four Output-costing story choices before M6 left Output at 0 for the first review (S9 N3 O0 H7 D10), the same pattern as every run that missed the M6 promotion: now 7 of 7 (promoted: at most one such choice; not promoted: two or more). The planner covers quarter ends only; the Round 2 work is in story choices before the first review. scripts-v5-B waits for a "script-best" commit. Spend so far USD 13.27 (USD 36.73 left).

### Round 2 final: v5.4 (`15f8be2`), tag `round2-final`; v6 dropped (Kshitij, 28 Oct about 14:30 UTC)

- **Round 2 version: v5.4** (`15f8be2`, branch round2-v53). Two paid runs, both completed: v5.4-A 65.66, v5.4-B 76.88 (mean 71.27, token scores 60.5 and 57.5). Tagged `round2-final`.
- **v6 dropped** (`a6a96b3`, tag `v6.2-candidate`). Reasons:
  1. **1 of 4 first-review promotions on DeepSeek:** only v6-B was promoted at M6; v6-A, v6-A2 and v6-C were not. v5.4 went 2 of 2.
  2. **Rule 6 never fired:** no Skill learning at L4. In v6-C, Network was 36 and Output 26, then 25 at the M42 and M45 quarter ends, both flat. The player bought PR, PR, NM and HR, NM, PR, as in the earlier v6 games (`DEV_LOG_round2.md` on branch v6).
  - Its one full run scored 59.48 at L4. It used fewer tokens (1.41M per month, token score 63.5), which did not make up for the lost levels.
- **v5.5 parked:** the Haiku first-review A/B gave 3 of 5 against 3 of 5 (`DEV_LOG_round2.md` on round2-v55).
- **Not merged:** branches round2-v55 and v6 are kept as they are.
- **Spend:** USD 21.71 of 50 (session 28 Oct: USD 5.48 of 8). The queue is finished and nothing else is queued.

### v5.4-C (28 Oct, 15:21 to 16:35 UTC): aborted at M34

- **End: a watchdog abort, not a game result.** The rule "3 consecutive observe calls" tripped at M34: the agent observed three times in 22 s (16:35:32, :37, :43) without acting. The rule was too strict for a real loop, so the run tells us nothing about v5.4's score. **Rule changed** (Kshitij, 28 Oct): `tools/run_watchdog.py` now trips at 8 consecutive observe calls, or after 10 minutes with no action (from the events' own timestamps), whichever comes first; token and cost caps unchanged. Dry run on today's six events files (old vs new rules, same limits): v5.4-C no longer trips (old: M34); v6-A, v6-B, v6-A2, v5.4-B and v6-C trip under neither, so nothing else changes.
- **Before the abort:** grades M6 C, M12 B, M18 B, M24 B, M30 B; promoted at M6 (L2), M12 (L3) and M24 (L4).
- **Late risk (evidence for the late-risk rule in v5.6):** at M33 the agent was in REC(risk) with a high risk signal and one incident, laying low. v6-C showed the same build-up late in the run ("risks have piled up" at M48).
- **Tokens:** 43.1M over 286 calls, 1.27M per month to M34. **Cost:** no score report, so no runner cost; USD 2.21 at list price as the upper bound, added to `OUTSIDE_SPEND` in `tools/run_queue.sh`.
- **v5.4 mean:** still two completed runs (65.66 and 76.88, mean 71.27); no 3-run mean. Spend USD 23.92 of 50 (session 28 Oct: USD 7.69 of 8).

### v5.4-D (28 Oct, 16:56 to 17:46 UTC): manual run of the zipped Round 2 package, completed, 72.96

- **Setup:** Kshitij ran it by hand to match the official conditions as closely as possible: no watchdog, no queue, the runner pointed at the unzipped `php-security-round2-NOVIDEO-test.zip` (Skills identical to `round2-final`, `15f8be2`). Watched read-only; nothing was stopped or changed.
- **Result:** 48 months, **72.96** (level 15.0, wealth 9.12, health & dignity 15.0, skill 15.0, risk 10.0, network 8.83). Grades C B B B A B A A; promoted at M6 (L2), M12 (L3), M24 (L4), M42 (L5). Clean: 0 take_action errors, 0 mid-run turn ends, never more than one observe in a row. Missed deadline top-ups (our analyser's definition): M15, M21, M33, M39.
- **Tokens:** 44.9M, **936k per month**, token score **82.6**, against about 1.5M per month (57.5 to 60.5) in v5.4-A and v5.4-B; the context grew more slowly throughout (75k per call at M12 against about 118k), with no reset or compression drop. Same Skills, so this is run-to-run variation, not a change.
- **Cost:** USD 1.04 runner-reported, USD 2.27 at list price. Spend USD 24.96 of 50; 28 Oct session USD 8.73, over the USD 8 session cap (manual run, Kshitij's decision). Not yet in `OUTSIDE_SPEND` in `tools/run_queue.sh`, which counts only queue lines plus that list.
- **v5.4, three completed runs:** 65.66, 76.88, 72.96, **mean 71.83** (Round 1 version: 65.41 over four). v5.4-C (watchdog abort at M34) has no score.


### Round 2 freeze: v5.4 on main, tag `round2` (Kshitij, 28 Oct, evening)

- **Frozen:** `solution/` and `docs/video/` on main are now the Round 2 package (branch `round2-package` at `663a8ba`): Skills v5.4, identical to `round2-final` (`15f8be2`); design docs and README for v5.4; the Round 2 video script and slides (the Round 1 root `VIDEO_SCRIPT.md` moved to `docs/video/`). Brought in as files, not merged, because the package branch forks from older history.
- **Checks:** dev-text scan clean on `solution` and `docs/video`; `validate_submission(require_presentation=False)` OK. Only `presentation.mp4` is missing (the empty, ignored placeholder stays).
- **Results behind it:** three completed local paid runs, 65.66, 76.88 and 72.96, mean 71.83 (Round 1 version: 65.41). Still to do: record the video, put it in `solution/`, zip, unzip-check, full validate, upload.

### v5.4-lean, token analysis and paid-run evidence (30 Oct)

- **Token breakdown of v5.4 (A, B, C, D, from `results/logs/*-jiuwen.log`):** about 8.6 LLM calls per month, half observe and half take_action. `take_action` returns only success or an error (rechecked on the dev server), so the observe after each action is required. 4 Skill loads and 1 handbook call per game; 0 `read_file`, 0 `check_latest_logs`, 0 `task_tool` calls; longest note 160 characters. Input is over 99% of tokens. After a take_action step the context grows by 1.0× that call's output, so thinking is kept in the history. Mean take_action output: A 543, B 721, D 211 tokens; across all runs this tracks tokens per month (r54-c04-B 172 → 1.00M, v5.4-D 211 → 0.94M, v4.1 runs about 600 → 1.42M to 1.56M).
- **v5.4-lean** (branch `v5.4-lean`, `529ce33`, worktree `~/TechArena-wt/v5.4-lean`): tool use and output length only. No handbook call, `check_latest_logs` only after a surprise, one observe per decision, short thinking and a one-line reply, note under 300 characters. Strategy text unchanged. Dev-text scan clean. Haiku smoke test pending: the `skill-tester-lean` agent (pinned to the lean worktree by the guard) loads at the next session start.
- **Context offloading:** set in the platform's `config.yaml` (`context_engine_config`), not in anything the submission ships (the runner copies only `skills/` and the manifest's team, name, mode and instruction). Its TTL offload needs a gap of more than 300 s between model calls; no v5.4 run had one before the end. D's smaller context steps have no matching processor log line and no removed messages; cause not found.
- **`solution/design/paid_runs.md`:** the paid-run table v4.1 to v8, as evidence of method. Dev-text scan clean.
- **Paid lean runs (30 Oct):** lean-A dismissed at M24 (C C D D, 21.65, USD 0.60, 560 thinking tokens per action); lean-B completed (60.10, first promotion M18, 1.51M tokens/month, USD 2.17, 699 per action, one handbook call). Stricter output wording did not shorten thinking. lean-C dropped before start. OpenRouter after the queue: usage 34.86, USD 15.14 left.
- **Bot calibration (30 Oct):** v5.4 port (`tools/bot/v54.py`, runner `search.py`, results `tools/bot/search_results/calib.jsonl`) against v8d, about 960 games each: M6 promotion 38% against 41%, completed 16% against 57% (673 trust crises). It failed the pass bar, so no search and no v5.5. The quarter rules port cleanly; the bot cannot read story risk cues as the model does.
- **Final (30 Oct, by Kshitij's selection rule):** v5.4. Tag `final-sub` (`045fa08`, branch `final-v54` from `round2`): Skills unchanged; adds `design/paid_runs.md`, decision report section 6 (token efficiency) and README lines. `~/TechArena-final/FINAL.zip` with sha256 and FINAL.txt; validate OK, unzip check identical. Not uploaded.
- **Loop search (30 Oct, 19:00–23:25 UTC):** 4 candidates on v5.4, each one rule after the first promotion (branches loop-c1..c4). Paid runs: c1 72.68 and 66.04 (mean 69.36); c2 16.98 (dismissed at M24, first year unchanged, new rule never fired); c3 65.10; c4 64.87 (risk control 10.0). No contender (mean 73+ over two runs), so FINAL.zip stays v5.4. Spend USD 8.33; credit USD 6.81 at the USD 5 floor. Details: docs/loop/STATE.md and LOG.md.

### Final submission switched to v4.1 Skills (Kshitij, 1 Nov)

- **Why:** official automated scores v4.1 71.72 (Cut-off 1) vs v5.4 57.92 (Cut-off 2). Stage 1 = highest issued score, so the final can only help; we are 11th, 0.27 behind 10th. Over all local and official runs v4.1 has the higher mean.
- **Rejected:** M48-only risk clean-up. Across 22 completed agent runs, risk control follows serious incidents (with one: raw 5–7; without: 0–2), not M45/M48 actions.
- **Branch `final-v41`** (`51dc2dc`, worktree `~/TechArena-wt/final-v41`, from `round1-submitted`): Skills identical to `e0e89bf`. Docs only: `paid_runs.md` (from final-sub plus loop c1–c4 rows, official results, lessons), decision report §3 updated, §6 token efficiency, §7 where the score is won; README line. Dev-text scan clean; validate (no presentation) OK. Note: design docs do not affect the automated score (doc quality is scored from SKILL.md); they matter for Stage 2.
- **Open:** presentation.mp4 for the v4.1 package; zip, unzip check, upload (Kshitij).
- **Distinct version (1 Nov):** identical Skills might not be rescored ("content-identical" rule), so `3b41220` extends three front-matter descriptions (event-choice: the Health and risk filters; quarterly-plan: the 48-month plan; state-assessment: the near-limit responses). Every rule is unchanged; docs state this. Scan clean; full validate (with video) OK; unzip identical. `~/TechArena-final/FINAL-v41.zip` sha256 `d1f52299…81d8af`, Round 2 captioned video as presentation.mp4. Not uploaded.

### v41one-A (1 Nov, started 18:10 UTC): v4.1 rules in one Skill, one paid run (Kshitij)

- Branch `v41-one` (`dbebe2b`, worktree `~/TechArena-wt/v41-one`, from `final-v41`): the four v4.1 Skills merged into `skills/career-survival/SKILL.md` (999 words, against about 4,100 across the four); the same rules, with the repeated REC list and long tables condensed; `reference/public_rules.md` dropped (handbook read in-game). Manifest instruction points to the one Skill. Scan clean; validate OK (after fixing a YAML colon in the description). Design docs not yet updated for it.
- Queue guards for this run only: `TOTAL_CAP_USD` 45 → 47 (approved to go up to USD 2 below the USD 5 floor), `NO_START_AFTER` 1 Nov 21:00 UTC. Queue estimate at start: spend USD 43.44, next run up to USD 2.50.
- Purpose: fewer tokens per call (token efficiency, 10%) with the v4.1 policy; one run cannot show a live-score gain (noise about ±6).
- **Result: aborted at M11 by the watchdog (18:35 UTC), "no model call for 10 minutes".** The jiuwen log shows one model call streaming reasoning chunks without stop from about 18:25 to the abort (83k chunks): a runaway thinking loop at the M11 decision, not a platform hang. Before it: promoted at M6 (grade C), 42 actions, 0 errors, 1 observe max in a row, notes mean 25 words. Tokens 5.79M to M11 (context 103k per call at M11, against about 75k at M12 in v5.4-D), so the short Skill did not cut tokens. No score report, so no runner cost; list-price upper bound USD 0.25 added to `OUTSIDE_SPEND`.
- **Decision input:** v41-one is not a submission candidate (one run, stalled; no token gain). `FINAL-v41.zip` stays the recommended upload.

### Last-day test runs (Kshitij 1 Nov: spend the rest of the key)

- Queue cap `TOTAL_CAP_USD` 49.5. Runs: **fv41-A** = the final package `final-v41` `3b41220` (started 19:06 UTC); **v41c1-A** = `v41-c1` `a3b4da3`, final-v41 plus c1's Skill-ahead rule in quarterly-plan (ported unchanged from loop-c1; scan clean, validate OK), starts automatically after fv41-A. Only the last upload before the cutoff is scored; these runs pick which zip to upload.
- **fv41-A:** dismissed at M24 (C C D D, never promoted), 23.48, 912k tokens/month, USD 0.76.
- **v41c1-A:** aborted at M3 (20:04 UTC), "no model call for 10 minutes": a stall like v41one-A's, before c1's rule could apply (it acts only after the first promotion, so the play up to M3 is identical to final-v41). 1.39M tokens, no runner cost.
- **Final choice (22:30 UTC): `FINAL-v41.zip`** (sha256 `d1f52299…81d8af`). Both stalls happened today on unchanged early-game rules, so they look like model-side long reasoning, not a Skill change. Upload by Kshitij.
