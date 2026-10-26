# DEV_LOG_scripts: scripts-v5 (quarterly plan computed by a script)

Branch `scripts-v5`, worktree `~/TechArena-wt/scripts-v5`, from v4.1 (`e0e89bf`). Parallel session, 26 Oct 2026 evening. No paid calls; queue, `career_emu` instance, `results/` and main untouched.

## 1. Feasibility (jiuwenswarm 0.2.4b3 source, competition install)

Paths relative to `vendor/techarena-career-sim/.venv/lib/python3.14/site-packages/` unless they start with `career_sim_runner/`.

| Question | Finding | Source |
| --- | --- | --- |
| Does the single agent have a shell tool? | **Yes: `bash`.** The adapter adds `SysOperationRail` for every profile unless an instance override sets `enable_filesystem_rail: false` (the runner sets none). The rail registers `read_file`, `write_file`, `edit_file`, `glob`, `list_dir`, `grep` and **`bash`** (`code` only with `with_code_tool=True`, which the adapter does not pass). The ACP block list that removes `bash` applies only to the ACP channel. | `jiuwenswarm/server/runtime/agent_adapter/interface_deep.py:1936-1938, 3884-3893, 4727-4730, 429-437`; `openjiuwen/harness/rails/sys_operation_rail.py:35-93` |
| Permission prompts? | `permissions.enabled: false` in the default config, so the `bash: ask` rule is not applied. | `jiuwenswarm/resources/config.yaml:809-817` |
| Invocation | `bash` with `command` (string), optional `workdir`, `timeout` (default 300 s), `run_in_background`, `max_output_chars`, `shell_type`. Runs through the local `SysOperation` shell (no sandbox section in the default config, so `create_local_sysop_card()`). | `openjiuwen/harness/tools/shell/bash/_tool.py:100-145, 163-255`; `interface_deep.py:3693-3711` |
| Working directory | `workdir` if given, else the runtime cwd seeded per request: the request cwd, else `project_dir`, else the agent workspace (`<instance>/agent/workspace`). Not guaranteed, so the Skill uses an absolute path. | `_tool.py:174-178`; `interface_deep.py:6145-6164, 5326-5329`; `jiuwenswarm/common/utils.py:1430-1440` |
| Return value | stdout and stderr merged; on a non-zero exit, `Exit code N` plus output as an error; output over 20,000 chars is persisted to a file with a preview. A one-line print comes back as is. | `openjiuwen/harness/tools/shell/bash/_output.py:158-191`; `_tool.py:229-252` |
| Python | The JiuwenSwarm process is started with `uv run jiuwenswarm-start` (`Makefile:29-30`), so `python3` resolves to the project venv first: Python 3.14.8 here. The script needs only 3.8+ and `sys`. | `vendor/techarena-career-sim/Makefile:29-30` |
| Installed Skill path | The runner copies `solution/skills/<name>` to `<instance>/agent/workspace/skills/<name>` (`~/.jiuwenswarm-instances/career_emu/agent/workspace/skills/quarterly-plan/script/plan_quarter.py` locally). `skill_tool` returns `skill_directory` (absolute) in every result, so the Skill writes `python3 <skill_directory>/script/plan_quarter.py`. | `career_sim_runner/install.py:131-136`; `career_sim_runner/paths.py:113-115`; `openjiuwen/harness/tools/skills/skill_tool.py:371-385`; `openjiuwen/core/single_agent/ability_manager.py:145-163` |
| Rules on scripts | Allowed: a Skill may contain `script/` (`docs/brief/submission.rst:34-45`). Must not damage the environment, read secrets or env files, access paths outside the submission and run outputs, download or make network requests, or modify engine data (`docs/brief/competition-rules.rst:501-523`). "If a design has no need to execute code, do not include scripts." Decision report question 3 asks why scripts were used (`competition-rules.rst:278`). | as cited |

**Conclusion: feasible.** The script is stdlib (`sys` only), reads only its arguments, prints one line, no file, network, environment or subprocess access (enforced by a unit test on its AST).

## 2. What was built

