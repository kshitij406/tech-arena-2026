# Discovery (Phase 0)

Date: 2026-10-26. Sources: official docs (`docs/brief/`), the participation repo `RAI-Internal/techarena-career-sim` @ `00b084a` (cloned to `vendor/techarena-career-sim`, gitignored), JiuwenSwarm `0.2.4b3` source as installed by `make sync`, and one manual dev game driven through the official MCP server (`career-emulator-engine-mcp`, engine 1.0.6, data 1.0.8) with a plain MCP client.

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
- MCP tools reach the model as `mcp_career-emulator-engine_<tool>`.
- Server env in setup: one active long event chain at a time, 3 story events per month, note limit 1000.

## 3. JiuwenSwarm 0.2.4b3

Verified in the installed package (`jiuwenswarm` 0.2.4b3, `openjiuwen` 0.1.16.post2).

### History and compression

- One session for the whole run, so the full conversation history is resent on every model call.
- Context engine (`react.context_engine_config`) compresses only when the context reaches **80% of the context window** (dialogue, current-round and round-level compressors, `trigger_context_ratio: 0.8`). A message offloader acts after 300 s only when occupancy is over 50%.
- The window is resolved from OpenRouter model metadata (`enable_openrouter_model_context_window_tokens: true`). OpenRouter lists `deepseek/deepseek-v4-flash` at **1,048,576 tokens**. So in practice **no compression happens during a run**: history grows for all ~460 calls, and total tokens grow roughly quadratically with the number of calls.
- A loop guard (`reasoning_tool_loop_compact_config`) compacts history after 5 consecutive calls with identical tool name and arguments, and **aborts after 2 such compactions**. Repeated `observe` calls with no `take_action` in between would trip it. Alternating observe/take_action does not.

### Iteration limit

- `react.max_iterations: 100`, but `enable_task_loop: true` (default) sets the ReAct limit to `sys.maxsize` (`openjiuwen/harness/deep_agent.py`). A long run is not cut at 100 calls. The runner's 20 continuations and the 2-hour timeout are the practical limits.

### Parallel tool calls

- `parallel_tool_calls` defaults to true. Calls in one model turn run concurrently unless they share a file-path resource key. MCP game tools have none, so **`take_action` and `observe` in the same turn can race** (the observe may return the old state). The Skills must require exactly one game tool call per turn.

### Skills

- `react.skill_mode: all`: every installed Skill's `name` and `description` are in the system prompt on every call. The body is loaded on demand with `skill_tool` and then sits in history as a tool result (no compression at 1M, so it stays).
- So the description must say exactly when to load the Skill; the body is paid once per load, but then resent on every later call as part of history. **Each loaded Skill body costs roughly (body tokens × remaining calls).** A 1,000-word body (~1.4k tokens) loaded at the start costs ~0.6M tokens over a run. Keep bodies compact and load each Skill once.
- MCP tools are deferred under `progressive_tool_enabled`: the model sees names in the prompt and loads schemas with `tool_search` (one extra call at the start).

### Token usage

- Per call: `chat.usage_summary` events, summed by the runner into `score_report.json`.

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

1. Final deadline: 24:00 on 1 November (rules, index page) or 08:01 on 2 November (contest site)?
2. Does the expert review use the video in the highest-scoring version or in the latest version?
3. Are team-defined safety bands on the published 0 to 10 Health and Dignity scales acceptable, framed as our own margins rather than game thresholds?
4. May we test against a local model before the key arrives?
5. Does the official evaluation apply a context, iteration or wall-clock limit to a run (the local runner uses 2 hours and 20 continuations)?
6. Official evaluation JiuwenSwarm config: default `config.yaml` as written by `make setup`, including the 1M context window resolved from OpenRouter? Does it run the engine MCP server with `--competition`?
7. May Skills tell the agent to read the `status_updates` shown in the quarterly phases and the stat deltas in `check_latest_logs`? (We assume yes: they are returned through the official interface during the current run.)
