# Video script (presentation.mp4), Round 1

Two separately recorded parts, stitched in this order. **Part 1: Kshitij** (opening, questions 1 and 2). **Part 2: Rutvi** (questions 3 to 5, close). Each part stands alone: its own short greeting, its own hand-off.

- **Length:** at most 10 minutes in total. As written: Part 1 about 4.7 minutes (about 620 spoken words), Part 2 about 4 minutes (about 530 words), about 8.8 minutes together, leaving room for a title card and the stitch.
- **Order:** the five questions must be answered in order, so Part 1 must not touch questions 3 to 5, and Part 2 must not go back to 1 or 2.
- **Rules for what we say:** English only. Never say event titles, story text, or numbers taken from the development game (stat values, months of specific events, scores of dev runs). Talk about what we observed, in general terms.
- **Must match the submission:** the video is judged together with `solution/design/`, so it describes the submitted version: Skills v4.1 (commit `e0e89bf`), frozen for Round 1.
- **Recording:** same framing and background for both parts if possible, landscape, 1080p, clear audio. A person on camera is enough; slides are optional.
- [Stage notes in square brackets are not spoken.]

---

## Part 1: Kshitij (about 4.7 minutes)

### Opening (about 15 s)

Hi, I'm Kshitij from team PHP Security. Together with Rutvi, I built a JiuwenSwarm agent, in single-agent mode, with four Skills that play the 48-month career simulation. I'll cover how we designed the Skills and what the logs taught us. Rutvi will cover the rest.

### Question 1: How we thought about designing the Skills (about 100 s)

We started from the scoring, not from the story. A run that ends early is scored from the state at exit, and each version is judged on the average of three runs. So the first job is to finish every run. Growing the career comes second.

Then we looked at what the agent actually decides. There are three kinds of decision: story events with hidden effects, the quarterly Energy points with effects the game shows, and one quarterly main action. Behind all three is the same question: how healthy, how exposed to risk, and how close to a review is the career right now?

That gave us the split into four Skills. One runs the game loop. One makes that shared judgement, which we turn into a mode: recover, balanced or push. And one Skill handles each kind of decision. Each decision Skill is a short numbered procedure. The filters come first, so no preference can bring back an option that risks Health or adds hidden risk.

We also designed for cost from day one. JiuwenSwarm resends the whole conversation on every call, about four hundred times a game, so every Skill word has to earn its place.

Each Skill stays around a thousand words, written as numbered steps, and every rule we added had to come from evidence in the logs.

### Question 2: What the logs showed, and what we changed (about 120 s)

Logs drove every change. Before spending credit, a rule-based bot playing through the same five tools showed that runs fail through hidden risk and through staying at the entry level too long. So the agent's note carries a risk ledger, and leaving the entry level early is an explicit goal.

The paid runs taught us four more things.

First, the agent sometimes stopped in the middle of the game. Every time, the log showed the same pattern: it had decided on an option and written a summary, but never made the action call. Our loop Skill tells it to observe instead of ending a turn, and after the runner continues it, to rebuild its state from its last note. That's why those stops never broke a run. A stricter rule in a later version reduced the stops but didn't remove them.

Second, the same Skills scored very differently from run to run, and the difference was almost always the first promotion. One missed point before a review, often from a single story choice, could cost a year.

Third, we suspected our own rules. After a weak grade the agent spent months in recover mode, so a later version removed that trigger. Those runs failed earlier, not later. The logs showed why: the missed first promotion came before any grade existed, from losing Output to story choices before the first review, and removing triggers had also removed a safety net for risk. So we tested those changes on paid runs. None beat this version on the average, so we submitted the version that finished every run.

Fourth, tokens. We tried to cap the model's reasoning, and it didn't work: the reasoning of this model isn't something a Skill can shorten. So we kept our savings in what we control: short notes, two calls per decision, and no extra reads.

We only kept a change when the average over several runs said it helped, never on one good run.

[Hand-off] Rutvi will now explain how we used scripts and references, how general the Skills are, and what we learned about agents and Skills.

---

## Part 2: Rutvi (about 4 minutes)

### Opening (about 10 s)

Hi, I'm Rutvi, also from team PHP Security. I'll answer the last three questions.

### Question 3: Why we did or did not use scripts and reference files (about 70 s)

We used no scripts. The agent's state is a handful of numbers, and the model compares them easily. A script would add tool calls. On this platform every call sends the whole conversation again, so one extra call costs as much as hundreds of words of Skill text. A script would also be one more thing that could break in the evaluation environment.

We used one reference file: a restatement of the published rule tables, with its source. The agent reads it only if it hasn't seen the in-game handbook. We looked at how the most-used public Skills are built. Many keep long details in reference files that are loaded only when needed. Here that only pays off for text that's almost never needed, because reading a file is another full call. So we kept the decision rules in the Skills themselves and kept them short.

We also kept effect numbers out of the Skills. The game shows quarterly effects in every observation, so the agent reads them live instead of trusting numbers we wrote down.

### Question 4: How general and robust the Skills are (about 80 s)

Nothing in the Skills recognises a specific event. Story options are judged by their kind: principled, cooperative, effortful, passive, hostile, risky, or costing money. That works for new events, new wording and a new order of options.

Numbers come from the run itself. If an action's effects change, the agent sees the new numbers in the observation. If a story choice surprises it, it can check the game log and note the lesson. The safety bands are our own margins, and the agent also reacts to trends, so it doesn't depend on where the real thresholds sit. Apart from the published review calendar, no rule is tied to a month: the agent reads review timing from when reviews actually arrive.

For robustness, the agent's note carries its whole state, so it can rebuild after a context reset or a restart. And our errors rule always falls back to the safest valid option, never to a new game.

The honest weak point is that our cue table for story options is a prior. If an option behaves against its wording, the agent only learns that by measuring, which costs some score first.

### Question 5: What we learned about agents and Skills (about 70 s)

Skills gave the agent what it doesn't have by default: a plan over four years, priorities it doesn't re-argue every turn, and discipline about tools and tokens. Without them, a model plays each event well on its own terms and drifts over 48 months.

But Skills are only text. They can't force the model to follow them, and the model's own habits stay. Ours sometimes forgot the action call, and its reasoning length was beyond our control. Every word also costs tokens on every call. So the biggest wins came from deciding what the agent should not do, and from giving it a memory format it can rebuild from.

And we learned to measure, not hope. The same Skills can score very differently from run to run, so we only trusted changes that held up on the average.

### Close (about 10 s)

Thanks for watching. The design documents describe each Skill in detail.

---

## Before recording

1. Every claim was checked against the v4.1 Skills and `solution/design/` on 26 October; re-check only if the Skills change.
2. Read each part aloud with a timer: Part 1 at most about 4 minutes 45, Part 2 at most about 4 minutes 30. If over, trim the fourth point of question 2 first, then the last paragraph of question 3.
3. Stitch Part 1 then Part 2, check the total is under 10 minutes, export as `presentation.mp4`, and replace the placeholder in `solution/`.
