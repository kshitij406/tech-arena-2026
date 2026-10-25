# JiuwenSwarm notes

Verified against `vendor/jiuwenswarm` @ `fd8f735c` (package `workswarm` 0.2.5b1, 2026-10-24).

## Install and run

- Python `>=3.11,<3.14`. We use 3.12 and `uv sync --frozen` against its `uv.lock` (exact pins), into the project `.venv`.
- State lives in `$JIUWENSWARM_HOME/.jiuwenswarm` (default `~/.jiuwenswarm`). We set `JIUWENSWARM_HOME=<repo>/.jw` so everything stays in the project. `JIUWENSWARM_DATA_DIR` does **not** work for `jiuwenswarm-init` (init only reads `JIUWENSWARM_HOME`).
- Importing any `jiuwenswarm` module (even in a one-off Python snippet) creates `~/.jiuwenswarm/agent/.logs/` unless `JIUWENSWARM_HOME` is set. Use `scripts/jw.sh` or export `JIUWENSWARM_HOME=<repo>/.jw` first.
- `jiuwenswarm-init` without a TTY silently picks `preferred_language: zh`. `setup.sh` switches it to `en`.
- Headless entry point: `jiuwenswarm-process "task" --mode agent.work.normal --timeout N [--show-tools]`. It starts its own runtime, no gateway or web UI needed. Non-interactive mode supports only single-agent modes (`agent.work.normal`, `agent.code.normal`), not plan or team.
- Web UI: `jiuwenswarm-start`, then http://localhost:5173. Not used yet.
- Machine protocol: `jiuwenswarm-process --run-json FILE|-` takes one JSON request (`schema_version: "0.1"`, `type: run`, `input`, optional `mode`, `mcp`, `skills`, `max_turns`, `timeout_seconds`, `workspace`, `agent`). Output is JSONL events; the final `result` record has `status`, `output` and `usage` (input/output tokens). `scripts/make_request.py` builds requests. Docs: `docs/en/Process_CLI_Machine.md`.
- Wrapper: `scripts/jw.sh <command> [args]` sets `JIUWENSWARM_HOME`, rebuilds `config.yaml` (see Profiles), runs from `.venv/bin`.

## Model configuration

- `config/config.yaml` → `models.defaults[0].model_client_config` uses `${API_BASE}`, `${API_KEY}`, `${MODEL_NAME}`, `${MODEL_PROVIDER}`, `${ENDPOINT_PROFILE:-openai}`.
- These are loaded from `<config>/.env` with `override=True` (`common/utils.py:get_env_file`, `app.py`). We symlink that file to the repo `.env`. Editing `.env` switches provider, no code changes.
- `MODEL_PROVIDER` is the protocol: `OpenAI` or `Anthropic`. Vendor dialect goes in `ENDPOINT_PROFILE` (`openai`, `ollama`, `deepseek`, `openrouter`, `siliconflow`, `dashscope`, `vllm`, ...). Defined in `openjiuwen/core/foundation/llm/utils/endpoint_profiles.py`. The `ollama` profile only sets a default base URL.
- JiuwenSwarm assumes a 256K context window unless `models.defaults[0].model_config_obj.context_window` is set. It drives context compression, so with a 32k local model it must be set, or long episodes overflow and Ollama truncates silently. We set it from `MODEL_CONTEXT_WINDOW` in `.env` (verified: usage event reports `context_window_tokens: 32768`).
- `.env` is loaded with `override=True`, so shell env vars cannot override `.env` values for JiuwenSwarm.

## Ollama gotchas (local dev)

- Ollama's OpenAI-compatible endpoint cannot set `num_ctx` per request. Set it server-side with `OLLAMA_CONTEXT_LENGTH` (not `OLLAMA_NUM_CTX`, which Ollama ignores). Default without it: 4096, and the prompt gets silently truncated (`truncated = 1` in the Ollama log).
- `qwen3:8b` tool calling works through Ollama directly (tested with curl).

## Skills

