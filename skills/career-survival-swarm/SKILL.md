---
name: career-survival-swarm
version: 0.1.0
author: kshitij-rutvi
description: |
  Team skill for a long simulated career (e.g. 48 months): a coordinator plays the months through the environment's tools and consults wellbeing, finance and career-growth specialists at decision points.
  Use when a task asks a team to live through or manage a simulated career month by month, balancing health, dignity, skills, relationships, productivity and wealth.
  Do NOT use in single-agent mode; use the career-survival skill there.
kind: team-skill
roles:
  - id: coordinator
    purpose: Owns the environment tools, runs every month, consults specialists at decision points, makes the final call
    skills: [career-survival]
    tools: []
  - id: wellbeing
    purpose: Advises on health, dignity and relationships; flags burnout and toxic situations early
    skills: []
    tools: []
  - id: finance
    purpose: Advises on wealth and productivity; weighs raises, offers and layoff risk
    skills: []
    tools: []
  - id: career
    purpose: Advises on skills and long-term growth; weighs training, promotions and job moves
    skills: []
    tools: []
---

# Career Survival Swarm (draft, untested in team mode)

DRAFT. Status: written 2026-10-25, not yet run. We decide on 26 October whether team skills are allowed and whether this beats the single-agent `career-survival` skill. Team mode costs extra model calls per consultation.

## Workflow

0. **Pre-flight**: read [dependencies.yaml](dependencies.yaml). The environment tools must be reachable by the coordinator.
1. **coordinator plays each month** with the `career-survival` skill loop (status, decide, act, end month, one-line summary).
2. **Consult only at decision points**: an event starts or ends, a metric enters watch (< 45), or a one-off offer appears. Send the current status line and the question to the relevant specialists in parallel.
3. **Specialists answer** with a short recommendation in their output schema. They never call environment tools.
4. **coordinator decides**, using the single-skill priority rules to break disagreements (danger first, health first).
5. Repeat until the journey ends; coordinator writes the final report.

## Roles

| id | Purpose | When dispatched | Input | Role file |
|---|---|---|---|---|
| coordinator | Runs the months, decides | Every month | Environment state | [roles/coordinator.md](roles/coordinator.md) |
| wellbeing | Health, dignity, relationships | Decision points touching these | Status line + question | [roles/wellbeing.md](roles/wellbeing.md) |
| finance | Wealth, productivity | Decision points touching these | Status line + question | [roles/finance.md](roles/finance.md) |
| career | Skills, growth | Decision points touching these | Status line + question | [roles/career.md](roles/career.md) |

> Before dispatching a teammate, read its role file and paste its `## Inline Persona for Teammate` section into the dispatch prompt.

## Files

| File | What it contains | When to read |
|---|---|---|
| [workflow.md](workflow.md) | Flowchart, steps, acceptance criteria | Before the first month |
| [bind.md](bind.md) | Limits, constraints, failure handling | On limits or failures |
| [roles/*.md](roles/) | Role definitions and inline personas | Before dispatching each teammate |
| [dependencies.yaml](dependencies.yaml) | Required skills and tools | Startup |
