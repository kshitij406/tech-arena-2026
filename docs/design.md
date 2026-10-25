# Career Survival Agent: design document (draft)

Huawei Tech Arena UK 2026. Team: Kshitij, Rutvi. Status: draft of 2026-10-25, before the real brief. Sections marked **[mock]** describe our practice environment only.

## 1. Problem

A JiuwenSwarm agent lives through a simulated 48-month workplace journey, making decisions through MCP tools and reacting to events. It must balance six long-term objectives: health, dignity, skills, relationships, productivity and wealth. We do not build the agent; we write a Skill that improves how JiuwenSwarm plays.

What makes it hard:
- Long horizon: about 48 decision rounds and hundreds of tool calls, more than a model can hold in context verbatim.
- Trade-offs: most actions help some metrics and hurt others.
- Asymmetric risk: (assumed) a collapsed metric costs more than a high one earns.
- Events change the rules mid-journey.

## 2. Architecture

```
evaluation harness --task--> JiuwenSwarm agent (agent.work.normal)
                                 |  system prompt lists skills by description
                                 |  skill_tool loads career-survival/SKILL.md
                                 |  tool_search loads deferred MCP tools
                                 v
                            MCP server (environment) : status / actions / act / end month
```

- **Skill discovery.** With JiuwenSwarm's default `skill_mode: all`, every installed skill's name and description is in the system prompt. Our `description` is written to match career/workplace simulation tasks so the model loads the skill.
- **Tool access.** With the default `progressive_tool_enabled: true`, MCP tools are deferred: listed by name in the prompt (`mcp_<server>_<tool>`) and loaded through `tool_search`. The skill tells the agent to search once and reuse the tools.
- **Memory over 48 months.** The skill makes the agent write a one-line summary per month and decide from the latest status plus recent summaries, not from old tool outputs. This works with JiuwenSwarm's context compression, which is driven by the configured context window.

## 3. Decision strategy (v0)

Owner: Rutvi. Current rules from `skills/career-survival/SKILL.md` v0.1.0:

1. Check status first every month; list actions in month 1 and when an event changes.
2. Thresholds: danger < 35 (two actions to recover), watch < 45 (one action, avoid further costs).
3. Priority: danger first (health first), never create a new danger, spread costs, invest in skills and relationships when safe, take one-off opportunities when safe, plan for monthly decay.
4. Events: re-plan from scratch; protect what a threat attacks, then remove its cause.
5. One-line monthly summary as compact memory.

Team variant (draft): `skills/career-survival-swarm/`, a coordinator that owns the tools plus wellbeing, finance and career advisors consulted only at decision points. To be evaluated if team skills are allowed and affordable.

## 4. Testing method

- **[mock]** `mock_env/`: seeded 48-month simulation exposed as an MCP stdio server with the same loop shape we expect (status, list actions, take action, end month), 9 actions with trade-offs, four event types, and a score that penalises every month a metric is below 30. Same seed gives the same event sequence whatever the agent does, so skill versions are compared on identical scenarios.
- Scripted baselines (no model) give reference scores: balanced heuristic +71, random -598, overtime-only -1778 (seeds 1-5).
- `scripts/run_episode.sh` runs the agent through JiuwenSwarm's machine protocol and logs every tool call, tokens and wall time; `eval/summarise.py` reports final and minimum metrics, score and call counts.
- Prompt-size probe: a stub model server records exactly what JiuwenSwarm sends. Default config: ~22k prompt tokens before the task.
- Final checks always on JiuwenSwarm's default configuration (`JW_PROFILE=default`); a lean profile is used only for slow local development.

## 5. Results so far

- **[mock]** No agent episodes yet: local development was CPU-only (GPU disabled), ~5 minutes per model call. Pending GPU.
- Pipeline verified end to end without a model (stub server): skill discovered, MCP server attached, session continuation, logging.

## 6. Limitations and open questions

- The mock is a guess. Thresholds (35/45), action points and drift will change once the real environment is known.
- Small local models may not follow a long skill reliably; real results depend on the competition model.
- Cost: an episode is likely several million input tokens; the 50 USD budget limits how many full runs we can afford.
- Unknown: how the evaluation drives JiuwenSwarm (channel, config, one run or many), whether team skills are allowed.
