# Development log

Every version change, the log evidence behind it, and the result. Input for the video (question 2) and the design docs.

## Spend

| Date | Run / activity | Tokens | Est. cost (USD) | Running total (USD) |
| --- | --- | --- | --- | --- |
| 2026-10-26 | Discovery: manual dev game through MCP, no model | 0 | 0.00 | 0.00 |

Budget: USD 50 total. Price basis (OpenRouter list, 2026-10-26): deepseek-v4-flash USD 0.05/M input, 0.45/M output. Estimate before measuring: about USD 2 to 3 per full run.

## Runs

| Version | Date | Change | Survived (months) | quantitative_score | Dimensions | Failure cause | Tokens/month | Cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Versions

### v0 (preliminary, 2026-10-26)

Four Skills: `career-run-loop`, `state-assessment`, `event-choice`, `quarterly-plan` (+ `reference/public_rules.md`). No scripts. Built from the public docs and Phase 0 discovery (`DISCOVERY.md`), not yet run with a model.

Design decisions taken from discovery evidence:
- `take_action` returns no state, so two calls per decision; one game call per turn because JiuwenSwarm runs same-turn tool calls in parallel.
- No history compression at the model's 1M context, so terse reasoning, short notes, no full-log reads, Skills loaded once.
- Quarterly phases show exact effects in `observe`, so the Skills carry no magnitudes and tell the agent to read them.
- Notes return through `check_latest_logs`, so they double as recovery memory.
- First review in the manual game gave a weak grade together with a promotion, and promotion lowered visible stats: added the weak-grade alarm and the re-baseline rule.

### Overnight 2026-10-26 (no paid runs, USD 0 spent)

Decisions taken without the user (asleep), with reasons:

1. **Team name `PHP Security`** in `solution/manifest.json`. The overnight brief said "team PHP", but the user's latest explicit correction was "PHP Security". Change it in one place if wrong.
2. **Test bot** (`tools/bot/`): plays dev games through the official MCP server only. Random story choices died within about 7 months in every policy (mostly trust crises), which hid any difference between quarterly policies. So the bot got (a) a keyword heuristic for story options and then (b) a learned option table: visible effects read from `check_latest_logs`, risk credit from changes in the monthly risk remark. The learned table memorises the dev dataset. That is acceptable **only** inside the bot, whose job is to isolate quarterly strategy. It never goes near `solution/`. Policy experiments use a frozen copy (`kb_snapshot1.json`) so every policy faces the same story choices.
3. **Game logging system** (`tools/gamelog/`, user request): one record schema for agent, bot and manual games, built from the engine's session log (same content as `logs://`) plus runner outputs. `gamelogs/` is gitignored because it holds dev text. Wrappers: `tools/play_manual.sh`, `tools/play_agent.sh`. Subagent `.claude/agents/game-analyst.md` for future analysis.
4. **Run analyser** `tools/analyze_run.py`, tested on a synthetic runner-format folder (`tools/bot/fake_run.py`), since no real agent run exists yet.
5. **`make setup` run** and the official install step checked without starting a game: all four Skills install, and the manifest instruction lands in `IDENTITY.md`.
6. **Skills v1** (see "v1" below), validated with the official command. The only failure is the empty `presentation.mp4`.

### v1 (solution/, 2026-10-26)

Changes from v0, with the evidence behind each (details in `MECHANICS.md`):

| Change | Evidence |
| --- | --- |
| Hidden-risk ledger in every note (`R`, signal, incidents `B`); much more caution after the first incident | Trust crisis (second serious incident) was the most common ending in bot games; risk builds mainly through story choices; the monthly remarks track it but not always in time |
| Opening year: no 2-point Health or Dignity costs; protect Health in story choices before the first quarter end | Many early deaths were Health collapses in the first quarter, before any recovery action exists |
| Reviews as deadlines: build quarter then deadline quarter; leave the entry level by the 1st or 2nd review | Every entry-level review grade was weak; dismissals came from weak grades in a row while stuck at the entry level |
| Rebuild Output and Network straight after a promotion | Promotions coincided with drops in visible stats (Network most often) |
| Apply for a key project as the default main action; mentorship only when Skill lags | Mentorship-default policy had more D grades and dismissals |
| High-intensity work narrowed to PUSH, after month 12, zero risk, not twice running | Output-push policy had the most trust crises among sensible policies |
| Fixed note schema with `nextRev` and risk fields | Needed for recovery after context loss and for the run analyser |
| Fixed a logic bug: "review within two quarter ends" was true every quarter; replaced with build and deadline quarters | Found while encoding the Skill rules as a bot policy (`skillv1`) |
