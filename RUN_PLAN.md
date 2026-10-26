# Paid run plan (competition key)

Every paid run needs Kshitij's go-ahead. Log each one in `DEV_LOG.md` (spend table and runs table) straight after it ends.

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
| Input per call | above 150k before month 24 | History far above estimate |
| Projected tokens/month | above 1.5M (2x the estimate) | Token score and budget at risk |
| Spend in one run | above USD 5 | Budget guard |
| Model calls per decision | above 3 on average | Reasoning or extra tools leaking |

After an abort: save the folder, run `analyze_run.py`, write the finding in `DEV_LOG.md`, fix one thing, rerun.

## 4. First runs

1. **Run 1, smoke (target spend under USD 1).** Watch until the first quarter end (month 3). Abort if any condition above trips. Check: Skills loaded once (`skill_tool` calls), tools found via `tool_search`, one game call per turn, notes in schema, Energy phase handled one action per call. If clean, let it run to the end.
2. **Run 2, full v1.** Same build. Gives the first spread estimate.
3. Fix only blocking problems (stopping, malformed actions, token blowup). Submit v1 before 24:00 on 27 October.

## 5. Budget for the week (USD 50)

Estimate USD 2 to 3 per full run (`DISCOVERY.md`). Replace with the measured cost after run 1.

| Window | Runs | Purpose | Budget |
| --- | --- | --- | --- |
| 26 to 27 Oct | 3 | Smoke, v1 full, v1 confirmation | 8 |
| 28 to 30 Oct | 6 | Three single-change experiments (2 runs each) | 16 |
| 30 Oct, before cutoff | 2 | Confirmation of the v2 candidate | 6 |
| 31 Oct to 1 Nov | 3 | Final candidate and confirmation | 9 |
| Reserve | ~3 | Reruns after a crash, or a last fix | 11 |
| **Total** | **~15** | | **50** |

Rules:
- Never start a run when the remaining credit is under 2x the measured cost of one run, except a final confirmation.
- Judge a change on at least two runs. One good run is not evidence.
- Keep USD 10 untouched until 31 October.
- If the measured cost per run is above USD 4, cut the experiment block first, never the confirmation runs.
