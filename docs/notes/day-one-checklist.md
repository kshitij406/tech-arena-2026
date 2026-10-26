# Day one checklist (26 October)

## 1. Brief

- [ ] Save the brief, tool list and evaluation criteria into `docs/brief/` (Markdown or PDF, plus any example code).
- [ ] Note the dimension weights: ties break on the highest-weighted dimension first.
- [ ] Answer the open questions in `docs/notes/jiuwenswarm.md`: JiuwenSwarm version, config, channel (process CLI, web, other), one run or many per episode, team skills allowed, submission format.

## 2. Real MCP tools

- [ ] Add `config/mcp/real.yaml` for the real server (stdio / sse / streamable-http), set `JW_MCP=real`.
- [ ] Run `eval/measure_prompt.sh default real`: are the real tools deferred (`mcp_<server>_*`)? How many tokens do they add?
- [ ] Map real tools onto the skill's loop (status, actions, act, end of period). Rewrite section 1 of `SKILL.md` if the shape differs.
- [ ] Drop mock assumptions from `SKILL.md`: 3 actions per month, thresholds 35/45, metric names, drift. Move or delete `references/mock-env.md`.
- [ ] Check how the real environment reports scores, so `eval/summarise.py` can read real logs (or write a small adapter).

## 3. Model and credits

- [ ] Find which model and provider the 50 USD credits cover, and the price per million input/output tokens (and whether prompt caching is discounted).
- [ ] Fill `.env`: `MODEL_PROVIDER`, `ENDPOINT_PROFILE`, `API_BASE`, `API_KEY`, `MODEL_NAME`, `MODEL_CONTEXT_WINDOW` (the model's real limit, or empty for JiuwenSwarm's 256K default). `JW_PROFILE=default`.
- [ ] Smoke test: `scripts/jw.sh jiuwenswarm-process "Reply with exactly: MODEL_OK" --timeout 120`.

## 4. Cost of one episode

- [ ] Run a short episode first (`--months 3` on the mock, or the real environment's shortest option) and read `tokens` from `<run_id>.meta.json` (`usage` from the machine-protocol result).
- [ ] Extrapolate to a full episode. Our estimate: ~5 tool calls per month, so ~240 model turns, each with ~22k prompt tokens (default profile) plus growing history. That is roughly 5 to 10 million input tokens per episode before caching. Check this against the measurement, it decides everything below.
- [ ] Credits allow N = floor(50 USD / cost per episode) full runs. Keep 20% in reserve for final checks.
- [ ] If N is small: develop on the local model, spend credits only on comparison runs and final checks; cut tool calls per month in the skill (skip redundant status/list calls where the environment already returns the state).

## 5. Submission plan (max 3, at most one per day, last valid one counts)

- [ ] **Submission 1, by 22:00 on Tue 27 Oct (cutoff 24:00, 00:00 GMT 28 Oct)**: current skill adapted to the real tools. Purpose: check the format and see the leaderboard. Only after one full test run passes.
- [ ] **Submission 2, mid-week**: main strategy, tuned on the real environment, compared on fixed seeds/scenarios against submission 1.
- [ ] **Submission 3, final (before 00:00 GMT 2 Nov, i.e. by 24:00 on 1 Nov)**: best version plus the design document. Both review the diff and the design doc.
- [ ] Never use a slot without a full test run on `JW_PROFILE=default` and the competition model first.
- [ ] Each submission: Skill implementation (`skills/career-survival/`) plus design documentation (`docs/design.md`), in the format the brief asks for. Tag the commit (`git tag submission-1`).
