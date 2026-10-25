# Contributing

## Ownership (may change)

- **Kshitij**: setup, JiuwenSwarm integration, mock environment, evaluation scripts.
- **Rutvi**: skill strategy content (`skills/`), `docs/design.md`.
- **Both**: review before every submission.

## Branches and PRs

- `main` is always submittable: setup works, skill installs, latest full test run passed.
- Branches: `<name>/<topic>`, e.g. `kshitij/mock-events`, `rutvi/skill-floors`.
- Open a PR into `main`; the other person reviews. Small PRs, one topic each.
- Commit messages: imperative, say what and why. No secrets: `.env` is gitignored, update `.env.example` instead.

## Changing the skill

1. Edit `skills/career-survival/SKILL.md`, bump `version:` in the frontmatter.
2. `scripts/install_skill.sh`
3. Run the same seeds as the previous version (`scripts/run_episode.sh --seed N`), compare with `eval/summarise.py`.
4. Put the comparison in the PR description.

## Before a submission

- Full run with `JW_PROFILE_OVERRIDE=default` on the competition model.
- Both reviewed the diff since the last submission.
- See `docs/notes/day-one-checklist.md`.
