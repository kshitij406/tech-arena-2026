# JiuwenSwarm notes

Verified against `vendor/jiuwenswarm` @ `fd8f735c` (package `workswarm` 0.2.5b1, 2026-10-24).

## Install and run

- Python `>=3.11,<3.14`. We use 3.12 and `uv sync --frozen` against its `uv.lock` (exact pins), into the project `.venv`.
- State lives in `$JIUWENSWARM_HOME/.jiuwenswarm` (default `~/.jiuwenswarm`). We set `JIUWENSWARM_HOME=<repo>/.jw` so everything stays in the project. `JIUWENSWARM_DATA_DIR` does **not** work for `jiuwenswarm-init` (init only reads `JIUWENSWARM_HOME`).
- `jiuwenswarm-init` without a TTY silently picks `preferred_language: zh`. `setup.sh` switches it to `en`.
- Headless entry point: `jiuwenswarm-process "task" --mode agent.work.normal --timeout N [--show-tools]`. It starts its own runtime, no gateway or web UI needed. Non-interactive mode supports only single-agent modes (`agent.work.normal`, `agent.code.normal`), not plan or team.
- Web UI: `jiuwenswarm-start`, then http://localhost:5173. Not used yet.
- Wrapper: `scripts/jw.sh <command> [args]` sets `JIUWENSWARM_HOME` and runs from `.venv/bin`.

## Model configuration

- `config/config.yaml` → `models.defaults[0].model_client_config` uses `${API_BASE}`, `${API_KEY}`, `${MODEL_NAME}`, `${MODEL_PROVIDER}`, `${ENDPOINT_PROFILE:-openai}`.
- These are loaded from `<config>/.env` with `override=True` (`common/utils.py:get_env_file`, `app.py`). We symlink that file to the repo `.env`. Editing `.env` switches provider, no code changes.
- `MODEL_PROVIDER` is the protocol: `OpenAI` or `Anthropic`. Vendor dialect goes in `ENDPOINT_PROFILE` (`openai`, `ollama`, `deepseek`, `openrouter`, `siliconflow`, `dashscope`, `vllm`, ...). Defined in `openjiuwen/core/foundation/llm/utils/endpoint_profiles.py`. The `ollama` profile only sets a default base URL.
- JiuwenSwarm assumes a 256K context window unless `context_window` is set under `model_config_obj` in config.yaml.

## Ollama gotchas (local dev)

- Ollama's OpenAI-compatible endpoint cannot set `num_ctx` per request. Set it server-side with `OLLAMA_CONTEXT_LENGTH` (not `OLLAMA_NUM_CTX`, which Ollama ignores). Default without it: 4096, and the prompt gets silently truncated (`truncated = 1` in the Ollama log).
- `qwen3:8b` tool calling works through Ollama directly (tested with curl).

## Skills

- Skill = folder with `SKILL.md` (YAML frontmatter with at least `name` and `description`), optional `references/`, `scripts/`.
- Location: `<workspace>/agent/workspace/skills/<name>/`. Manual copy works. Web-UI local import rejects symlinks, so `install_skill.sh` copies.
- Built-in skills are seeded there by `jiuwenswarm-init` and tracked in `skills_state.json`.
- Discovery/trigger mechanism: see "Prompt size" section once filled in.

## MCP servers

TBD (docs/en/MCPConfiguration.md).

## Open questions

- Does Huawei evaluate with default JiuwenSwarm config (all built-in tools and skills on)? Assume yes.
- Which JiuwenSwarm version will the evaluation use? We pin `fd8f735c`.
