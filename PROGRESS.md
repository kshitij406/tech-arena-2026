# Overnight progress

Last update: **2026-10-26 01:56** (UTC). Games recorded: **1745 / 1745**.

| Policy | Recorded / target | Timeout or error |
| --- | --- | --- |
| safe | 100 / 100 | 0 |
| mentor | 100 / 100 | 0 |
| skill | 100 / 100 | 0 |
| push | 100 / 100 | 0 |
| report | 100 / 100 | 0 |
| defuse | 100 / 100 | 0 |
| laylow | 100 / 100 | 0 |
| adaptive | 100 / 100 | 0 |
| skillv1 | 100 / 100 | 0 |
| skill_laylow | 100 / 100 | 0 |
| alt | 100 / 100 | 0 |
| alt2 | 100 / 100 | 0 |
| skillv2 | 100 / 100 | 0 |
| skillv3 | 100 / 100 | 0 |
| skillv4 | 100 / 100 | 0 |
| skillv5 | 100 / 100 | 0 |
| skillv6 | 100 / 100 | 0 |
| greedy | 45 / 45 | 0 |

Experiment 2 (robustness, keyword story choices): 640 / 640 games ({'skill': 80, 'laylow': 80, 'skillv2': 80, 'safe': 80, 'skillv1': 80, 'report': 80, 'skillv4': 80, 'skillv6': 80}).

Last checkpoint git: checkpoint commit 2026-10-26 01:56 (the push result is in tools/bot/runs/exp1/runner.log)

## Resume after a crash or freeze

```bash
cd ~/TechArena && tools/bot/resume.sh          # kills orphans, resumes games, regenerates analysis
```

It skips every game already in `tools/bot/runs/exp1/results.jsonl`; at most the games in progress at the crash are replayed.

## For a new Claude session

1. Read `MORNING.md` if it exists; otherwise this file, then `DEV_LOG.md` (overnight section) and `MECHANICS_DRAFT.md`.
2. When all games are recorded, curate `MECHANICS.md` from `MECHANICS_DRAFT.md` (keep confidence and game counts per conclusion; separate event-caused from quarterly-caused endings).
3. Compare policies on "Score excl. event-caused" and completion. If a policy beats `skillv1` (our Skill rules) clearly, adjust `solution/skills/quarterly-plan/SKILL.md` as general strategy only (no dev numbers or text), keep `solution/design/*` consistent, validate, and log the change in `DEV_LOG.md`.
4. Write `MORNING.md` (summary, Skill changes, what is ready, decisions needed).
Rules: never read package internals, `.data` files or any sqlite file; never use the competition API key.
