# Handover: first paid runs (written 26 Oct 2026, evening)

For a fresh Claude Code session in `~/TechArena`. Read this first, then `RUN_PLAN.md` and `CLAUDE.md`. Context for every decision is in `DEV_LOG.md` (newest sections at the bottom).

## State right now

- **Key:** in `vendor/techarena-career-sim/.env` (API_BASE, API_KEY, MODEL_NAME set; the file is untracked). Never print or copy it.
- **Approval:** Kshitij approved **paid run 1**. Every further paid run needs his explicit go-ahead.
- **Submission:** `solution/` is **Skills v4.1** on `main` (commit `1f32a8f` or later).
  - `validate` passes except the empty `presentation.mp4`;
  - `python3 tools/devtext_scan.py solution` is clean;
  - each Skill is under 1,100 words.
- **Deadlines** (UK, on GMT):
  - Round 1 cutoff 24:00 Tue 27 Oct (= 00:00 GMT 28 Oct);
  - plan: paid runs Mon evening and Tue morning, **Skill freeze 17:00 Tue**, video Tue evening, **upload by 22:00 Tue**;
  - Round 2 cutoff 24:00 Fri 30 Oct; final deadline 24:00 Sun 1 Nov.
- **Budget:** USD 50 total, USD 0 spent. RUN_PLAN.md §5 has the budget table and abort rules.

## Credit and tokens: keep usage to the minimum

This matters twice over:
1. **Budget.** The competition key holds **USD 50 for the whole week**, and there is no top-up. Every paid run, retry and wasted call comes out of it. Running out means no more confirmation runs before the deadlines.
2. **Score.** **Token efficiency is 10% of each version's automated score** (`docs/brief/competition-rules.rst`, "Token efficiency score"). It is measured as total tokens ÷ months survived: 100 at 500k tokens per month or fewer, 0 at 3M or more, linear in between. A run that ends before month 48 is capped at 50 on this term.

In practice:
- **No unapproved runs.** Never start a paid run without Kshitij's go-ahead, and never "just try" something on the key. Use the bot or the `skill-tester` subagent (free) for experiments.
- **Abort early.** Abort a run as soon as an abort rule in `RUN_PLAN.md` §3 trips; don't let a broken run finish.
- **Change one thing per run** and judge it on the analysis, not on hope.
- **Count the cost of every Skill word.** Every loaded word is resent on every later call (about 460 calls per run). Keep Skills short, keep notes under 40 words and reasoning to one line, add no extra tool calls, and never read the full log.
- **Log the cost of every run** in `DEV_LOG.md` (spend table) and compare tokens per month against the 500k target.

## What the Skills do now (v4.1)

Four Skills, all numbered steps with the mode check first. The key rules:
- **Risk signal:** taken from the most recent risk remark only.
- **Caution window:** after an incident, until two quarter ends have passed.
- **event-choice filters, in order:** Health (when Health is 5 or lower), then risk cues, then money, then a growth filter until the first promotion (avoid options that cost Network or Output).
- **Main action:** Apply for a key project every quarter before the first promotion. After that, Lay low only on current risk evidence.
- **Deadline-quarter Energy:** top up Network and Output while they are still rising.
- **After a D:** the next review is treated as survival-critical (our policy).

Bot evidence and every change are in DEV_LOG v4 and v4.1; mechanics are in MECHANICS.md (dev only, never copied into Skills).

## Known weakness to watch in run 1

Claude-haiku test games on v4.1 were promoted before the third review (a first). One **completed all 48 months at L4 (52.2)**, but the other died of a **trust crisis** at month 21. Hidden risk built up through story options the cue table did not flag as risky, even though the agent followed the risk rules. Look for this in run 1's story choices.

## Run 1: exact steps (from RUN_PLAN.md §0, §1, §4)

1. Terminal A: `cd ~/TechArena/vendor/techarena-career-sim && make setup`. This copies the 3 key values into `~/.jiuwenswarm-instances/career_emu/.env`. Then check that no provider preference crept in (RUN_PLAN §0).
2. Same folder: `uv run python -m career_sim_runner validate --submission solution` (only `presentation.mp4` may fail). `solution` there is a symlink to `../../solution`.
3. Terminal A: `make start-jiuwen` (leave it running).
4. Terminal B: `~/TechArena/tools/play_agent.sh`. It runs `make play` (which reinstalls a fresh copy of `solution/skills`), logs the game, runs `tools/analyze_run.py`, and warns if the instance copy of the Skills changed during the run.
5. Check around month 3, then month 12, then every 12 months, against the abort table in RUN_PLAN §3. Mid-run check: see RUN_PLAN §1.
6. After the run: fill in the DEV_LOG spend and runs tables, then do the run 1 analysis in RUN_PLAN's order:
   - first, story choices that cost Health or added risk, and Skill adherence;
   - second, tokens per month and cost;
   - third, malformed or wasted calls.
   Use the `game-analyst` subagent if useful, scoped to the run folder and its gamelog record.
7. Report to Kshitij and wait for approval before run 2.

Things only a real run can tell us (DISCOVERY §3):
- whether `MODEL_NAME` resolves the 1M context window (a sudden drop in input per call means compression fired);
- whether Skill evolution adds anything;
- real tokens per month (the estimate is about 0.9M).

## Rules (also in CLAUDE.md and memory)

- **Fair play:**
  - never read engine state DBs, `.data` files, `career_emulator*` packages, `.career_sim_runner/` internals or `tools/bot/runs/` beyond named result or log files;
  - always scope searches to named folders;
  - JiuwenSwarm facts come only from the 0.2.4b3 install.
- **Skills:** no dev text, numbers or month schedules in `solution/`. Rerun the dev-text scan after every Skill change, and log every change in DEV_LOG.
- **Workflow:** commit and push only when Kshitij asks; he asked for commits on main so far.

## Testing tools (no key needed)

- **Bot:** `tools/bot/experiments.py --exp <name>` runs policy benchmarks on the dev MCP server, about 20 to 25 minutes per 400 games at 30 workers. Run it from `vendor/techarena-career-sim` with `uv run`. Never edit `bot.py` while a batch runs.
- **Claude stand-in:** the `skill-tester` subagent (haiku by default) plays through `.mcp.json`'s dev server. A hook limits it to the five game tools and Read of `solution/skills/`. Send it the runner's `play_headless.md` text as the first message. Log with `tools/gamelog/gamelog.py ingest-log <log> --source subagent --player "claude-<model>, not official platform"`.