- Skill = folder with `SKILL.md` (YAML frontmatter with at least `name` and `description`), optional `references/`, `scripts/`.
- Location: `<workspace>/agent/workspace/skills/<name>/`. Manual copy works. Web-UI local import rejects symlinks, so `install_skill.sh` copies.
- Built-in skills are seeded there by `jiuwenswarm-init` and tracked in `skills_state.json`.
- `react.skill_mode: all` (default): every installed skill's name and description is injected into the system prompt ("# Skills" section, ~1.5k tokens with the 14 built-ins). The model picks a skill by description and loads it with `skill_tool`. `auto_list` mode (or `symphony.skill_retrieval.enabled` / env `SYMPHONY_SKILL_RETRIEVAL_ENABLED`) switches to retrieval instead.
- A run request can also preselect skills via the `skills` field (not tested yet).
- A plain copy into the skills dir is enough: the skill appears in the prompt without a `skills_state.json` entry (verified with the probe).
- Team skills: `kind: team-skill` (docs) or `swarm-skill` (canonical in `server/runtime/skill/skill_type.py`, `team-skill` is an alias). `detect_skill_type` returns `swarm_skill` for our draft. Team skills are also listed in the single-agent prompt, so `install_skill.sh` skips `*-swarm` by default. Non-interactive process CLI rejects team mode; running a team skill needs the web UI (`jiuwenswarm-start`) or the interactive TUI.

## MCP servers

- Config: `mcp.servers` in config.yaml (stdio / sse / streamable-http), see `docs/en/MCPConfiguration.md`. We add servers with overlays in `config/mcp/<name>.yaml`, selected by `JW_MCP` in `.env`.
- **Process CLI and web do not load config.yaml MCP servers at init** (`server/runtime/agent_adapter/interface_deep.py`, `_channel_id not in {"web", "process_cli"}`). For process CLI, name them in the run request's `mcp` field. `make_request.py --mcp <overlay>` does this.
- **MCP tools are deferred** under the default `progressive_tool_enabled: true`. They are named `mcp_<server>_<tool>` (e.g. `mcp_career-sim_get_status`), listed by name and short description under "Deferred tools available through tool_search" in the system prompt, and must be loaded via `tool_search` then called (or via `tool_call`). The skill must tell the agent this.
- The stdio server is started by JiuwenSwarm as a subprocess. Whether it passes our env through is unverified; our mock reads its episode settings from a file instead.

## Prompt size and profiles

Measured with `eval/measure_prompt.sh <profile> [mcp]` (stub server, tiktoken cl100k_base, approximate for Qwen). Trivial task, `--run-json`, `agent.work.normal`, commit `fd8f735c`:

| Profile | No MCP | Mock MCP | Direct tools |
| --- | --- | --- | --- |
| default | ~22.3k (system 6.6k, tools 15.5k) | ~22.4k | 26 |
| lean | ~16.7k (system 5.5k, tools 10.9k) | ~16.8k | 15 |

Ollama's own count for the default prompt was higher (it overflowed 16k), so treat these as lower bounds.

Switches found in source (lean = `config/profiles/lean.yaml`):
- `react.subagent_runtime.enabled` (default true): six `subagent_*` tools + prompt section. Off in lean.
- `react.subagents.<name>.enabled`: which subagents `task_tool` offers when the runtime is off. All off in lean.
- `memory.engine` (default `${MEMORY_ENGINE:-builtin}`): `none` drops the five memory tools and prompt section. Lean.
- `todo_*` tools: no switch. Registered unconditionally in agent mode (`interface_deep.py`, `_update_agent_rails`).
- `progressive_tool_enabled` (default true): deferred tools behind `tool_search`/`tool_call`. Left on in lean, to keep the MCP behaviour the same as default.
- Top-level `tools: [todo, skill]` did not change the tool list.
- A run request's `agent.tools` can whitelist exact tool names. Not used: changes behaviour too far from default.

## Open questions

- Does Huawei evaluate with default JiuwenSwarm config (all built-in tools and skills on)? Assume yes.
- Which JiuwenSwarm version will the evaluation use? We pin `fd8f735c`.
- Will the real MCP tools also be deferred (progressive tools on)? Likely, if they use default config.
- Does the evaluation run through process CLI, web, or something else? This changes how MCP servers attach.
- How is a 48-month episode driven: one long agent run, or one run per month? Unknown until the brief.
