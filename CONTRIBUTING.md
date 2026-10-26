# Contributing

## Ownership (may change)

- **Kshitij**: setup, JiuwenSwarm integration, bot and analysis tools.
- **Rutvi**: skill strategy content (`solution/skills/`), design docs (`solution/design/`).
- **Both**: review before every submission.

## Branches and PRs

- `main` is always submittable: setup works, skill installs, latest full test run passed.
- Branches: `<name>/<topic>`, e.g. `kshitij/mock-events`, `rutvi/skill-floors`.
- Open a PR into `main`; the other person reviews. Small PRs, one topic each.
- Commit messages: imperative, say what and why. No secrets: the API key goes only in `vendor/techarena-career-sim/.env` (gitignored).

## Changing a Skill

1. Edit `solution/skills/<name>/SKILL.md`; keep `solution/design/*` consistent.
2. `python3 tools/devtext_scan.py solution` must be clean; `uv run python -m career_sim_runner validate --submission solution` (in `vendor/techarena-career-sim`).
3. For quarterly rule changes, benchmark the bot policy first (`tools/bot/experiments.py`); for anything else, paid runs per `RUN_PLAN.md`.
4. Log the change and its evidence in `DEV_LOG.md`.

## Before a submission

- Full run with the official `make play` setup on the competition model.
- Both reviewed the diff since the last submission.
- See `RUN_PLAN.md` (dates, runs, budget).
