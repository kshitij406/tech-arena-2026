# Paid runs: how each version was tested

Team PHP Security. Every Skill version below was played end to end by the competition agent (JiuwenSwarm 0.2.4b3, DeepSeek) on the local dev runner, one run at a time. A version had to complete its runs and beat the current best on the mean before it could replace it. Versions that failed early were dropped without spending more. Runs were also stopped early by our own watchdog when tokens or cost were heading over our limits; those runs have no score and are marked "stopped".

Scores are the runner's `quantitative_score` (0 to 100). Tokens per month = total model tokens ÷ months played (the token-efficiency measure).

## By version

| Version | What changed | Runs (score) | Mean of completed runs | Tokens per month | Decision |
| --- | --- | --- | --- | --- | --- |
| v4.1 | Procedural Skills: modes, review calendar, hidden-risk ledger, one-point Energy actions first | 72.29, 60.90, 56.59, 71.84 | **65.41** (4 of 4 completed) | 1.42M to 1.56M | **Round 1 submission** |
| v4.2 | Wording fixes: explicit deadline quarter, mode slot in the note, no early turn end, one more risk cue | 47.43, 66.62; two more stopped | 57.03 | 1.30M to 1.64M | Dropped |
| v4.3 | v4.2 plus a reply-length cap | 55.12 | 55.12 | 1.43M | Dropped: the cap had no effect |
| v4.4 | No recovery mode on a weak grade | 22.25 (ended at month 24) | none | 0.90M | Dropped: a risk build-up ended the run |
| v4.7 | v4.4 plus a risk safety net | 17.73 (ended at month 23) | none | 0.85M | Dropped |
| scripts-v5 | Quarter plans from a planner script the agent calls | 20.40 (ended at month 24) | none | 0.90M | Dropped: the agent ran the script correctly, but story choices before the first review cost the promotion |
| v5.2 | Boundary cue and a pre-review window | 64.92 | 64.92 | 1.49M | Replaced by v5.4 |
| **v5.4** | First review dated from the start, numeric pre-review window | 65.66, 76.88, 72.96; one stopped by an over-strict watchdog rule | **71.83** (3 completed) | 0.94M to 1.56M | **Round 2 submission** |
| v6.2 | Skill learning at the level limit, risk duty, trend fields in the note | 59.48; three stopped on token or cost projections | 59.48 | 1.41M | Dropped: promoted at the first review in 1 of 4 runs |
| v7.3 | Compact Skills built around one focus stat per quarter | 63.02 | 63.02 | 1.25M | Not adopted |
| v7.4 | v7.3 plus a Network cue | 26.51 (ended at month 8) | none | 0.49M | Dropped: one money-costing story choice at very low Wealth |
| v4.1 + quarterly variant | A team member's evolved quarterly plan on v4.1 | 55.78 | 55.78 | 1.53M | Not adopted: weak risk control |
| v5.4 + quarterly variant | The same evolved quarterly plan on v5.4 | 70.81, 58.60 | 64.71 | 1.00M to 1.32M | Not adopted: below v5.4 |
| v8 | v5.4 plus a money filter, an Output guard before the first review and end-of-game spending | 60.80; one stopped | 60.80 | 1.15M | Not adopted: below v5.4 |

## What the runs taught us

- **The first review decides the run.** In every run that missed the first promotion, two or more story choices before the first review had cost Output. That is why v5.4 marks a pre-review window and avoids such choices inside it.
- **Same Skills, wide spread.** v5.4 scored between 65.66 and 76.88 with no change, so we judge a version on the mean of several runs, never on one.
- **Most token cost is the history the agent resends.** Input is over 99% of tokens. Tokens per month track how long the agent thinks before each action: about 600 output tokens per action gave about 1.45M per month, and about 200 gave about 1.0M with the same Skills. Our token rules therefore target thinking and reply length, not the number of game calls, which the game protocol fixes (one `observe` and one `take_action` per decision).
- **Small, tested changes beat rewrites.** The two largest rewrites (v6.2, v7.x) used fewer tokens but lost levels, and both scored below the version they were meant to replace.
