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

## Submission vs development

| Folders | Role |
| --- | --- |
| `solution/` | **Submission.** The only folder that is packaged and uploaded (Skills, `manifest.json`, `design/`, `presentation.mp4`). Must contain no development-dataset text: check with `python3 tools/devtext_scan.py solution`. |
| `preliminary/` | Submission record: the preliminary package already sent. Not changed. |
| `tools/`, `docs/`, `eval/`, `mock_env/`, `skills/`, `scripts/`, `config/` and the root notes (`DEV_LOG.md`, `MECHANICS.md`, ...) | **Development only.** Bot experiments, logging, analysis, notes and drafts. Never copied into `solution/`. |
| `gamelogs/`, `tools/bot/runs/`, `vendor/`, `dist/`, `.env` | Local only (gitignored): dev game text, raw run output, the official repo, built archives, secrets. |

## Competition setup (official repo)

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

## Earlier setup (before the official repo was released)

The sections below describe our pre-release setup with a mock environment and a local Ollama model. Kept for reference; the official repo above replaces it.

## Setup

Requirements: Linux or macOS, `git`, [`uv`](https://docs.astral.sh/uv/), about 2 GB free disk. For local models: [Ollama](https://ollama.com).

```bash
git clone https://github.com/kshitij406/tech-arena-2026.git && cd tech-arena-2026
scripts/setup.sh          # clones pinned JiuwenSwarm, installs .venv, creates .env, inits .jw/
```

Then edit `.env` (model settings below). Smoke test (slow on CPU, see notes):

```bash
scripts/jw.sh jiuwenswarm-process "Reply with exactly: MODEL_OK" --timeout 600
```

## Model configuration (.env)

Edit `.env` only. JiuwenSwarm reads these names directly.

| Variable | Meaning | Local default |
| --- | --- | --- |
| `MODEL_PROVIDER` | Protocol: `OpenAI` (any OpenAI-compatible API) or `Anthropic` | `OpenAI` |
| `ENDPOINT_PROFILE` | Endpoint dialect: `openai`, `ollama`, `deepseek`, `openrouter`, ... | `ollama` |
| `API_BASE` | Base URL, without `/chat/completions` | `http://localhost:11434/v1` |
| `API_KEY` | API key. Any non-empty value for Ollama | `ollama` |
| `MODEL_NAME` | Model id at the provider | `qwen3:8b` |
| `JW_PROFILE` | `default` or `lean` (see below). Our variable, applied by `scripts/jw.sh` | `default` |

Always run JiuwenSwarm through `scripts/jw.sh`. It points JiuwenSwarm at the project workspace (`.jw/`) and rebuilds `config.yaml` for `JW_PROFILE`.

### Profiles

- `default`: JiuwenSwarm's config exactly as `jiuwenswarm-init` wrote it. About 21k prompt tokens before the task. Use for all final checks before a submission.
- `lean`: `config/profiles/lean.yaml` merged on top. Drops subagent and memory tools. About 16k prompt tokens. For slow local models only.

Measure with `eval/measure_prompt.sh <profile>` (no model needed).

### Local model with Ollama

```bash
ollama pull qwen3:8b      # 5.2 GB, supports tool calling
```

Ollama's default context (4096) is too small for JiuwenSwarm's prompt. Set `OLLAMA_CONTEXT_LENGTH=32768` in the Ollama server environment (systemd override on Linux). `num_ctx` cannot be set through the OpenAI-compatible endpoint.

## Mock environment (practice only)

`mock_env/` is our stand-in career simulation for testing the loop. It is **not** the real Tech Arena environment (released 26 October). Seeded, 48 months, six metrics, 9 actions, random events, floor-penalised score (`mock_env/config.yaml`).

```bash
.venv/bin/python mock_env/baselines.py --seeds 1 2 3      # scripted reference scores, no model
.venv/bin/python mock_env/smoke_test.py                   # MCP server over stdio, no model
scripts/run_episode.sh --seed 1 --months 2                # short agent run through JiuwenSwarm
scripts/run_episode.sh --seed 1                           # full 48-month episode
.venv/bin/python eval/summarise.py eval/runs/<run_id>.jsonl
```

`run_episode.sh` writes `eval/runs/<run_id>.{jsonl,state.json,jiuwen.jsonl,meta.json}`. For a final check use `JW_PROFILE_OVERRIDE=default scripts/run_episode.sh ...`.

Process CLI does not attach config.yaml MCP servers by itself; `run_episode.sh` names them in the `--run-json` request. MCP tools reach the model as deferred tools (`mcp_career-sim_*`, found via `tool_search`). See `docs/notes/jiuwenswarm.md`.

## Skills

- `skills/career-survival/`: main single-agent skill. Install: `scripts/install_skill.sh`.
- `skills/career-survival-swarm/`: team-skill draft (`kind: team-skill`). Not installed by default, because team skills also appear in single-agent prompts. Install by name: `scripts/install_skill.sh career-survival-swarm`. Team mode is not available in non-interactive process CLI.

## GitHub

Private repo: https://github.com/kshitij406/tech-arena-2026 (collaborators: kshitij406, RutviPatel-ckp).

## Layout

```
scripts/        setup.sh, jw.sh (run JiuwenSwarm), install_skill.sh, run_episode.sh, profile/request helpers
config/         profiles/ (lean) and mcp/ (mock) overlays for JiuwenSwarm's config.yaml
skills/         our JiuwenSwarm skills
mock_env/       mock MCP career simulation (practice only)
eval/           run logs and summaries
docs/           notes, design doc, brief
vendor/         JiuwenSwarm clone (gitignored, pinned in setup.sh)
.jw/            JiuwenSwarm runtime state (gitignored)
```
