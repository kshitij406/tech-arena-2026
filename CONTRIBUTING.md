# Contributing

Issues and pull requests are welcome. Use one topic per pull request.

## Changing a Skill

1. Edit `solution/skills/<name>/SKILL.md` and keep `solution/design/` consistent with it.
2. Keep Skills generic. Do not add development-dataset text, numbers or month schedules. Check with:
   ```bash
   python3 tools/devtext_scan.py solution
   ```
3. Validate the package from the participation repo:
   ```bash
   cd vendor/techarena-career-sim && uv run python -m career_sim_runner validate --submission solution
   ```
4. Test quarterly rules on the bot first (`tools/bot/experiments.py`). Agent runs cost credit and tokens, and token efficiency is scored, so keep Skills short.
5. Record the change and its evidence in `docs/dev-log.md`.

## Ground rules

- Use only the simulation's CLI and its five MCP tools. Never read engine or dataset package internals, `.data` files or the simulation database.
- Never commit an API key. It belongs only in `vendor/techarena-career-sim/.env`, which is gitignored.
