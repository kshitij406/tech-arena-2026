# Video script (presentation.mp4), Round 1

Two separately recorded parts, stitched in this order. **Part 1: Kshitij** (opening, questions 1 and 2). **Part 2: Rutvi** (questions 3 to 5, close). Each part stands alone: its own short greeting, its own hand-off.

- **Length:** at most 10 minutes in total. As written (130 words a minute): Part 1 about 4.7 minutes (613 spoken words), Part 2 about 3.7 minutes (484 words), about 8.4 minutes together, leaving room for the title slide and the stitch.
- **Order:** the five questions must be answered in order, so Part 1 must not touch questions 3 to 5, and Part 2 must not go back to 1 or 2.
- **Rules for what we say:** English only. Never say event titles, story text, or numbers taken from the development game (stat values, months of specific events, scores of dev runs). Talk about what we observed, in general terms.
- **Must match the submission:** the video is judged together with `solution/design/`, so it describes the submitted version: Skills v4.1 (commit `e0e89bf`), frozen for Round 1.
- **Recording:** same framing and background for both parts if possible, landscape, 1080p, clear audio. A person on camera is enough; slides are optional.
- [Stage notes in square brackets are not spoken.] **[SLIDE n]** means: show slide n from `docs/video/slides.pdf` before saying the passage that follows. `docs/video/RECORDING.md` has the full slide-to-line map and recording steps.

---

## Part 1: Kshitij (about 4.7 minutes)

### Opening (about 15 s)

[SLIDE 1] Hi, I'm Kshitij from team PHP Security. Together with Rutvi, I built a JiuwenSwarm agent, in single-agent mode, with four Skills that play the 48-month career simulation. I'll cover how we designed the Skills and what the logs taught us. Rutvi will cover the rest.

### Question 1: How we thought about designing the Skills (about 90 s)

[SLIDE 2] First, how we designed the Skills.

[SLIDE 3] We started from the scoring, not from the story. A run that ends early is scored from the state at exit, and each version is judged on the average of three runs. So the first job is to finish every run. Growing the career comes second.

[SLIDE 4] Then we looked at what the agent actually decides. There are three kinds of decision: story events with hidden effects, the quarterly Energy points with effects the game shows, and one quarterly main action. Behind all three is the same question: how healthy, how exposed to risk, and how close to a review is the career right now?

That gave us the split into four Skills. One runs the game loop. One makes that shared judgement, which we turn into a mode: recover, balanced or push. And one Skill handles each kind of decision. The filters come first, so no preference can bring back an option that risks Health or adds hidden risk.

[SLIDE 5] Each decision Skill is a short numbered procedure, about a thousand words, and every rule we added had to come from evidence in the logs.

### Question 2: What the logs showed, and what we changed (about 135 s)

[SLIDE 6] Logs drove every change.

[SLIDE 7] Before spending credit, a rule-based bot playing through the same five tools showed that runs fail through hidden risk and through staying at the entry level too long. So the agent's note carries a risk ledger, and leaving the entry level early is an explicit goal.

Then we let a cheaper model play with only our Skills. It kept reaching reviews one point short, and it was too cautious: it laid low on old risk signals instead of taking key projects. So we added a top-up of the lagging stat in the quarter before each review, made the key project the default until the first promotion, and read risk only from the latest signal. After that, both test games were promoted before the third review; none of four were before.

The paid runs taught us four more things.

[SLIDE 8] First, the agent sometimes stopped in the middle of the game. Each time, it had decided and written a summary, but never acted. Our loop Skill tells it to observe instead of ending a turn, and after the runner continues it, to rebuild its state from its last note. That's why those stops never broke a run.

[SLIDE 9] Second, the same Skills scored very differently from run to run, and the difference was almost always the first promotion. One missed point before a review, often from a single story choice, could cost a year.

[SLIDE 10] Third, we suspected our own rules. After a weak grade the agent spent months in recover mode, so a later version removed that trigger. Those runs failed earlier, not later. The logs showed why: the missed first promotion came before any grade existed, from losing Output to story choices, and removing triggers had also removed a safety net for risk. None of our later versions beat this one on the average, so we submitted the version that finished every run. We only kept a change when the average over several runs said it helped, never on one good run.

[SLIDE 11] Fourth, tokens: we tried to cap the model's reasoning, and it didn't work, because a Skill can't shorten this model's reasoning.

[Hand-off] Rutvi will now explain how we used scripts and references, how general the Skills are, and what we learned about agents and Skills.

---

## Part 2: Rutvi (about 3.7 minutes)

### Opening and question 3: Why we did or did not use scripts and reference files (about 95 s)

[SLIDE 12] Hi, I'm Rutvi, also from team PHP Security. I'll answer the last three questions, starting with scripts and reference files.

[SLIDE 13] The agent's state is a handful of numbers, and the model compares them easily. On this platform every call sends the whole conversation again, so a script call or a file read costs as much as hundreds of words of Skill text. That's why the decision rules live in the Skills. Our one reference file restates the published rule tables, with its source, and the agent reads it only if it hasn't seen the in-game handbook.

[SLIDE 14] We still built a script prototype: a quarter-end planner, and we ran it on the real platform. The model called it correctly at every quarter end and followed its plan exactly. But the run still failed, for a reason the script couldn't touch: Output lost in story choices. So this version keeps the rules in the Skills.

We also kept effect numbers out of the Skills. The game shows quarterly effects in every observation, so the agent reads them live instead of trusting numbers we wrote down.

### Question 4: How general and robust the Skills are (about 80 s)

[SLIDE 15] Next, how general and robust the Skills are.

[SLIDE 16] Nothing in the Skills recognises a specific event. Story options are judged by their kind: principled, cooperative, effortful, passive, hostile, risky, or costing money. That works for new events, new wording and a new order of options.

Numbers come from the run itself. If an action's effects change, the agent sees the new numbers in the observation. If a story choice surprises it, it can check the game log and note the lesson. The safety bands are our own margins, and apart from the published review calendar, no rule is tied to a month.

[SLIDE 17] For robustness, the agent's note carries its whole state, so it can rebuild after a context reset or a restart. And our errors rule always falls back to the safest valid option, never to a new game. The honest weak point is that our cue table is a prior: if an option behaves against its wording, the agent only learns that by measuring.

### Question 5: What we learned about agents and Skills (about 70 s)

[SLIDE 18] Finally, what we learned about agents and Skills.

[SLIDE 19] Skills gave the agent what it doesn't have by default: a plan over four years, priorities it doesn't re-argue every turn, and discipline about tools and tokens. Without them, a model plays each event well on its own terms and drifts over 48 months.

But Skills are only text. They can't force the model to follow them, and the model's own habits stay. Ours sometimes forgot the action call, and its reasoning length was beyond our control. So the biggest wins came from deciding what the agent should not do, and from giving it a memory it can rebuild from. And we learned to measure, not hope: we only trusted changes that held up on the average.

### Close (about 10 s)

[SLIDE 20] Thanks for watching. The design documents describe each Skill in detail.

---

## Before recording

1. Every claim was checked against the v4.1 Skills and `solution/design/` on 26 October; re-check only if the Skills change.
2. Read each part aloud with a timer: Part 1 at most about 4 minutes 45, Part 2 at most about 4 minutes 30. If over, trim the bot paragraph of question 2 first, then the effect-numbers paragraph of question 3.
3. Stitch Part 1 then Part 2, check the total is under 10 minutes, export as `presentation.mp4`, and replace the placeholder in `solution/`.
