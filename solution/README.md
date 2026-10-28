# php-career-survival

Team **PHP Security** (Kshitij Jha, Rutvi). Huawei TechArena UK 2026, Career Survival Agent track. JiuwenSwarm `0.2.4b3`, single-agent mode (`"mode": "agent"`), designated model `deepseek-v4-flash`.

## Approach

One agent plays the full 48 months through the five official MCP tools, guided by four compact Skills. Each turn it observes, classifies the situation into one of three modes (recover, balanced, push) from its visible stats, trends, the review calendar and a hidden-risk position it tracks itself, then decides with the Skill for that kind of decision. It never assumes numbers. Quarterly effects are read from the observation, story-choice effects are estimated from option text and measured from the game log when it matters, and a fixed terse note on every action carries the state forward and survives context loss. The priorities are fixed: survive to month 48, avoid persistent weakness, climb levels early, finish safe. Every word the agent writes is resent on later calls, so the Skills also keep tool calls and reasoning to the minimum.

## Skills

| Skill | One line |
| --- | --- |
| `career-run-loop` | Entry point: turn protocol (observe before every decision, one game call per turn), phase routing, note schema, measuring, errors, end detection. |
| `state-assessment` | Mode, weakest growth stat, wellbeing trend, review calendar (build and deadline quarters, pre-review window), hidden-risk total and signal, near-limit responses for every failure direction. |
| `event-choice` | Picks a story option from text cues: filters for Health, risk cues, money and growth (Network and Output protected until the first promotion and in every pre-review window), then mode and tie-breakers; measures effects when unsure. |
| `quarterly-plan` | Spends the 3 Energy points one per call and picks the main action from an ordered rule list; plans across the 48 months. Includes `reference/public_rules.md` (published tables). |

No scripts: the state is a handful of numbers the model can compare, and scripts would add tool calls and risk without a gain.

## Documents

- `design/skills_design.md`: what each Skill does, the information it uses, and how the outputs combine into a decision.
- `design/decision_report.md`: the decision approach, the public information and in-run feedback it relies on, the principal risks, and how it generalises beyond the development dataset.
- `presentation.mp4`: the five required questions, in order.