- `solution/skills/quarterly-plan/script/plan_quarter.py`: key=value arguments → `MODE= nextRev= DEADLINE= TOPUP= ENERGY= MAIN= WHY=`. Logic = v4.1's quarterly rules plus the fixes: REC only on Health, Dignity or risk (never a grade, Wealth, Network or a performance warning); deadline quarter = next review 3 months or less away; top-up of whichever of Network and Output is below its observed limit (`lim`, tracked in notes); spare Energy to Health and Dignity when the growth stats are capped; after a D both quarters before the next review are top-up quarters; risk ledger, caution window and latest signal drive Defuse and Lay low; a health, dignity or risk warning triggers REC; last quarter end with no review left: Defuse and recovery. Recovery counts use the gain shown on the option (`hg`, `dg`; default 1). All bands labelled as our margins; no dev numbers.
- `quarterly-plan` SKILL.md (1,080 words): Step 1 runs the planner once at the first Energy observation; buy the codes in order; override only on shown HiddenRisk or an opening-quarter 2-point Health or Dignity cost; written fallback rules if the call fails or prints `ERROR=`. The "Stuck" rule was folded into the steady default.
- `state-assessment` and `event-choice`: REC lines match the script (no grade, Wealth, Network or general-warning triggers); deadline quarter defined as next review 3 months or less away; mode slot only REC, BAL or PUSH.
- `career-run-loop`: the planner call in the phase table and turn protocol; `lim` in the quarterly reason field.
- README and design docs describe the script (decision report question 3).
- Checks: runner `validate_submission` passes except the missing `presentation.mp4` (worktree); pre-play mode (`require_presentation=False`) passes all four checks; dev-text scan clean.

## 3. Unit tests

`python3 tools/tests/test_plan_quarter.py`: 44 tests, all pass (calendar, REC/BAL/PUSH incl. never-REC-on-grade and the caution window, every Energy rule, limits, capped, after C and D, Network rule, final quarter, smaller budgets, main-action lines, CLI errors, and the safety AST check).

## 4. Bot benchmark (`exp_s5`, 200 games each, frozen story table, seeds 1000+i, same run)

The bot policy `script` calls `plan_quarter.py` at every quarter end with only what the agent would have: stats, grade and its month, risk total, signal, incidents and last incident month, performance warning, the last two quarter-end snapshots, last quarter's Energy codes, observed limits (`lim`, tracked by the bot from its own spends) and the recovery gains shown on the options. `skillv8d` is v4.1's quarterly rules as benchmarked for v4.1 (exp7). Command: `PATH=<venv>/bin:$PATH BOT_KB=~/TechArena/tools/bot/runs/kb_snapshot1.json <venv>/bin/python tools/bot/experiments.py --exp exp_s5 --workers 24 --no-checkpoint` (the frozen table is loaded by the bot; not read by us).

| Policy | Games | Completed | Mean score (±SE) | Promoted by M12 | Promoted by M24 | Promotions/game | Dismissed | Trust crisis | Script errors |
|---|---|---|---|---|---|---|---|---|---|
| script (scripts-v5) | 200 | **62%** | **50.6 ±1.4** | 70% | 76% | 2.74 | 46 | **28** | 0 |
| skillv8d (v4.1 rules) | 200 | 56% | 46.2 ±1.3 | 66% | 74% | 2.41 | 46 | 40 | 0 |

Difference in mean score +4.4 (about 2.3 standard errors of the difference). Earlier batches showed ±5 points of completion between identical policies, so the completion gap is suggestive, the score and trust-crisis gaps more so. Branch use over 3,200 quarter ends: deadline top-up 1,113, rebuild after promotion 366, defuse 228, Skill build 223, steady 183, final quarter 123, Health/Dignity recovery 243, after-D 65, capped 21. Main actions: key project 1,859, lay low 545, repair 161. Table: `tools/bot/results/exp_s5_summary.md`.

## 5. Token cost of the planner call (estimate)

