# Morning summary (Monday 26 October, after review)

No paid runs, **USD 0 spent** (key not yet received). All nine review items are done. `main` now has one squashed commit; `overnight-2026-10-26` is kept unchanged until you confirm.

## Dates

Round 1 cutoff is **24:00 Tuesday 27 Oct (00:00 GMT 28 Oct)**, not tonight. Plan: paid runs today and Tuesday morning, Skill freeze 17:00 Tue, video Tue evening, upload by 22:00 Tue. Final deadline is settled: before 00:00 GMT 2 Nov (end of 1 Nov). Fixed in `RUN_PLAN.md` (new dates table), `DISCOVERY.md`.

## What changed in the Skills (v2.1 → v3)

- **Cue table rewritten** as generic option types in our own words (principled, cooperative, developing ability, effortful or ambitious, open delivery, passive, hostile, risk cue, costs money). Risk cue = shortcut, cover-up, bending rules, blame-shifting, "bet it won't happen". Measured frequencies ("often", "sometimes") are gone. All 9 rows changed; before and after are in `DEV_LOG.md` (v3).
- **Risk-signal reading** is now severity-based. The old line paraphrased a dev HR remark.
- **Schedules → state.** Skill learning plus Health recovery now applies "after the opening quarters, while Health is 6+ and no lower than at the last quarter end, and no risk or performance warning since then" (was "from month 9"). High-intensity work: "after leaving the entry level" (was "after month 12"). "Two windows at the same level" → "no promotion while `duration_in_level` passes a year". Only the published calendar (quarters, reviews, month 48) remains. Every Skill says its numbers and time windows are our margins.
- **Rule sources audited** (a/b/c/d table in `DEV_LOG.md`). Dev-only claims are removed or made conditional: "grades follow level", "first review often weak", "story choices are the main risk source", "stats drop at promotion", "Fight for resources causes friction". The two run endings ("repeated weak reviews", "second blow-up") are cited to the in-game handbook, and the agent is told to confirm them there. "Two D grades" was never in a Skill.

## Benchmark: v2.1 (`skillv6`) vs v3 (`skillv7`), bot, no model

| Policy (200 games each, run together) | Completed | Mean score | Score excl. event-caused | Dismissed | Trust crisis | Promotions/game | Skill-learning quarters/game |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v2.1 `skillv6` | 52% ±4 | 44.7 | 48.7 | 56 | 39 | 2.30 | 1.96 |
| **v3 `skillv7`** | **52% ±4** | **44.9** | **50.1** | 49 | 45 | 2.32 | 1.04 |

**No loss: adopted.** The state gate halves Skill learning without hurting completion or promotions. Caveat: the same v2.1 policy completed 63% overnight and 50% in this batch, so differences under about 10 points between 100-game batches are noise.

## Checks

- `validate`: only failure is the empty `presentation.mp4`. Skills are 843 to 1,120 words.
- `tools/devtext_scan.py solution` (new, reusable): clean. No 5-word dev sequences, event titles or long bot keywords. The remaining overlaps are ordinary English plus "shortcut", "cover" and "blame", which name the categories you specified.
- Full-history secrets scan: no key patterns; no `.env` ever tracked; local `.env` values are absent from history.
- `tools/play_agent.sh --dry-run`: the whole pipeline (ingest, analysis, game-log view) ran on a bot game in runner format. The real `make play` step is untested. Also fixed: if `make play` failed early, the script used to analyse the previous run's folder.
- `RUN_PLAN.md`: run 1 analysis order is (1) story choices that cost Health or added risk, and Skill adherence, (2) tokens per month and cost, (3) malformed or wasted calls, with commands.

## Repo cleanup

`.gitignore` now covers `.env.*`, `logs/`, `.career_sim_runner/`, the bot CSV and regenerated drafts. Deleted: `MECHANICS_DRAFT.md`, `PROGRESS.md` (overnight auto-output, now written to `tools/bot/results/`), the mock-era test outputs in `eval/runs/` and `logs/`. The README has a submission vs development section.

## Needs your decision

1. **Paid run 1 approved** for when the key arrives (put it in `vendor/techarena-career-sim/.env` yourself).
2. **Squash commit on `main`.** It leaves out the Checkpoint commit's MECHANICS_DRAFT, PROGRESS and CSV, but **keeps** its two small tables `tools/bot/results/exp1_summary.md` and `exp2_summary.md`, because DEV_LOG and MECHANICS cite them. Say if you want those out too. Pushed. `overnight-2026-10-26` stays on the remote until after 2 November.
3. **Done after review:** pre-release setup deleted (`docs/design.md`, `skills/`, `mock_env/`, `eval/`, `scripts/`, handover note). Search guard added (`.ignore`, `.rgignore`, `CLAUDE.md`). Also deleted: `config/`, `requirements.txt`, root `.env`/`.env.example`, `docs/notes/day-one-checklist.md`. The only `.env` is `vendor/techarena-career-sim/.env`.
4. **Pre-publication only:** scrub the `tools/bot/bot.py` keyword lists (now including the new `PERF_WARN`) and `docs/brief/`.
5. **Process note:** one unfiltered `grep` this morning walked `tools/bot/runs/`, which holds the engine's per-game state DBs. Nothing was printed or used; it's logged in DEV_LOG.
