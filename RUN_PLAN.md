# Paid run plan (competition key)

Every paid run needs Kshitij's go-ahead. Log each one in `DEV_LOG.md` (spend table and runs table) straight after it ends.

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

## Dates (UK clocks are on GMT from 25 October)

| When | What |
| --- | --- |
| Mon 26 Oct (today) | Paid runs 1 and 2 once the key arrives |
| Tue 27 Oct, morning | Paid run 3 (confirmation), blocking fixes only |
| Tue 27 Oct, 17:00 | **Skill freeze** for submission 1 |
| Tue 27 Oct, evening | Record the video |
| Tue 27 Oct, 22:00 | **Upload done** (2-hour margin) |
| Tue 27 Oct, 24:00 (00:00 GMT 28 Oct) | Round 1 cutoff |
| Fri 30 Oct, 24:00 | Round 2 cutoff |
| Sun 1 Nov, 24:00 (before 00:00 GMT 2 Nov) | Final submission deadline (contest site) |

## 0. One-time setup (after the key email)

```bash
cd ~/TechArena/vendor/techarena-career-sim
git status --short .env            # must print nothing: .env is ignored by the participation repo
$EDITOR .env                       # API_BASE, API_KEY, MODEL_NAME exactly as in the email. Nothing else.
grep -c '^API_KEY=..*' .env        # 1 (never print the line itself)
ln -sfn ../../solution solution    # the runner plays ./solution; ours lives in the TechArena repo
uv run python -m career_sim_runner validate --submission solution   # only presentation.mp4 may fail
make setup                         # creates instance career_emu, writes MCP config, copies the 3 values
```

Check that no routing preference crept in: `grep -rniE 'provider|allow_fallbacks|"order"|"only"' ~/.jiuwenswarm-instances/career_emu/.env` should show nothing we added.

## 1. Each run

Terminal A (leave running):

```bash
cd ~/TechArena/vendor/techarena-career-sim && make start-jiuwen
```

Terminal B:

```bash
cd ~/TechArena/vendor/techarena-career-sim
uv run jiuwenswarm-start --list    # instance career_emu is up
make play                          # installs solution/skills, plays one game, writes score_report.json
make score
make replay > /tmp/replay.md       # readable decisions
python3 ~/TechArena/tools/analyze_run.py "$(ls -dt .career_sim_runner/career_emu/outputs/*/*/ | head -1)"
```

Mid-run check (safe to repeat, reads only the growing events file):

```bash
python3 ~/TechArena/tools/analyze_run.py "$(ls -dt .career_sim_runner/career_emu/outputs/*/*/ | head -1)" | sed -n '/Agent behaviour/,$p'
```

## 2. What to measure (copy into DEV_LOG.md)

- Months survived, `quantitative_score`, the six weighted dimension scores, failure cause.
- Review grades and promotions by month; HiddenRisk from quarterly actions; warnings and HR remarks.
- Tool calls by name; take_action errors; max consecutive observe; turn ends (each one after the first means the runner had to re-prompt).
- Notes: mean words (target under 40) and whether they follow the schema.
- Tokens: total, per month, input per call (first, median, last). The last-minus-first slope is history growth per call.
- Cost at USD 0.05/M input and 0.45/M output (update if the email gives other prices).
- Wall-clock time (the local runner stops at 2 hours).

## 3. Abort conditions (Ctrl-C in terminal B, then stop terminal A)

Check at about month 3, month 12, then every 12 months.

| Signal | Threshold | Why |
| --- | --- | --- |
| take_action errors | 5 in a row, or over 10% of calls | Malformed actions are burning calls |
| Consecutive observe | 3 or more | Loop; the loop guard aborts at 5 identical calls twice |
| `new_game` count | more than 1 | Rule breach of our own Skill; official server allows one |
| Turn ends before month 12 | more than 3 | Agent keeps stopping; continuations re-read logs and inflate tokens |
| Input growth per call | sustained above 2,000 tokens per call (run 1 baseline: about 890) | History growing far faster than expected. Input passing 150k is normal growth; compression fires only near 838k |
| Projected tokens/month | above 2.0M | Token score and budget at risk |
| Projected cost of the run | above USD 5 | Budget guard |
| Model calls per decision | above 3 on average | Reasoning or extra tools leaking |