Each quarter end adds one model round trip (the `bash` call) plus about 170 tokens (call and one-line result) that stay in the history. With v4.1-C's 1,423,904 tokens/month and about 460 calls per run (about 150k tokens per call on average): about 150k + 170 × ~230 later calls ≈ 190k tokens per quarter end, about 3.0M per run, **+62k tokens per month (+4.4%)**. Token score 63.0 → about 60.6, i.e. about −0.24 on the version score (10% weight). Skill text changed by about +30 words in total (≈20k tokens per run). Not measured on the real platform; a paid run will show it.

**Rejected variant (`exp_s5b`, 200 games, same seeds):** judging "Health 4 or lower → Lay low" after the quarter's planned recovery instead of at the first Energy observation (prompted by Haiku game 2 taking the key project at M3 and M12 after recovery). Completed 54%, mean 47.3 ±1.4, trust crises 56 (vs 62%, 50.6, 28). Reverted; the script is the exp_s5 version, and the Skill now says to take MAIN as printed and to read Health before recovery in the fallback.

## 6. Haiku games (claude-haiku `skill-tester-v5`, dev MCP server, not the official platform)

Tester: user-level agent `~/.claude/agents/skill-tester-v5.md` (tools Read, Bash and the five game tools) with its own PreToolUse hook `tools/hooks/skill_tester_v5_guard.py`: Read only under this worktree's `solution/skills/`, Bash only `python3 <absolute plan_quarter.py path> key=value ...` with plain-character arguments. Checked before the games: `echo hi` and a Read of `CLAUDE.md` were denied, the planner ran. Game 3's one `ls`/`cat` attempt was denied. First message: the runner's `play_headless.md`. Metrics from `tools/haiku_compare.py` (true review calendar from the logged grades).

| Game | Skills | Months | Score | Ending | Promotions (month) | Missed deadline top-ups | Mode errors | Planner use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| s5-g1 | scripts-v5 `c6adac6` | 48 | 70.2 | completed, L5 | M5, M11, M17, M41 | 0 | 0 | M3 ok; **M6 error** (`lim=none`), then fallback rules for all 14 later quarter ends |
| s5-g2 | scripts-v5 `c6adac6` | 24 | 30.3 | dismissed (C C D C) | M23 | 0 | 0 | 7 of 7 quarter ends; Energy as planned 7/7, main 5/7 (key project instead of Lay low at M3 and M12 after recovery had lifted Health) |
| s5-g3 | scripts-v5 `b0da51a` | 11 | 21.1 | Broke (Wealth 0 from M5) | none | 0 | 0 | 3 of 3; Energy and main exactly as planned |
| v41-g1 | v4.1 | 21 | 23.2 | trust crisis | M11 | 1 (M15) | 0 | – |
| v41-g2 | v4.1 | 48 | 52.2 | completed, L4 | M11, M23, M35 | 0 | 18 (REC on a C) | – |

What the games showed:
- **Rule-following**: whenever the planner ran, Energy matched the plan 10 of 10 times. No missed top-ups and no mode errors in 3 games (v4.1: one missed top-up and 18 mode errors in 2 games).
- **Bug 1, fixed in `b0da51a`**: one unreadable optional value made the script fail, and the agent read "use the fallback rules" as "for the rest of the game". The script now ignores absent or unreadable optional values (reported as `IGNORED=`); only the required stats or an unknown `sig` can fail. The Skill says the fallback applies to that quarter end only, and to write missing values as `-`. Replaying all 2,565 exp_s5 calls through the new parser gave identical plans.
- **Main-action deviation**: the Skill now says to take MAIN as printed. The variant that judges Health after recovery lost in exp_s5b (above).
- **Outcomes**: high variance, as before (Haiku is a mechanics gate). g2 died of weak reviews at L1 to L2 with all top-ups done (growth stats stayed at what look like the entry-level limits). g3 is the first Broke ending in an agent or subagent game (bot: 2% of games). No story option in g3 showed a Wealth effect, so v4.1's REC(Wealth) line would probably not have changed a choice. Open question for Kshitij: restore "Wealth 0 or lower" as a REC trigger for story choices only.

