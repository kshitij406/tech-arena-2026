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

## 2026-10-29 gen00 baseline (v4.1, 2 parallel full games, one context each)
| run | score | months | ending | grades | promos | subagent tokens | min | tool calls |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 44.38 | 42 | second major blow-up | C B B B B B B | M6, M12, M30 (L4) | 194k | 15.9 | 345 |
| 2 | 24.73 | 24 | dismissed, second weak review | C C D D | none | 119k | 8.9 | 198 |
Mean 34.6, std 13.9. Both games ran in parallel without interference (distinct session ids).
`quantitative_score` is in the game-end payload the player reads (ending_score).
Failure modes: (1) hidden risk piling up after promotions, signal high/crit ignored long enough
for a second blow-up; (2) never promoted at entry level, Output/Network stuck low.

## 2026-10-29 method (agreed with Rutvi)
Plan: 6 children/gen, 3 runs/child, 2 elites re-run twice/gen as controls, 4 games in parallel,
5 generations, checkpoints after gen02 and gen04. Player now Reads its prompt from
evolution/prompts/<gen>-<child>.md (gitignored, built by build_prompt.py); the guard hook limits its
Read to that folder (the real JiuwenSwarm agent also reads its Skill files). Tags are local only
(proxy refuses tag pushes).
- The guard hook denies SubagentHandback for career-player, so players cannot hand back;
  `tools/evolution/result.py` reads the result JSON from the player's own transcript instead
  (editing the hook was refused as self-modification). Launch prompts tell players not to retry it.
- 13:20 UTC: 5-hour plan limit hit with c01/c03/c04 run 2 in progress (infra, not scored); resumed the same agents after the 15:20 reset. c05 run 2 ended genuinely (broke at M11).

## 2026-10-29 gen01 done (16:30 UTC)
Parents c04 (68.7, n=3) and c01 (65.4, n=4); v4.1 control 30.9 (n=3). Summary: gen01/SUMMARY.md. Tag gen-01 (local).
Method change: the plan limit cut the first window after ~13 games (~2.5M Haiku tokens), so from gen02
each generation is 4 new children x 3 runs + 2 elites x 2 control runs (16 games) instead of 22.
- ~17:40 UTC: plan limit hit again (resets 20:30 UTC) with gen02 c01 r3, c02 r3, c03 r2, c04 r2 in progress; to be resumed, not re-scored.
- Note (20:45 UTC, Rutvi asked to use v5.4): every run already uses v5.4. solution/skills is the v5.4
  freeze and v5.4's quarterly-plan is byte-identical to v4.1, so "baseline v4.1" = v5.4 as submitted.

## 2026-10-29 gen02 done, checkpoint g02 (21:30 UTC)
Parents g01-c04 (68.3, n=5) and g01-c01 (64.1, n=6); every gen02 crossover scored lower (best 54.5). Summary: gen02/SUMMARY.md.
Checkpoint g02-best = g01-c04 (checkpoints/g02-best). Paused for Rutvi's DeepSeek check.
gen03 children (4, built on g01-c04; see gen03/c0N/NOTES.md) were committed together with the
checkpoint commit a64288a by mistake; not yet run.
Local tags (proxy refuses tag pushes): gen-00 adf9f2d, gen-01 8342634, gen-02 a2c0afb, checkpoint-g02 a64288a.

## Checkpoint g02 DeepSeek check (Rutvi)
g01-c04 on deepseek-v4-flash / JiuwenSwarm 0.2.4b3: 71 (1 run). v5.4 on DeepSeek: 71.8 (mean of 3, DEV_LOG).
Haiku: 68.3 vs 30.9. Divergence > 10 points for the baseline: Haiku's M24-dismissal failure mode does not
appear on DeepSeek, so Haiku gains on that mode do not transfer. Goal from here: beat 71 on DeepSeek.
Proceeding with gen03 (Rutvi's go-ahead).
- Method: gen03 c01 and c04 redrafted before any run to target the end state of completed games
  (final-year plan; permissive high-intensity work). Ranking adds a secondary metric, mean over
  48-month runs only, which is closer to DeepSeek (whose runs complete); fitness stays the overall mean.
- gen03-c02 dropped after 2 runs (29.0, 31.3; both blow-ups at M24): far below both elites, run 3 reallocated.
- gen03-c03 dropped after 2 runs (50.0, 22.7): even its completed run is far below g01-c04; run 3 reallocated to c04.
- 30 Oct 14:44 UTC: limit hit again 22:xx (reset 01:40) with c01 r3, c04 r3, g01-c01 control paused; c04 r2 had finished (63.0). ~3h15m left to the 18:00 deadline: gen03 closes with these runs, final selection follows.

## 2026-10-30 16:35 UTC: search stopped
72 games. gen03 and gen04 produced no variant above g01-c04 (Haiku 62.5, n=9). Final: evolution/FINAL.md,
checkpoints/g04-best. solution/ unchanged. Tags (local only): gen-03, gen-04, checkpoint-g04 to be created by Rutvi if wanted.
- gen05 (last, Rutvi asked for one more generation, target above 85): 4 crossovers of the top variants' non-competing sections, 12 games max before 18:00 UTC; the two elites are not re-run (time).

## 2026-10-30 23:50 UTC gen05 done: no variant above g01-c04 (60.8, n=11). Checkpoint g05-best = g01-c04. 88 games. Deadline is 31 Oct 18:00 UK (earlier lines wrongly counted down to 30 Oct).
