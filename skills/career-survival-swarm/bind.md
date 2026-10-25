# Boundaries and failure handling

## Resource limits
- At most one consultation round per month. At most three specialists per round.
- If the run's token budget is tight, stop consulting and play the rest with the single-skill rules.

## Behavioural constraints
- Only the coordinator calls environment tools. Specialists only advise.
- Specialists do not see or rewrite the plan for other domains.
- Never ask the user questions; the coordinator decides.

## Failure handling
- Specialist timeout or empty answer: proceed without it, note it in the summary line.
- Environment tool error: re-read status once, then continue with a valid action.
- Disagreement: danger first, health first, then the rule order from the career-survival skill.
