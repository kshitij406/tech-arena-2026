# Tech Arena UK 2026: Career Survival Agent

Skills for the JiuwenSwarm agent (openJiuwen) in Huawei Tech Arena UK 2026. Team: Kshitij, Rutvi.

Work in progress. See `docs/notes/` for working notes.

## Setup

Requirements: Linux or macOS, `git`, [`uv`](https://docs.astral.sh/uv/), about 2 GB free disk. For local models: [Ollama](https://ollama.com).

```bash
git clone <this repo> tech-arena-2026 && cd tech-arena-2026
scripts/setup.sh          # clones pinned JiuwenSwarm, installs .venv, creates .env, inits .jw/
```

Smoke test (slow on CPU, see notes):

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

## Layout

```
scripts/        setup.sh, jw.sh (run JiuwenSwarm commands), install_skill.sh
skills/         our JiuwenSwarm skills
mock_env/       mock MCP career simulation (practice only)
eval/           run logs and summaries
docs/           notes, design doc, brief
vendor/         JiuwenSwarm clone (gitignored, pinned in setup.sh)
.jw/            JiuwenSwarm runtime state (gitignored)
```
