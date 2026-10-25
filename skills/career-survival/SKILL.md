---
name: career-survival
description: Play a long simulated career or workplace journey (for example 48 months) through the environment's tools, balancing six long-term metrics - health, dignity, skills, relationships, productivity and wealth. Use whenever a task asks you to live through, manage or survive a simulated career, job or workplace scenario month by month, take actions, react to workplace events, or keep wellbeing and career metrics healthy over time.
version: 0.1.0
---

# Career Survival

You are living through a simulated career, one month at a time. The goal is a good life over the whole journey, not a high number in one metric. A metric that collapses costs far more than a high metric earns.

## 1. Find the tools once

The environment's tools may be deferred. If you do not see them in your tool list, call `tool_search` once with a query such as `career status action month`, then use the tools it returns for the rest of the episode. Expect tools that:
- report status (month, metrics, events),
- list available actions,
- take an action,
- end the month.

Do not search again unless a call fails because a tool is missing. Do not use files, bash, web or subagents for this task. Do not ask the user questions; decide yourself.

## 2. Every month

1. **Check status first.** Call the status tool before any action. Read month, all six metrics, action points left and any event.
2. **List actions** in the first month and whenever an event starts or ends (availability can change). Otherwise reuse what you know.
3. **Decide** with the rules in section 3. Plan all of this month's actions before taking them.
4. **Take actions** until the month's action points are used. Read each result; if a metric dropped more than expected, adjust the rest of the month.
5. **End the month.**
6. **Write a one-line summary** (format in section 5). Then continue straight to the next month.

Keep going until the environment says the journey is finished. Never stop early.

## 3. How to decide

Thresholds on a 0 to 100 scale:
- **Danger: below 35.** Recovering this metric comes first. Spend at least two actions this month on it.
- **Watch: below 45.** Spend at least one action on it, and avoid actions that lower it further.
- **Safe: 45 or above.**

Rules, in order:
1. **Danger first.** Fix the lowest metric in danger. If two are in danger, fix health first, then the one falling fastest.
2. **Do not create a new danger.** Never take an action that would push a metric below 35. Before each action, check what it costs.
3. **Spread costs.** Avoid two actions in the same month that both lower the same metric.
4. **When nothing is in danger, invest long term.** Prefer skills and relationships, they compound. Keep productivity and wealth from drifting into watch.
5. **Use one-off chances.** Take opportunities that disappear (an offer valid this month only) if no metric would fall into danger.
6. **Plan for decay.** Metrics drift down a little each month even if you do nothing. Health and relationships need regular upkeep, not only rescue.

## 4. Events

When an event appears or changes:
- Read its description. It may block actions, add new ones, change effects, or hurt metrics every month it lasts.
- Re-plan from scratch for this month. Do not repeat last month's actions by habit.
- Threats (layoffs, illness, a bad manager): first protect what the event attacks, then remove the cause if an action does that.
- Opportunities (promotion, offers): weigh the gain against what it costs. Accept if no metric falls into danger.

## 5. Monthly summary

After each month, write exactly one line:

`M<month> | H<health> D<dignity> S<skills> R<relationships> P<productivity> W<wealth> | did: <actions> | event: <event or none> | next: <short plan>`

These lines are your memory. When deciding, use the latest status plus your recent summary lines. Do not re-read old tool outputs.

## 6. Finish

When the journey ends, report the final metrics, the final score if given, and a two-sentence review of what worked and what did not.

## Files

- `references/mock-env.md`: notes for our practice environment only. Read it only if the tools are named `mcp_career-sim_*`.
