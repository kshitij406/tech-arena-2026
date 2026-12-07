# Career Survival Agent: Skills for JiuwenSwarm

Our entry for the **Career Survival Agent** track of Huawei Tech Arena UK 2026, by team **PHP Security** (Kshitij, Rutvi).

An LLM agent (JiuwenSwarm 0.2.4b3, single-agent mode) plays a 48-month workplace simulation through five MCP tools. The agent has to stay alive, get promoted and finish safe. This repo holds the four **Skills** (plain Markdown instructions) that steer it, the tools we used to develop them, and the evidence behind every rule.

**Results:** the official automated scores were **71.72** for our Round 1 Skills (v4.1) and 57.92 for our Round 2 Skills (v5.4). In local paid runs, v5.4 completed all 48 months three times with a mean of 71.83, using 0.9M to 1.6M tokens per month. The final upload used the v4.1 rules (branch `final-v41`). `solution/` holds v5.4. [`docs/dev-log.md`](docs/dev-log.md) explains the switch.

## How it works

Each turn the agent observes the game. It classifies its position as *recover*, *balanced* or *push*, using its visible stats, their trends, the review calendar and a hidden-risk estimate it keeps itself. It then decides with the Skill for that kind of decision. It never assumes numbers: it reads effects from the observation and measures them from the game log when unsure. A short fixed-format note on every action carries its state forward, so a lost context does not lose the plan.

| Skill | Role |
| --- | --- |
| [`career-run-loop`](solution/skills/career-run-loop/SKILL.md) | Entry point: turn protocol, phase routing, note format, error handling, end detection |
| [`state-assessment`](solution/skills/state-assessment/SKILL.md) | Mode, weakest stat, review calendar, hidden-risk tracking, responses near every failure limit |
| [`event-choice`](solution/skills/event-choice/SKILL.md) | Picks a story option from text cues, with filters for health, risk, money and growth |
| [`quarterly-plan`](solution/skills/quarterly-plan/SKILL.md) | Spends quarterly Energy and picks the main action from an ordered rule list |

Design and rationale: [`solution/design/`](solution/design/). Start with `skills_design.md`, then `decision_report.md`; `paid_runs.md` has every paid run from v4.1 to v8.

## Repository layout

```
solution/       the submission: Skills, manifest.json, design docs
preliminary/    the preliminary package (Round 1), as submitted
tools/          bot player, game logger, run analyser, dev-text scanner, play wrappers
docs/           development notes: discovery, game mechanics, full dev log
```

| Document | What it covers |
| --- | --- |
| [`docs/discovery.md`](docs/discovery.md) | Interface formats, runner and JiuwenSwarm behaviour, model and token budget |
| [`docs/mechanics.md`](docs/mechanics.md) | What the development game rewards, from thousands of rule-based bot games |
| [`docs/dev-log.md`](docs/dev-log.md) | Every version, the evidence behind each change, every run and its cost |

## Running it

You need access to the official participation repository and a competition API key, both from the organisers.

```bash
git clone https://github.com/kshitij406/tech-arena-2026.git && cd tech-arena-2026
git clone https://github.com/RAI-Internal/techarena-career-sim.git vendor/techarena-career-sim
cd vendor/techarena-career-sim
make sync && cp .env.example .env        # put your API key in this .env only
ln -sfn ../../solution solution
uv run python -m career_sim_runner validate --submission solution
make play                                # one full paid game
```

The tools in `tools/` need no API key unless noted:

- `tools/bot/bot.py`: a rule-based player (no model) for testing quarterly policies in bulk through the official MCP server. `experiments.py` runs policy batches and `summarize.py` and `mechanics.py` analyse them.
- `tools/gamelog/`: turns any played game into one structured record. See its [README](tools/gamelog/README.md).
- `tools/analyze_run.py` and `tools/run_metrics.py`: months, stats per quarter, grades, promotions, risk, tokens and cost for one agent run.
- `tools/devtext_scan.py`: fails if `solution/` contains text from the development dataset. Run it after every Skill change.
- `tools/play_manual.sh` lets you play by hand. `tools/play_agent.sh` runs one agent game (paid) and analyses it.

## Fair play

Every tool talks to the simulation only through its CLI and the five MCP tools. Nothing reads the engine or dataset packages, `.data` files or the simulation database. The Skills contain general strategy only, with no development-dataset text, numbers or schedules, because the official evaluation uses different data. `devtext_scan.py` checks this.

## License

[MIT](LICENSE). The organisers' documentation and the simulation itself are not part of this repo and are not covered by this licence.
