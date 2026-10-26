# Video script (presentation.mp4)

Target 5 to 7 minutes, about 850 to 1,000 spoken words. English. Two speakers (K = Kshitij, R = Rutvi); one person on camera is fine. Answer the five questions in this order. Lines in [brackets] are stage notes, not spoken. Lines marked UPDATE need real numbers from the paid runs in `DEV_LOG.md` before recording.

Keep it consistent with `solution/design/` and the Skills. Do not mention event titles, story text or dev numbers on camera.

---

## Opening (15 s)

K: We're team PHP Security, Kshitij and Rutvi. Our submission is one JiuwenSwarm agent in single-agent mode with four Skills that play the 48-month career simulation.

## 1. How we thought while designing the Skills (about 90 s)

R: We started from the scoring, not from the story. An early exit keeps only the state at exit, and the live score is an average of three runs. So the first job is to finish every run, and only then to grow.

K: Then we looked at what the agent actually decides. There are three kinds of decision. Story events have text options with hidden effects. Quarterly Energy has effects the game shows. And there's the quarterly main action. Behind all three is one shared question: how healthy, how exposed and how close to a review is the career right now? So we wrote one Skill for that shared judgement, one for each kind of decision, and one that runs the loop.

R: The shared judgement became three modes: recover, balanced and push. We trigger recover on trends and warnings, not just on low values, because every failure in the handbook is "something stayed bad for too long". We also gave the year a rhythm. Each half-year has a build quarter and a deadline quarter before the review.

K: And we designed for cost from day one. JiuwenSwarm resends the whole conversation on every call, and a game is about 460 tool calls. So every Skill is short, the agent writes one line of reasoning per decision, and it carries its state in a fixed 40-word note.

## 2. What the logs of an earlier version showed, and what we changed (about 100 s)

K: Our preliminary version came from the documentation and one manual game. Before spending any credit, we built a bot that plays the development game through the same five MCP tools with fixed rules, and we logged every game the same way.

R: The logs changed three things. First, most runs didn't die from overwork. They died from hidden risk building up through story choices. So we added a risk ledger to every note, built from the HiddenRisk the game shows on quarterly options and from risky story options the agent took. After a first serious incident the agent switches to much more caution, because the in-game handbook says a second one ends the run.

K: Second, players who stayed at the entry level got weak review grades, and repeated weak grades end the run. So leaving the entry level early became an explicit goal, and reviews became deadlines with a build quarter and a deadline quarter.

R: Third, Health collapsed early in many runs, because story events cost Health before the first quarterly recovery is even available. So the first two quarters ban 2-point actions that cost Health or Dignity, and story choices protect Health first.

R: Then we tested our own rules. We wrote the quarterly part of our Skills as a bot policy and ran it next to the simple ones. It came out in the middle, and the logs showed why. We had swapped the key project for a reporting action before every review, and banned Skill learning for the whole first year. The policies that kept key projects and paired Skill learning with Health recovery got promoted earlier and were dismissed less. So we changed both rules, kept a small Output push with one-point actions before reviews, and the revised rules went to the top of the table. Finally, we removed every month number we had picked up from development games. Skill learning now starts when the agent's own state says it can afford it: Health steady or rising, and no risk or performance warning. On the bot, finishing rate and promotions stayed the same.

K: Before spending credit we also let a small language model play with only our Skills and the game tools. It survived two years, then was dismissed. The logs showed why. It kept believing a risk warning months after the remarks had turned calm, so it laid low instead of taking key projects and was never promoted in time. It also skipped a Health rule buried in a paragraph. So we rewrote every Skill as numbered steps with the filters first. The risk signal is now only the latest remark, and laying low needs current evidence. Before the first promotion, the key project stays the main action.

K: UPDATE after the paid runs: one finding from the agent's own logs, for example a token or behaviour problem: "In our first paid run we saw ___ in the logs, so we changed ___, and the next runs showed ___."

## 3. Why we did or did not use scripts and reference files (about 50 s)

R: We used no scripts. The state is a handful of numbers that the model compares easily. A script would add tool calls, and every call makes every later call more expensive. It would also add something that could break in the evaluation environment.

K: We used one reference file: a restatement of the published rule tables with its source. The agent reads it only if it hasn't seen the in-game handbook. We deliberately didn't put numbers about effects into the Skills. The game shows quarterly effects in each observation, so the agent reads them live.

## 4. How general and robust the Skills are (about 70 s)

R: Nothing in the Skills recognises a specific event. Story choices are judged by the kind of option: honest, cooperative, risky or costly. That works for new events, new wording and a new order.

K: Numbers come from the run. If the evaluation changes how much an action gives, the agent sees the new numbers in the observation and uses them. It measures story effects from the game log after close calls.

R: The safety bands are our own margins, and the agent also reacts to trends and warnings, so it doesn't depend on where the real thresholds are. Apart from the published calendar, no rule is tied to a month number; rules switch on the agent's state. It even reads the review timing from when reviews actually arrive. And because the note carries the full state, the agent can rebuild after a context reset.

R: We also stress-tested the quarterly rules with a much worse way of picking story options. Most rules collapsed. The ones that held up took the cheap risk-reducing main action as soon as risk showed moderate signs, so that rule went into the Skills: it costs nothing when story choices are good and saves runs when they are not.

K: The weak point is that the cue table for story options is a prior. If options behave against their wording, the agent has to learn that by measuring, and that costs some score first.

## 5. What we learned about agents and Skills (about 70 s)

R: Skills gave the agent things it doesn't have by default: a long-horizon plan, priorities it doesn't re-argue every turn, and discipline about tools and tokens. Without them a model plays each event well locally and drifts over 48 months.

K: But Skills are only text. They can't force the agent to follow them, they can't remember for it, and every word costs tokens on every call. The biggest wins came from deciding what the agent should not do: no extra calls, no long reasoning, no recognising events. And from giving it a memory format it can rebuild from.

R: So for us a Skill is less a manual and more a contract: when to use it, what to decide, and what to do near a limit.

## Close (10 s)

K: Thanks for watching. The design documents describe each Skill in detail.

---

Word count of spoken text: about 1,150 before the UPDATE line is filled in, slightly over 7 minutes at a normal pace. Trim section 5, or merge the bot and small-model paragraphs in section 2, once the paid-run story is added.