## 7. Recommendation

Ready for **one paid confirmation run**, not yet for the freeze comparison:
- for: bot +4.4 mean score, +6 points completion, −12 trust crises against the v4.1 rules; 0 script errors in 3,200+ bot calls; Haiku executes the plan exactly when the planner runs; the two adherence failures seen in v4.1 (missed top-ups, grade in the mode slot) did not occur;
- against: DeepSeek has not yet called `bash` on the real platform (path from `skill_directory`, argument format); about +4.4% tokens per month; Haiku outcomes are mixed (one full game on the fallback, one on the planner that died of weak reviews).
- Suggested extra abort rule for that run: at the M3 quarter end the transcript must show one `bash` planner call and the Energy bought as printed; if not, abort.
- With 3 runs per candidate needed for the freeze rule, scripts-v5 cannot be a Round 1 candidate unless runs are added; the earliest use is Round 2.

## 8. Correction from Kshitij (received 26 Oct about 22:30; the 21:09 message never reached this session)

The script must reproduce v4.1's written quarterly mode rules exactly. Allowed additions only: (a) the explicit deadline-quarter test (next review 3 months or less away) with the top-up of whichever of Network and Output is below its observed limit; (b) the mode slot only ever REC, BAL or PUSH; (c) the robustness fixes (bad optional values ignored, fallback for one quarter end only, main action taken as printed).

**Changed in the script** (`plan_quarter.py`):
- REC lines are v4.1's, in order: Health or Dignity 4 or lower; either fallen at two quarter ends in a row; **Wealth 0 or lower** (new key `W`); **Network 2 or lower**; current risk evidence; **any warning** since the last quarter end (health, dignity, perf, rel, money, risk); **a C or D grade with the deadline quarter next**. Reason labels such as `REC(W0)`, `REC(N2)`, `REC(C)`, `REC(warn-perf)`. "The deadline quarter next", read at a quarter end, means this quarter end or the next one is the deadline quarter (next review 6 months or less away); PUSH uses the same reading.
- Removed (they were my additions, not v4.1): capped growth → Health and Dignity; top-ups in the build quarter after a D; leftover points to Output after a C or D; no Repair in a deadline quarter after a weak grade; a risk warning triggering Defuse; Skill learning only below its limit; steady default Output only below its limit.
- Kept from v4.1's text: after a D no Skill-learning growth default ("push Output and visibility"), the last-year rule (last quarter end with no review left: Defuse if R is above 0, recovery, Lay low or Repair), the Network rule, the opening-quarters rule, recovery at 10 counted as wasted.
- Interpretation: v4.1 Energy rule 1 ("Health or Dignity in REC: recover the lower until both are above 5, rest to Network maintenance") fires only when Health or Dignity is 5 or lower. Read literally it would spend all 3 points on Network maintenance when the REC reason is a falling stat that is still above 5; the v4.1 bot encoding (`skillv8d`) fires it only at 4 or lower.
- Unit tests rewritten for the v4.1 triggers: 48 tests, all pass. They include every warning type, Wealth and Network REC, grade REC not counting as wellbeing REC, and the Haiku g3 situation.

**Skills:** state-assessment Step 2 and event-choice step 1 restored to v4.1's REC lines (event-choice is again identical to v4.1). quarterly-plan passes `W=` and the full warning list to the script, and its fallback rules are v4.1's plus the deadline/limit top-up. Design docs updated. Dev-text scan clean, words: 1,028 / 961 / 1,034 / 1,081.

**Haiku g3 replay** (its three logged planner calls, plus the Wealth its notes showed; the old command had no `W` key): M3 W1 → `REC(risk)`, as before; **M6 W0 → `REC(W0)`**; **M9 W0 → `REC(W0)`**. Wealth 0 now triggers REC. Energy and main action are unchanged in those quarter ends (REC(W) does not change the quarterly plan in v4.1; it changes story choices through event-choice).

**Bot rerun (`exp_s5c`, 200 games each, same seeds and story table):**

