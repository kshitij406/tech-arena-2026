# Final result of the quarterly-plan evolution (stopped 30 Oct 2026 16:35 UTC)

72 Haiku games, 4 generations plus controls, about 14M subagent tokens, about 16 hours of game time
(run 4 at a time). Players: Claude Haiku via Claude Code on the official engine MCP server (dev split).
Fitness: mean quantitative_score. `solution/` is untouched (still v5.4).

## Final best variant
`evolution/checkpoints/g04-best/SKILL.md` = g01-c04, v5.4's quarterly-plan with two line changes:
1. Buy at least one Network maintenance every quarter (v5.4: only never two quarters in a row without it).
2. After the first promotion, also Repair a key relationship when Network has been the weakest growth stat
   at two quarter ends in a row.

Haiku: 62.5 mean over 9 games (66.6 over the 8 that finished), v5.4 30.9 over 3. DeepSeek: 71 (1 run) vs 71.8
for v5.4. Adopting it into solution/ is NOT supported by the DeepSeek evidence yet; it needs repeated DeepSeek runs.

## What helped, what did not (Haiku)
- Helped: a Network point every quarter (Haiku's main failure, no promotion by M24 with Network at 1-2).
- Neutral or worse once stacked: clearing hidden risk earlier (Risk-first, 57.8 over 7), Output first in the deadline
  quarter (57.9 over 4), high-intensity work once per cycle (58.7 over 7).
- Hurt: Skill learning only when lagging or paired with Network (48.0, 36.4), shorter rewrite (46.0), last-year plan (47.1),
  wider risk trigger below the top-up (30.2), pre-promotion rescue and Output-point rules (49.3, 49.4; both together 25.3).
- Stacking the two best parents' changes lost (gen02: best 54.5), because Risk-first competes with the deadline
  top-up for Energy.
- Haiku dismissals at M24 (C C D D, no promotion) are mostly noise-driven: the same Skill produced 18 and 71.

## Caveat for the report
Haiku and DeepSeek disagree on the baseline (v5.4: 30.9 Haiku vs 71.8 DeepSeek). Haiku rankings show which edits
avoid Haiku's own failure mode; they are weak evidence for DeepSeek.

## Draft paragraph for design/decision_report.md
We tuned the quarterly-plan Skill with an evolutionary search. Starting from v5.4's quarterly-plan, we generated
single- and two-axis mutations (priority order of Energy rules, Network cadence, hidden-risk handling, growth default,
pre-promotion policy, final-year wind-down, concision), played each three or more times, ranked by mean score, kept two
parents per generation and combined them section by section. Local testing used Claude Haiku through Claude Code as
a proxy player on the official career-emulator MCP server (dev split); 72 games over four generations. Checkpoints were
verified by running the selected Skill on deepseek-v4-flash with JiuwenSwarm 0.2.4b3. Haiku and DeepSeek disagreed
strongly on the baseline, so Haiku scores were used only as relative rankings. The Skills contain no event-specific
rules; all mutations changed priorities, sequencing or conditions, not tuned numbers.
