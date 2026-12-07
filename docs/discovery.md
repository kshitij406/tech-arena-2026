# Discovery (Phase 0)

Date: 2026-10-26. Sources: official docs (`docs/` in the participation repo), the participation repo `RAI-Internal/techarena-career-sim` @ `00b084a` (cloned to `vendor/techarena-career-sim`, gitignored), JiuwenSwarm `0.2.4b3` source as installed by `make sync`, and one manual dev game driven through the official MCP server (`career-emulator-engine-mcp`, engine 1.0.6, data 1.0.8) with a plain MCP client.

Rule kept: no engine or dataset package internals were read. Everything below about the game comes from the five MCP tools, the `logs://` resource, CLI `--help`, and the runner (`career_sim_runner`, which is the organisers' harness, not the simulation).

This file records formats and mechanics only. No event titles, event text or observed magnitudes go into Skills or design docs.

## 1. The game interface

### `new_game()`

Returns `{"session_id": "<32 hex>"}`. With `--competition` (`-c`) the server allows only one new game per server process, so a second call will fail in official runs.

### `observe(session_id)`

Compact JSON, about 0.8 to 1 KB for a story event (~250 tokens) and about 2.5 to 3 KB for the quarterly phases (~800 tokens):

```json
{
  "current_state": {
    "time": {"current_month": 4, "current_quarter": 2, "current_year": 1},
    "status": {"health": 7, "dignity": 10, "skill": 13, "network": 4, "level": "L1",
               "duration_in_level": 4, "output": 8, "wealth": 1, "energy": 0},
    "simulation_flags": {"alive": true, "failed": false, "failure_reason": null},
    "session_id": "...",
    "available_choice_count": 2
  },
  "current_event": {"title": "...", "description": "..."},
  "choices": [{"choice": 1, "action": "..."}, {"choice": 2, "action": "..."}],
  "events": "free text: salary, half-year talk, bonus grade, promotion notice, warnings"
}
```

- `status` uses lowercase keys. `wealth` is shown as an integer (salary is fractional, so the display rounds down).
- Story event choices carry only `choice` and `action` text. No effects are shown before choosing.
- Events can be multi-step: the same title comes back with a follow-up description and new choices, sometimes in the next month. A "completed" outcome appears in the log.
- The first observation is a handbook acknowledgement with one choice ("Continue").
- The `events` field carries what happened since the last observation: monthly salary line, the half-year 1:1 talk, `Half-year performance bonus (<grade>)`, `Promotion notice: ...`. It is the only place review grades and promotions appear in `observe`.

### Quarterly phases (end of months 3, 6, 9, ...)

After the month's story events, `observe` returns two fixed phases in turn. Both list every option with **exact `status_updates`** and `energy_cost`:

1. **Energy allocation** (`max_selections: 3`, `remaining_energy`, `energy_budget: 3`). Eight choices: the seven published Energy actions plus "Reserve energy (no action)". **One `take_action` per Energy action**; the phase stays open until Energy reaches 0 or the reserve choice is taken. The status updates include a `HiddenRisk` key (High-intensity work raises it, Defuse legacy risk lowers it). HiddenRisk is never shown in `status`.
2. **Main action** (`max_selections: 1`). Nine choices: the eight published main actions plus "No action". "Lay low and reduce risk" also lowers `HiddenRisk`.

Choice numbers in these phases were stable in the dev game, but the Skills must read them from `observe` each time, never assume them.

### `take_action(session_id, choice: int, notes: str)`

- `choice` is the one-based integer from `observe`.
- Returns only `{"success": true, "error": null}`. **It does not return the next state or the stat changes.** Every decision therefore costs two calls: `observe` then `take_action`.
- Invalid choice: `{"success": false, "error": "Insufficient energy for high_intensity_work: 1 remaining"}`. State is unchanged. Retry is safe.
- End of game: the runner treats `success: false` with an error starting `GAME OVER:` as the end signal, and also `simulation_flags.alive == false` or `failed == true` in `observe`.
- Notes are capped at 1000 characters (`CAREER_EMULATOR_MAX_NOTE_LENGTH`).

### `check_latest_logs(session_id, count=10)`

Returns the last `count` log entries as JSON. Each action entry includes the chosen option, **the exact stat deltas applied** (for example `Skill +2, Network +1, Dignity +1`) and the agent's `Notes:` text. Entry types seen: `action`, `event` (chain completed, with an outcome sentence), `fixed_event` (quarterly phases), `salary`, `talk`, `promotion`. About 400 chars per entry.

So **notes are echoed back** through `check_latest_logs`, and this is the cheap way to measure what an event choice did.

### `logs://{session_id}` resource

The full session log as text. It grows without bound (6.4 KB after 3 months, so roughly 100 KB by month 48). The agent should not read it.

### `show_employee_handbook()`

About 6.6 KB of Markdown (~1.7k tokens). Same tables as the docs, plus two things the docs do not state as clearly. These are published through the official tool, so the agent may rely on them:
- named run endings: blackout (body gives out), breakdown (months with no dignity), trust crisis ("after a second blow-up"), dismissed for capability ("two weak half-year reviews"), isolated, broke ("months with an empty wallet"), obsolete;
- a half-year 1:1 with the manager every six months, no decision needed.

### Mechanics observed (format level, not magnitudes)

- Start: Health and Dignity both mid-scale, Skill and Network low, Output 0, small positive Wealth, L1.
- About 3 decisions per month plus 4 at quarter ends (up to 3 Energy picks, 1 main action), so about 230 decisions and 460 game tool calls per 48-month run.
- The half-year review, bonus and promotion are applied when the month counter moves into the review month, **before** that month's quarterly phase. The quarterly actions taken at the previous two quarter ends feed the review.
- A promotion can come with a weak review grade. In the dev game the first review gave a weak grade and a promotion at the same time.
- **Promotion consumed visible stats.** After the promotion, Output and Network were lower than the logged event deltas implied. The log does not show this change. The agent must re-baseline after a promotion and not read the drop as a bad decision.
- Honest or cooperative event options can still cost a stat (one cost Network heavily). Event choices are real trade-offs, not "obvious right answer" picks.
- Stats can hit the 0 to 10 caps; gains past the cap are wasted.

## 2. The runner (how official-style runs are driven)

From `career_sim_runner` (allowed: it is the harness, not the simulation):

- `make play` copies `solution/skills/*` into the JiuwenSwarm instance, writes `IDENTITY.md` into the agent workspace, then sends one chat message over WebSocket in `mode: agent`.
- `IDENTITY.md` (from `prompts/identity.md`) is **in the system prompt on every model call and survives context compression**. It contains the list of installed Skill names, the manifest `instruction` verbatim, and four core rules (never call new_game twice; observe → decide → take_action; do not stop or ask the user; observe when unsure).
- The first user message (`prompts/play_headless.md`) tells the agent to call `show_employee_handbook` once, call `new_game` and print `SESSION_ID=...`, loop, and finally print the `ending_score` payload and `DONE`.
- **Auto-continue.** If the agent's turn ends before the game is over, the runner sends a continuation message (`prompts/play_headless_continue.md`) with the session id and progress, up to `MAX_CONTINUATIONS = 20`. Each continuation tells the agent to call `check_latest_logs` and `observe`. An agent that stops early costs extra calls, and can still fail after 20 stops.
- Wall-clock timeout per run: `DEFAULT_TIMEOUT_S = 7200` (2 hours) locally. The official limit is unknown (Discord question).
- Token usage is summed from JiuwenSwarm `chat.usage_summary` events into `score_report.json` → `token_usage` (`input_tokens`, `output_tokens`, `total_tokens`, `total_cost`). `make score` prints it with the ending score.
- Run artefacts: `.career_sim_runner/career_emu/outputs/<team>/<timestamp>/{transcript-*.log, events-*.jsonl, score_report.json}`.
- MCP tools reach the model as `mcp_career-emulator-engine_<tool>`, directly visible (not deferred; see §3).
- Server env in setup: one active long event chain at a time, 3 story events per month, note limit 1000.

## 3. JiuwenSwarm 0.2.4b3

Re-verified on 26 Oct against the competition install only: `vendor/techarena-career-sim/.venv` with `jiuwenswarm` 0.2.4b3, `openjiuwen` 0.1.16.post2 and the runner `career_sim_runner`. The 0.2.5b1 workspace (`.jw/`) and root `.venv` were deleted first. The instance config `~/.jiuwenswarm-instances/career_emu/config/config.yaml` equals the package default except for the added game MCP server (YAML-level diff). Paths below are relative to `.venv/lib/python3.14/site-packages/` unless they start with `career_sim_runner/`. `config.yaml` means `jiuwenswarm/resources/config.yaml`.

| Fact | Status in 0.2.4b3 | Evidence |
| --- | --- | --- |
| Compression trigger and behaviour | **Confirmed, with a correction.** Dialogue, current-round and round-level compressors fire at 80% of the context window; the message offloader acts after 300 s only above 50% occupancy. **Correction:** the window comes first from a built-in table (`deepseek-v4-flash` = 1,048,576) and only then from cached OpenRouter metadata; the fallback is 200,000. The built-in match is exact and case-insensitive, so a provider-prefixed `MODEL_NAME` (`deepseek/deepseek-v4-flash`) misses it and depends on the background OpenRouter fetch, falling back to 200,000 until that arrives. With the plain name, no compression happens in a run. | `config.yaml:474-486`; `openjiuwen/core/context_engine/processor/compressor/round_level_compressor.py:197, 1161`; `openjiuwen/core/context_engine/context/context_utils.py:20, 78, 403-437` |
| Loop guard | **Confirmed, plus one rule.** 5 consecutive identical tool name + arguments → compaction; abort after 2. **Also:** 3 consecutive rounds with the same reasoning text and tool name → compaction; abort after 3. Alternating observe / take_action trips neither. | `config.yaml:489-496` |
| Max-iteration cap; task loop | **Confirmed.** `max_iterations: 100`, but `enable_task_loop: true` (default) sets the ReAct limit to `sys.maxsize`. | `config.yaml:441-442`; `openjiuwen/harness/deep_agent.py:452-454, 896-899` |
| Runner re-prompts and time limit | **Confirmed.** Up to 20 continuation messages, then `termination_reason = "max_continuations"`. Local wall clock 7,200 s. The official limits are **unverifiable** (Discord question 1). | `career_sim_runner/ws_client.py:19, 252-286`; `career_sim_runner/constants.py:16` |
| Same-turn tool calls run in parallel | **Confirmed.** `parallel_tool_calls` defaults to true. Tools default to `parallel_safe=True` and the MCP tool code never overrides it. Calls without a file-path resource get their own lane and run concurrently via `asyncio.gather`, so the order of `observe` and `take_action` in one turn is not guaranteed. | `openjiuwen/core/single_agent/agents/react_agent.py:262-265`; `openjiuwen/core/single_agent/ability_manager.py:184-192, 212-222, 226-252, 933-940`; `openjiuwen/core/foundation/tool/base.py:23-30` |
| How Skills are loaded | **Confirmed.** `skill_mode: all`: before every model call, each installed Skill's name and description is put in the system prompt. The body arrives only when the model calls `skill_tool` (blank path = `SKILL.md`) and then stays in history. | `config.yaml:444`; `openjiuwen/harness/rails/skills/skill_use_rail.py:265-292, 417-446, 477-492`; `openjiuwen/harness/prompts/tools/skill_tool.py:34-36` |
| Where Skills are read from | **Instance copy, not `solution/`.** Every `make play --submission solution` first empties the instance skills folder, then `shutil.copytree`s each `solution/skills/<name>` into `~/.jiuwenswarm-instances/career_emu/agent/workspace/skills`. `active_install.json` ("currently mounted submission" in the docs) is only a record of the last install: source path, copy location, manifest. Nothing is mounted or made read-only. | `Makefile:16-18`; `career_sim_runner/headless_play.py:105-111`; `career_sim_runner/install.py:28-91, 103-112, 136-141`; `career_sim_runner/paths.py:113-115`; `docs/quickstart.rst:203` |
| Skill evolution | **On by default, and the runner leaves it on.** `career_sim_runner setup` edits only `mcp.servers` and the three `.env` keys. Nothing in the runner, Makefile, README or `docs/` mentions evolution, and the docs do not describe the official JiuwenSwarm config (only model and routing rules, `docs/competition-rules.rst:365-386`). **Effect in a run:** with `react.evolution.enabled: true` the single-agent adapter registers the evolution rail. It adds a fixed ~440-word "Skill Evolution Self-Check" section to the system prompt on **every** model call, plus six evolution tools to the tool list. That is token overhead counted in our score, and it is the same for every team. **Triggers:** both automatic triggers are off by default (`signal_trigger` falls back to False; `review_trigger` falls back to `auto_scan`, which is false; `auto_save: false`), and env vars that could switch them on are absent from the instance `.env`. So no passive signal scan and no periodic review follow-ups happen. The only path left is the model itself: the prompt tells it to *suggest* an evolution at the end of a final reply and to evolve only after the user confirms. The runner's continuation messages never confirm. Any write would go to the instance copy, which is wiped at the next `make play`. **Influence from our side:** the manifest or a Skill could tell the agent not to suggest Skill evolution. We don't, because the prompt already forbids evolving without user confirmation and an extra line costs tokens on every call. | `config.yaml:498-505`; `jiuwenswarm/server/runtime/agent_adapter/interface_deep.py:4076-4110, 5571, 5876-5879`; `jiuwenswarm/common/config.py:252-292`; `openjiuwen/harness/rails/evolution/skill_evolution_rail.py:384-391, 547-580, 714-721, 812-826`; `openjiuwen/agent_evolving/tools/skill.py:44-75`; `openjiuwen/agent_evolving/prompts/sections/evolution.py` (`EVOLUTION_PROTOCOL_PROMPT_EN`); `career_sim_runner/setup.py:44-80, 85` |
| Game tools must be found with `tool_search` | **Different.** `progressive_tool_enabled` defaults to `False` in openjiuwen, and jiuwenswarm 0.2.4b3 never sets it (no reference anywhere in the package). The progressive rail and its `tool_search` are therefore not installed, and **the game tools are directly visible**, named `mcp_<server>_<tool>` = `mcp_career-emulator-engine_<tool>`. The earlier claim came from 0.2.5b1. | `openjiuwen/harness/schema/config.py:259`; `openjiuwen/harness/deep_agent.py:593-596`; `openjiuwen/core/single_agent/ability_manager.py:865, 1357`; `career_sim_runner/constants.py:25` |
| `.env` precedence over shell variables | **Confirmed.** `jiuwenswarm-start --name career_emu` loads the instance's bootstrap `.env` with `override=True`, so it beats shell variables. `career_sim_runner setup` writes `API_BASE`, `API_KEY` and `MODEL_NAME` into it from `vendor/techarena-career-sim/.env`. | `jiuwenswarm/dotenv_early.py:94-116, 244-248`; `career_sim_runner/setup.py:85`; `Makefile:11-12, 29-30` |

Consequences:
- **History.** One session for the whole run, so history is resent on every call. At a 1M window nothing compresses. Skill bodies, once loaded, cost (body tokens × remaining calls). Keep them compact and load each once.
- **Model name.** Use the exact `MODEL_NAME` from the key email. If it carries a provider prefix, the window may resolve to 200,000 early in the run, and compression could then start near 160k tokens of history. Run 1 checks the input per call against this (`RUN_PLAN.md`).
- **One game call per turn.** The Skills require it because of the parallel execution above.
- **No `tool_search`.** The Skills tell the agent to call the game tools directly.
- **Token usage** comes per call from `chat.usage_summary` events, summed by the runner into `score_report.json`.

## 4. Model and budget

OpenRouter `deepseek/deepseek-v4-flash` (public model list, 2026-10-26): context 1,048,576; prompt USD 0.05/M, completion USD 0.45/M, cache read USD 0.05/M (no cache discount listed). The organiser email decides the exact model name.

Rough run estimate (to be measured on run 1):
- ~460 model calls. Fixed prompt per call ~22k tokens (measured earlier on a later JiuwenSwarm build; re-measure).
- History adds ~600 tokens per decision if replies are terse, so ~140k by month 48, ~70k on average.
- Total ≈ 460 × (22k + 70k) ≈ 42M tokens ≈ 0.9M tokens/month → token efficiency score ≈ 85.
- Cost ≈ 42M × 0.05 + small output ≈ **USD 2 to 3 per run**, so roughly 15 to 20 full runs from USD 50. Verbose reasoning or extra calls raise both quickly.

## 5. What this changes in the design

1. **Put the core loop in the manifest `instruction`.** It is in the system prompt on every call and survives compression. Keep it short (every token is paid ~460 times).
2. **Two calls per decision is the floor.** No redundant `observe`, no `check_latest_logs` except to measure an event's effect or recover, never the `logs://` resource. One game tool call per turn (race risk).
3. **Quarter ends need several `take_action` calls** (one per Energy action, then the main action). The Skill must tell the agent to keep going until the phase changes.
4. **The quarterly options show exact numeric effects in the run.** The agent should read them from `observe` instead of the Skills carrying any numbers. HiddenRisk is visible only there and in the in-game handbook, so risk control has to be managed by counting own risk-raising choices.
5. **Measure event effects through `check_latest_logs`**, not by assuming. Cheap if `count` is small and only after notable choices.
6. **Re-baseline after promotion** (stats drop). **A weak review grade is a top-priority alarm**: the handbook says two weak reviews end the run.
7. **Health and Dignity start at mid-scale**, so a "lower third" RECOVER band is only a couple of points below start. Bands stay as our own margins.
8. **Few, compact Skills.** Each body loaded is paid on every later call. Four Skills of 600 to 1,200 words loaded once each are acceptable (~2 to 3M tokens per run), but every loaded word counts.
9. **Terse replies matter more than anything else for tokens.** Ask for one-line reasoning per decision.

## 6. Open questions for Discord

Settled: the final deadline is before 00:00 GMT on 2 November, that is 24:00 at the end of 1 November (contest site). Round 1 cutoff is 00:00 GMT on 28 October (24:00 on Tuesday 27 October).

1. Does the official evaluation limit context, iterations or wall-clock time for a run (the local runner uses 2 hours and 20 continuations)?
2. Which version's `presentation.mp4` is used for the expert review: the highest-scoring version's or the latest version's?