After an abort: save the folder, run `analyze_run.py`, write the finding in `DEV_LOG.md`, fix one thing, rerun.

## 4. First runs

1. **Run 1, smoke (target spend under USD 1).** Watch until the first quarter end (month 3). Abort if any condition above trips. Check: Skills loaded once (`skill_tool` calls), game tools called directly (no search calls), one game call per turn, input per call growing smoothly (a sudden drop means compression fired: the context window resolved low, see `DISCOVERY.md` §3), no evolution tool calls and no `WARNING: instance copy` lines from `play_agent.sh` (Skill evolution is on by default but can only touch the instance copy; `DISCOVERY.md` §3), notes in schema, Energy phase handled one action per call. If clean, let it run to the end.
2. **Run 2, full build (today).** Same build. Gives the first spread estimate.
3. **Run 3, Tuesday morning.** Confirmation, or the first run after a blocking fix. Fix only blocking problems (stopping, malformed actions, token blowup). Skill freeze at 17:00 Tuesday; upload by 22:00 Tuesday, ahead of the 24:00 cutoff.

### Run 1 analysis, in this order

1. **Story choices and Skill adherence.** List every story choice that cost Health or added risk (deltas from `check_latest_logs` / the game log, risk from the next remark). For each: did the option carry a cue from the `event-choice` table, and did the mode rule allow it? Separately: did the agent follow the Skills elsewhere (mode in the note, risk ledger updated, quarterly rule order, Lay low on the risk trigger, no 2-point Health cost in the opening quarters)?
2. **Tokens and cost.** Tokens per month (total and input per call: first, median, last), projected full-run tokens, and cost at the email's prices.
3. **Wasted calls.** Malformed `take_action` calls (invalid choice, wrong phase), retries, repeated `observe`, unneeded `check_latest_logs`, extra Skill loads, turn ends that needed a re-prompt.

`tools/analyze_run.py` prints sections 2 and 3 and the quarterly table. For section 1:

```bash
G=$(tail -1 ~/TechArena/gamelogs/index.jsonl | python3 -c 'import json,sys;print(json.load(sys.stdin)["game_id"])')
python3 ~/TechArena/tools/gamelog/gamelog.py show "$G" | grep -E '^M[0-9]+ *story' | grep 'Hea-'   # Health-costing story choices, with the agent's note
python3 ~/TechArena/tools/gamelog/gamelog.py show "$G" | grep -E '^M[0-9]+ *story' > /tmp/story.txt  # read against the risk signal months in analyze_run's remarks list
```

Record the verdict in `DEV_LOG.md`.

The pipeline was dry-run on 26 Oct without the model: a bot game written in runner format (`tools/bot/fake_run.py`, which also writes `score_report.json`), then `GAMELOG_ROOT=<tmp> CAREER_RUNNER_DIR=<tmp> tools/play_agent.sh --dry-run <folder>`. Ingest, analysis and `gamelog show` all worked. Not covered: `make play` itself (paid), and the real runner's token fields (the fake uses synthetic usage).

## 5. Budget for the week (USD 50)

Estimate USD 2 to 3 per full run (`DISCOVERY.md`). Replace with the measured cost after run 1.

| Window | Runs | Purpose | Budget |
| --- | --- | --- | --- |
| Mon 26 to Tue 27 Oct (until 17:00) | 3 | Smoke, full run, confirmation | 8 |
| 28 to 30 Oct | 6 | Three single-change experiments (2 runs each) | 16 |
| 30 Oct, before the 24:00 cutoff | 2 | Confirmation of the next candidate | 6 |
| 31 Oct to 1 Nov (deadline 24:00 on 1 Nov) | 3 | Final candidate and confirmation | 9 |
| Reserve | ~3 | Reruns after a crash, or a last fix | 11 |
| **Total** | **~15** | | **50** |

Rules:
- Never start a run when the remaining credit is under 2x the measured cost of one run, except a final confirmation.
- Judge a change on at least two runs. One good run is not evidence.
- Keep USD 10 untouched until 31 October.
- If the measured cost per run is above USD 4, cut the experiment block first, never the confirmation runs.
