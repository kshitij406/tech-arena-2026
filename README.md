# Tech Arena UK 2026: Career Survival Agent

Skills for the JiuwenSwarm agent (openJiuwen) in Huawei Tech Arena UK 2026. Team **PHP Security**: Kshitij, Rutvi. MIT licensed.

## Start here

| File | What it is |
| --- | --- |
| `MORNING.md` | Latest status summary and open decisions |
| `solution/` | The final submission working copy (Skills, design docs, manifest). `presentation.mp4` is not in git |
| `preliminary/` | The preliminary package sent for the API key |
| `DISCOVERY.md` | Interface formats, runner and JiuwenSwarm 0.2.4b3 behaviour, model and budget |
| `MECHANICS.md` | What the dev game does, from bot games (development notes only, never copied into Skills) |
| `DEV_LOG.md` | Every change, the evidence behind it, every run and its cost |
| `RUN_PLAN.md` | Commands, measurements and abort rules for paid runs; weekly budget |
| `VIDEO_SCRIPT.md` | Script for `presentation.mp4` |
| `docs/brief/` | Official documentation (reStructuredText sources) |

**Credit is scarce and scored.** The competition key holds USD 50 for the week, and token efficiency (tokens per month survived) is 10% of the automated score. Paid runs need Kshitij's go-ahead; experiment on the bot or the `skill-tester` subagent. See `RUN_PLAN.md`.

## Submission vs development

| Folders | Role |
| --- | --- |
| `solution/` | **Submission.** The only folder that is packaged and uploaded (Skills, `manifest.json`, `design/`, `presentation.mp4`). Must contain no development-dataset text: check with `python3 tools/devtext_scan.py solution`. |
| `preliminary/` | Submission record: the preliminary package already sent. Not changed. |
| `tools/`, `docs/` and the root notes (`DEV_LOG.md`, `MECHANICS.md`, ...) | **Development only.** Bot experiments, logging, analysis, notes and drafts. Never copied into `solution/`. |
| `gamelogs/`, `tools/bot/runs/`, `vendor/`, `dist/` | Local only (gitignored): dev game text, raw run output, the official repo, built archives, secrets. |

## Competition setup (official repo)

**The API key goes only in `vendor/techarena-career-sim/.env`.** There is no `.env` at the repo root; never put the key anywhere else or print it.

```bash
git clone https://github.com/RAI-Internal/techarena-career-sim.git vendor/techarena-career-sim
cd vendor/techarena-career-sim && make sync && cp .env.example .env   # key values: see RUN_PLAN.md
ln -sfn ../../solution solution
uv run python -m career_sim_runner validate --submission solution
```

## Tools (development only, never in a submission)

- `tools/bot/bot.py`: rule-based player for the dev game through the official MCP server (no model). `summarize.py` and `mechanics.py` read its results.
- `tools/gamelog/`: one record per game played by the agent, the bot or by hand. See `tools/gamelog/README.md`.
- `tools/play_manual.sh`: play by hand in the official CLI; the game is logged on exit.
- `tools/play_agent.sh`: one paid agent run, then log and analyse it.
- `tools/analyze_run.py`: months, stats per quarter, grades, promotions, warnings, risk, tokens and cost for one agent run.

Fair-play rule for all tools: interact with the simulation only through the CLI and the five MCP tools; never read the engine or data packages, `.data` files or the simulation database.

## JiuwenSwarm notes (0.2.4b3)

- The game's MCP tools are directly visible as `mcp_career-emulator-engine_<tool>`; 0.2.4b3 has no deferred tools or `tool_search` (verified, `DISCOVERY.md` §3).
- JiuwenSwarm loads its instance `.env` (written by `make setup` from `vendor/techarena-career-sim/.env`) with `override=True`, so its values beat shell variables of the same name.
- Final checks before a submission run with JiuwenSwarm's default config as written by `make setup`, never a trimmed profile.
- All JiuwenSwarm facts we rely on, with file and line in the 0.2.4b3 install: `DISCOVERY.md` §3. Never run or read any other JiuwenSwarm version.

## GitHub

Private repo: https://github.com/kshitij406/tech-arena-2026 (collaborators: kshitij406, RutviPatel-ckp).

## Layout

```
solution/       submission working copy (Skills, manifest, design docs)
preliminary/    preliminary package as sent
tools/          bot, game logging, run analyser, dev-text scan, play wrappers (dev only)
docs/           brief (official docs copy) and notes (dev only)
vendor/         official participation repo (gitignored)
gamelogs/       per-game records with dev text (gitignored)
```
