# Game logs

Every game we play is stored as one JSON record in `gamelogs/` (repo root, **gitignored**: records contain dev dataset text). The records are for people and Claude agents improving the Skills. They are never part of a submission.

## Fair-play boundary (read first)

- Records are built from the engine's **session log** (the same text the official `logs://{session_id}` resource returns), our runner output folders (`events-*.jsonl`, `score_report.json`) and bot results. Nothing reads the engine database or package files.
- Records contain dev event titles, option text and exact effects. **Use them to find patterns and problems, then write general strategy.** Never copy an event title, option text, character name or magnitude into `solution/` or a `SKILL.md`, and never write "when event X, choose Y". See `docs/brief/competition-rules.rst` (hard-coded answers).

## How games get logged

| Source | How | Extra data |
| --- | --- | --- |
| Agent (`make play`) | `tools/play_agent.sh` (paid) or `gamelog.py ingest-run <output folder>`; `scan` picks up any missed run | options shown, status before each decision, notes, tool calls, errors, tokens, reported failure |
| Bot (`tools/bot/bot.py`) | automatic after each game | policy, reported failure, final status |
| Manual CLI | `tools/play_manual.sh "label"` (logs on exit) | chosen options and effects only; failure cause is inferred |

`python3 tools/gamelog/gamelog.py scan` ingests anything new from all three places. It is safe to rerun.

## Files

- `gamelogs/index.jsonl`: one line per game, for quick filtering. Fields: `game_id`, `source` (agent, bot, manual), `label` (bot run name, submission, or manual label), `months`, `completed`, `score` (quantitative_score), `failure`, `grades` (review grades in order, e.g. `CBBA`), `promotions`, `final_level`, `incidents` (serious risk incidents), `hidden_risk_quarterly`, `tokens_per_month` (agent only), `dims` (weighted contribution per ending dimension), `problems` (list of strings).
- `gamelogs/games/<game_id>.json`: the full record (schema `career-gamelog/1`).
- `gamelogs/raw/manual/`: engine logs and state from manual play.

## Record schema (`career-gamelog/1`)

```text
game_id, source, label, logged_at, session_id
months_survived, completed, quantitative_score, failure_cause, problems[]
ending: {quantitative_score, survival_months, headline,
         dimensions: [{label, raw, normalized, weight_pct, contribution}]}
decisions[]: one per take_action, in order
  month, phase (story | energy | main | fixed), title, situation (truncated), choice, chosen,
  deltas {Health, Dignity, Skill, Network, Output, Wealth}   # exact effect reported by the game
  hidden_risk (energy/main only)   # from the observed option (agent) or inferred from the action name
  outcome (story chains: closing sentence), note (agent/bot)
  options [{choice, text, shown_effects?}], status_before {...}   # agent runs only
quarters[]: {month, energy[], main}
reviews[]: {month, grade}        promotions[]: {month, from, to}
risk_signal[]: {month, level 0-3}   # monthly HR remark: 0 fine, 1 some risk, 2 piled up, 3 about to blow
incidents[]: {month, text}          # serious risk incidents ("blow-ups"); the second one ends the run
warnings[]: {month, text}           # other remarks: manager talks, money trouble, review feedback
talks[]: {month, text}              # half-year 1:1 text
hidden_risk_from_quarterly, chains_completed, last_month
agent: {tool_calls, action_errors[], model_calls, input_per_call}   # agent runs only
tokens: runner token_usage; tokens_per_month                        # agent runs only
bot: {run, policy, events}                                          # bot games only
failure_reason_reported, final_status
```

## Useful queries

```bash
python3 tools/gamelog/gamelog.py summary                     # all games: completion, failures, problems
python3 tools/gamelog/gamelog.py summary --source agent      # just agent runs
python3 tools/gamelog/gamelog.py summary --label exp1-push   # one bot experiment
python3 tools/gamelog/gamelog.py show <game_id or prefix>    # decision-by-decision view
python3 tools/bot/mechanics.py tools/bot/runs/*/games.jsonl  # review, promotion and risk mechanics
python3 tools/analyze_run.py <runner output folder>          # one agent run in detail (tokens, behaviour)
```

Python snippets on `index.jsonl` are the fastest way to test a hypothesis, for example "do games with a review grade of D before month 18 ever finish?":

```python
import json
rows = [json.loads(l) for l in open("gamelogs/index.jsonl")]
early_d = [r for r in rows if "D" in r["grades"][:3]]
print(len(early_d), sum(r["completed"] for r in early_d))
```

## What to look for when improving Skills

1. **Why runs end**: `failure` and `problems`. Map each to a failure direction in the official docs (`failure-and-ending.rst`) and ask which Skill rule should have prevented it.
2. **Agent-only problems**: `agent.action_errors`, repeated observes, many turn ends, notes over 40 words, `tokens_per_month` above 500,000.
3. **Decision quality**: in `show`, compare `status_before` and `deltas` with the mode the note claims. A note saying REC next to a Health-costing choice is a Skill-following bug.
4. **Agent vs bot**: the bot policies are baselines. An agent run below the `exp1-adaptive` bot on the same dimension points at a weak rule.
