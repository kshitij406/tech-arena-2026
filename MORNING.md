# Morning summary (Tuesday 27 October)

**Round 1 is frozen and packaged: Skills v4.1, tag `round1` (`70d4439`). Only the video is missing.** Round 1 cutoff: 24:00 UK on Tue 27 Oct (00:00 GMT 28 Oct). Plan: upload by **22:00**.

## Freeze decision

Rule (Kshitij, 26 Oct): estimated version score = 0.8 × mean live score + 0.1 × mean token score (document quality treated as equal); at least 3 runs per candidate; highest wins; within 3 points, fewer early deaths wins. Token score is capped at 50 for a run that ends before month 48 (competition rules).

| Version | Commit | Runs | Live scores | Mean live | Min live | Completed 48 months | Mean token score | Estimated version score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **v4.1** | `e0e89bf` | 4 | run 1 72.29, C 60.90, D 56.59, E 71.84 | **65.41** | 56.59 | 4 of 4 | 60.0 | **58.33** |
| v4.2 | `04d24c1` | 2 | A 47.43, B 66.62 | 57.03 | 47.43 | 2 of 2 | 61.0 | 51.73 |
| v4.7 | `ee91fe1` | 1 | A 17.73 | 17.73 | 17.73 | 0 of 1 | 50.0 | 19.18 |

Only v4.1 reached 3 runs; it also leads on every column except token score, and its weakest run is close to v4.2's mean. **Frozen: v4.1.** Not candidates: v4.3-A 55.12 (terse cap had no effect), v4.4-A 22.25 (trust crisis at month 24), v4.6 (never ran: invalid front matter). Stopped or dropped runs are listed in `results/run_queue.jsonl` with reasons: v4.4-B (started by mistake), v4.2-C (false watchdog abort, since fixed), v4.2-D and v4.2-E (after the freeze), v4.7-B and v4.7-C (after v4.7's two early deaths).

**What decides scores** (DEV_LOG, Round 2 input): the month-6 promotion. Every run with at most one Output-costing story choice before month 6 was promoted then; every run with two was not (6 of 6). Removing recover mode after a C grade was ruled out as the cause of v4.4's and v4.7's early deaths.

## Spend

USD **13.27** spent, including run 1, scripts-v5-A and estimated costs of stopped runs; **USD 36.73 left**. Guards: USD 19 for 26–27 Oct, USD 22 total, USD 28 kept for Round 2 and the final. scripts-v5-A (below) runs inside these limits.

## Round 1 checklist (today)

1. **Record the clips.** `VIDEO_SCRIPT.md`: Part 1 Kshitij (opening, Q1, Q2, about 4.7 min), Part 2 Rutvi (Q3 to Q5, close, about 4 min). The script now describes v4.1 only. English, no event titles or dev numbers.
2. **Stitch** Part 1 then Part 2 (under 10 minutes), export as `presentation.mp4`, and copy it over the empty placeholder at `~/TechArena/solution/presentation.mp4`.
3. **Check that nothing else changed:** `cd ~/TechArena && git diff --stat round1 -- solution` must print nothing (the video is not tracked by git).
4. **Validate** (use the absolute path; the vendor `solution` link may point at a test worktree):
   `cd ~/TechArena/vendor/techarena-career-sim && uv run python -m career_sim_runner validate --submission /home/kxitiz/TechArena/solution` → `overall_ok=True`.
   Dev-text scan: `cd ~/TechArena && python3 tools/devtext_scan.py solution` → clean.
5. **Zip** with one top-level `solution/` folder:
   `cd ~/TechArena && rm -f php-security-round1.zip && zip -r php-security-round1.zip solution -x '*/__pycache__/*' '*.DS_Store'`
6. **Unzip-check:** `rm -rf /tmp/r1check && mkdir /tmp/r1check && unzip -q php-security-round1.zip -d /tmp/r1check && ls /tmp/r1check` (only `solution`), then rerun step 4 on `/tmp/r1check/solution` and confirm `presentation.mp4` plays and has the right length.
7. **Upload** the ZIP on the contest site **by 22:00** (cutoff 24:00). Note the upload time in `DEV_LOG.md`.

## scripts-v5 (platform test, running)

- **scripts-v5-A** at `3fa811a` started 23:13 UTC on 26 Oct. The question is whether DeepSeek calls the quarter planner script and follows it. The watchdog stops the run if the quarter ends at months 3, 6 or 12 don't show exactly one `plan_quarter.py` call with the Energy bought as printed. **Result: platform test passed, game lost.** The planner was called exactly once at every quarter end (months 3 to 21) and the Energy bought matched the printed codes every time, so DeepSeek on JiuwenSwarm runs a Skill script through bash and follows it. But the run was dismissed for capability at month 24 (grades C, C, D, D, never promoted, live score 20.40, USD 0.64). Four Output-costing story choices before month 6 left Output at 0 for the first review, the same pattern as every other run that missed the month-6 promotion (now 7 of 7). The planner only covers quarter ends; the weak point is story choices before the first review.
- **scripts-v5-B** is on hold until the scripts session reports a "script-best" commit; it then runs at that commit under the same guards.
- Context: the bot benchmark rerun after the correction (exp_s5c) scored the script policy below the v4.1-equivalent rules (44.4 vs 46.7 mean, 48% vs 54% completed). scripts-v5 is a Round 2 candidate at most.

## Open for Round 2 (DEV_LOG "Round 2 input")

1. Protect Output in story choices before the first review when it is at its observed high.
2. Treat "risks piled up" or worse in the three months before a review as review-critical.
3. Keep v4.1's REC triggers for low Network and performance warnings unless several paid runs say otherwise.
4. Stop prevention: v4.2's "every reply ends with a game tool call" reduced the mid-run stops but did not remove them; v4.1 relies on observe-instead-of-ending and the runner's re-prompts (4 stops in some runs, never fatal).
