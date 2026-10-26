# JiuwenSwarm notes

Read from JiuwenSwarm source at `fd8f735c` (package 0.2.5b1, 2026-10-24) during our pre-release setup, **not** the competition's 0.2.4b3. Behaviour checked on 0.2.4b3 is in `DISCOVERY.md` §3; treat everything here as a lead to verify there.

## Run and state

- State lives in `$JIUWENSWARM_HOME/.jiuwenswarm` (default `~/.jiuwenswarm`). Importing any `jiuwenswarm` module creates `~/.jiuwenswarm/agent/.logs/` unless `JIUWENSWARM_HOME` is set.
- `jiuwenswarm-init` without a TTY silently picks `preferred_language: zh`.
- Headless entry point: `jiuwenswarm-process "task" --mode agent.work.normal --timeout N`. Non-interactive mode supports only single-agent modes, not plan or team.
- Machine protocol: `jiuwenswarm-process --run-json FILE|-` takes one JSON request (`schema_version: "0.1"`, `type: run`, `input`, optional `mode`, `mcp`, `skills`, `max_turns`, `timeout_seconds`). Output is JSONL events; the final `result` record has `status`, `output` and `usage`.

## Model configuration

- `config.yaml` → `models.defaults[0].model_client_config` uses `${API_BASE}`, `${API_KEY}`, `${MODEL_NAME}`, `${MODEL_PROVIDER}`, `${ENDPOINT_PROFILE:-openai}`, loaded from `<config>/.env` with `override=True`, so shell variables cannot override `.env` values. In the competition setup that file is written by `make setup` from `vendor/techarena-career-sim/.env`.
- `MODEL_PROVIDER` is the protocol (`OpenAI` or `Anthropic`); the vendor dialect goes in `ENDPOINT_PROFILE`.
- JiuwenSwarm assumes a 256K context window unless `models.defaults[0].model_config_obj.context_window` is set; it drives context compression.

## Skills

- Skill = folder with `SKILL.md` (frontmatter with at least `name` and `description`), optional `references/`, `scripts/`, under `<workspace>/agent/workspace/skills/<name>/`. A plain copy is enough.
- `react.skill_mode: all` (default): every installed Skill's name and description is injected into the system prompt; the model loads a Skill with `skill_tool`.
- Team skills (`kind: team-skill` / `swarm-skill`) are also listed in single-agent prompts; non-interactive process CLI rejects team mode.

## MCP servers

- Process CLI and web do not attach `mcp.servers` from config.yaml at init (`interface_deep.py`); the run request's `mcp` field names them.
- **MCP tools are deferred** under the default `progressive_tool_enabled: true`: named `mcp_<server>_<tool>`, listed under "Deferred tools available through tool_search", loaded with `tool_search` before use. The `career-run-loop` Skill tells the agent this.

## Prompt size (0.2.5b1, default config)

About 22k tokens before the task (system ~6.6k, tools ~15.5k, tiktoken cl100k_base, so a lower bound). Switches that shrink it: `react.subagent_runtime.enabled: false`, `memory.engine: none`. The competition runs the default config, so we do not change them.
