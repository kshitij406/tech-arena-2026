# Evolution log: quarterly-plan

Evolutionary search over the `quarterly-plan` Skill, starting from v4.1 (identical to the
quarterly-plan in today's solution/, v5.4; only the other Skills changed after v4.1).
Players: `career-player` subagents (Claude Haiku, Claude plan, no API key) on the official
`career-emulator-engine-mcp` server over stdio (`.mcp.json` -> `tools/mcp_server.sh`,
same server settings as the runner's `make setup`, dev split). Scores are relative rankings only;
checkpoints are verified by Kshitij on deepseek-v4-flash / JiuwenSwarm 0.2.4b3.

Prompt: `tools/evolution/build_prompt.py VARIANT` = manifest instruction + every Skill in
solution/skills/ with quarterly-plan swapped for the variant. Identical for every variant.
Fitness = mean `quantitative_score`.

## 2026-10-29 Phase 0
- Cloud container had no vendor/: cloned the participation repo, `make sync` (uv sync),
  `career-emulator-engine update --source distribution --split dev`.
- `.mcp.json` replaced its machine-specific path with `tools/mcp_server.sh` (repo-relative,
  bootstraps vendor/ if missing). Stdio probe lists the five tools.
- MCP servers and agent types load at session start: session restart needed before baseline.
