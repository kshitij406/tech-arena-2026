# php-career-survival

Team **PHP Security** (Kshitij Jha, Rutvi Patel). Huawei TechArena UK 2026, Career Survival Agent track. JiuwenSwarm `0.2.4b3`, single-agent mode (`"mode": "agent"`), designated model `deepseek-v4-flash`.

## Approach

One agent plays the full 48 months through the five official MCP tools, guided by four compact Skills. Each turn it observes, reads the hidden-risk position it tracks itself, then classifies the situation into one of three modes (recover, balanced, push) from that, its visible stats, trends and the review calendar, then decides with the Skill for that kind of decision. It never assumes numbers. Quarterly effects are read from the observation, story-choice effects are estimated from option text and measured from the game log when it matters, and a fixed terse note on every action carries the state forward and survives context loss. The priorities are fixed: survive to month 48, avoid persistent weakness, climb levels early, finish safe. Every word the agent writes is resent on later calls, so the Skills also keep tool calls and reasoning to the minimum.

## Skills

| Skill | One line |
| --- | --- |
| `career-run-loop` | Entry point: turn protocol (observe before every decision, one game call per turn), phase routing, note schema, measuring, errors, end detection. |
| `state-assessment` | Mode, weakest growth stat, wellbeing trend, review calendar (build and deadline quarters), hidden-risk total and signal, near-limit responses for every failure direction. |
| `event-choice` | Picks a story option from text cues: filters first (Health, risk, money, growth), then the mode rule and tie-breakers; protects Network and Output in the months before each review; measures effects when unsure. |
| `quarterly-plan` | Spends the 3 Energy points one per call and picks the main action from an ordered rule list; plans across the 48 months. Includes `reference/public_rules.md` (published tables). |

No scripts: we tested a quarter-end planner script, and the model followed it reliably, but it did not improve the decisions that actually failed (story choices) and it adds tool calls. The state is a handful of numbers the model compares easily.

## Documents

- `design/skills_design.md`: what each Skill does, the information it uses, and how the outputs combine into a decision.
- `design/decision_report.md`: the decision approach, the public information and in-run feedback it relies on, what our test logs showed and how each finding changed the Skills, the principal risks, how it generalises beyond the development dataset, and where Skills fall short.
- `presentation.mp4`: the five required questions, in order.