| Policy | Completed | Mean score (±SE) | Promoted by M12 | Promoted by M24 | Promotions/game | Dismissed | Trust crisis | Script errors |
|---|---|---|---|---|---|---|---|---|
| script (corrected) | 48% | 44.4 ±1.4 | 66% | 70% | 2.29 | 50 | 51 | 0 |
| skillv8d (v4.1 rules) | 54% | 46.7 ±1.4 | 69% | 72% | 2.47 | 49 | 43 | 0 |
| *script before the correction (exp_s5)* | *62%* | *50.6 ±1.3* | *70%* | *76%* | *2.74* | *46* | *28* | *0* |

The corrected script is level with the v4.1 rules: −2.3 points, about 1.2 standard errors of the difference, so within noise. The bot's story choices ignore the mode, so the restored REC triggers have no effect here. The drop from exp_s5 therefore comes from the removed additions. The bot sees no warnings except performance, so `REC(warn-…)` is under-counted. Modes printed in exp_s5c: BAL 616, REC(risk) 522, REC(C) 364, PUSH 308, REC(N…) 195, REC(H…) 198, REC(warn-perf) 75, REC(D) 18.

## 9. Plan for the scripts-v5 paid run (Round 2 candidate; only after the Round 1 freeze and with Kshitij's approval)

- Build: branch `scripts-v5` at its latest commit, from a pinned worktree like the other candidates, with the runner's pre-play check (`validate_submission(..., require_presentation=False)`) before the run.
- Abort rules: RUN_PLAN.md §3 as for every run, **plus**: at the M3 quarter end the run log must show exactly one planner `bash` call (`python3 …/quarterly-plan/script/plan_quarter.py …`) and the Energy actions bought in the printed order. If either is missing, abort.
- Also check at M6 and M12: one planner call per quarter end, no `ERROR=` lines (an error is allowed once, with the fallback used for that quarter end only), mode slot only REC, BAL or PUSH.
- Compare against v4.1's runs on: missed deadline top-ups, mode-slot violations, tokens per month (expected about +4.4%), promotions and score.

## 10. Ablation of the removed additions (`exp_s5d`, bot, free; stopped early at Kshitij's request)

Baseline: the corrected script (3fa811a). Each variant switched one removed addition back on through temporary switches (now removed). New bot input for all 8 policies: `warn=risk` when an HR message names risk (before, the bot passed only `warn=perf`, so addition 1 could not fire); it stays in the bot only. So this baseline is not comparable with exp_s5c. The run was stopped at 1,267 games; the table uses the 157 seeds (1000–1156) every policy finished, and the change column compares the same seeds.

| Policy | Completed | Mean score | Change vs baseline | Promoted by M12 | Trust crises | Dismissed |
|---|---|---|---|---|---|---|
| baseline | 55% | 47.8 ±1.6 | — | 66% | 27 | 42 |
| 1. Defuse on a risk warning | 57% | 47.5 | −0.3 ±2.3 | 62% | 28 | 39 |
| 2. Spare Energy to Health/Dignity when growth stats look capped | 59% | 49.8 | +2.0 ±2.2 | 75% | 32 | 33 |
| 3. Top-ups in the build quarter after a D | 52% | 46.9 | −0.9 ±2.5 | 69% | 39 | 37 |
| 4. Leftover points to Output after a C | 55% | 47.2 | −0.6 ±2.4 | 65% | 27 | 42 |
| 5. No Repair in a deadline quarter after a weak grade | 52% | 45.8 | −2.0 ±2.3 | 63% | 31 | 43 |
| 6. Skill/Output points only while below the observed limit | 57% | 48.2 | +0.3 ±2.4 | 69% | 26 | 41 |
| 7. Energy rule 1 fix (falling stat above 5: recovery on it) | 58% | 48.4 | +0.6 ±2.2 | 69% | 32 | 32 |

Conclusion (Kshitij): none of the additions separates from noise and the quarterly phase is not our bottleneck. script-best and its benchmark were not built or run. The script stays exactly at 3fa811a's behaviour (no additions). scripts-v5 is parked as a Round 2 option.
