# Video script (presentation.mp4), Round 2

Two separately recorded parts, stitched in this order. **Part 1: Kshitij** (opening, questions 1 and 2). **Part 2: Rutvi** (questions 3 to 5, close). Each part stands alone: its own short greeting, its own hand-off.

- **Length:** at most 10 minutes in total. As written (130 words a minute): Part 1 about 5.2 minutes (613 spoken words with the placeholder filled, plus a 30 s replay clip), Part 2 about 4.2 minutes (550 words), about 9.5 minutes together, leaving room for the title slide and the stitch.
- **Order:** the five questions must be answered in order, so Part 1 must not touch questions 3 to 5, and Part 2 must not go back to 1 or 2.
- **Rules for what we say:** English only. Never say event titles, story text, thresholds, or numbers taken from the development game (stat values, months of specific events). The one exception is the opening: our own local paid-run scores, said as ours and not official. Talk about what we observed, in general terms.
- **Must match the submission:** the video is judged together with `solution/design/`, so it describes the submitted version: Skills v5.4 (commit `15f8be2`, tag `round2-final`).
- **Recording:** same framing and background for both parts if possible, landscape, 1080p, clear audio. Real people on camera; slides are optional.
- [Stage notes in square brackets are not spoken.] **[SLIDE n]** means: show slide n from `docs/video/slides.pdf` before saying the passage that follows. `docs/video/RECORDING.md` has the full slide-to-line map and recording steps.

---

## Part 1: Kshitij (about 5.2 minutes)

### Opening (about 40 s)

[SLIDE 1] Hi, I'm Kshitij from team PHP Security. Together with Rutvi, I built a JiuwenSwarm agent, in single-agent mode, with four Skills that play the 48-month career simulation. This is our Round 2 version, v5.4. In our own local paid runs, not official scores, it scored 65.66 and 76.88 [PLACEHOLDER: "and V54C_SCORE, a mean of V54_MEAN"], against a mean of 65.4 for our Round 1 version. I'll cover how we designed the Skills and what the logs taught us. Rutvi will cover the rest.

### Question 1: How we thought about designing the Skills (about 110 s)

[SLIDE 2] First, how we designed the Skills.

[SLIDE 3] We started from the scoring, not from the story. A run that ends early is scored from the state at exit, and each version is judged on the average of three runs. So the first job is to finish every run. Growing the career comes second.

[SLIDE 4] Then we looked at what the agent actually decides. There are three kinds of decision: story events with hidden effects, the quarterly Energy points with effects the game shows, and one quarterly main action. Behind all three is the same question: how healthy, how exposed to risk, and how close to a review is the career right now?

That gave us the split into four Skills. One runs the game loop. One makes that shared judgement, which we turn into a mode: recover, balanced or push. And one Skill handles each kind of decision. The filters come first, so no preference can bring back an option that risks Health or adds hidden risk.

[SLIDE 5] Each decision Skill is a short numbered procedure, about a thousand words, and every rule we added had to come from evidence in the logs. Version 5.4 adds two. A pre-review window: in the last months before each review, story choices protect Network and Output first. And a Boundary cue: turning down a request or protecting your rest often costs Network or Output, so the agent counts that cost.

### Question 2: What the logs showed, and what we changed (about 135 s, plus the 30 s clip)

[SLIDE 6] Logs drove every change.

[SLIDE 7] Our Round 1 logs showed where the first promotion is decided: between the last quarter end and the review. By then the plan had Network and Output where the review needed them, and one or two story choices that cost either were enough to miss it. So we added the pre-review window.

[SLIDE 8] Getting the agent to use it took three tries. First we described the window in words, and the agent often marked it wrongly. So we made it arithmetic: months to review, worked out and written in every note. Then the model counted the first review from month one instead of the start, so its window came a month late. Stating that month zero is the start fixed that. And a clause about the deadline quarter, placed next to the window rule, made the agent mark that quarter as inside the window, so we removed it.

[SLIDE 9] Here is one of our v5.4 runs, from month three to the first review. Watch the note: months to review and the window, every turn.

[CLIP: `make replay`, run v5.4-A, months 3 to 6, about 30 s, no narration. Crop or blur event and option text so only the stats and the agent's notes show: no story text on screen.]

[SLIDE 10] We also tried more, and dropped it: rules that need the agent to carry state across quarters, like trend marks for each stat or a running count of risk reduction, and a stronger rule that put the window above every other preference. The agent didn't apply them reliably, and the extra note fields made every later call longer. None of them is in this version.

[SLIDE 11] We kept a change only when the average over several runs said it helped, never on one good run. [CHECK when v5.4-C is in: keep the next sentence only if the 3-run mean is above 65.4.] On our local runs, v5.4's average is above our Round 1 version's.

[Hand-off] Rutvi will now explain how we used scripts and references, how general the Skills are, and what we learned about agents and Skills.

---

## Part 2: Rutvi (about 4.2 minutes)

### Opening and question 3: Why we did or did not use scripts and reference files (about 85 s)

[SLIDE 12] Hi, I'm Rutvi, also from team PHP Security. I'll answer the last three questions, starting with scripts and reference files.

[SLIDE 13] The agent's state is a handful of numbers, and the model compares them easily. On this platform every call sends the whole conversation again, so a script call or a file read costs as much as hundreds of words of Skill text. That's why the decision rules live in the Skills. Our one reference file restates the published rule tables, with its source, and the agent reads it only if it hasn't seen the in-game handbook.

[SLIDE 14] We still built a script prototype: a quarter-end planner, and we ran it on the real platform. The model called it correctly at every quarter end and followed its plan exactly. But the run still failed, for a reason the script couldn't touch: Output lost in story choices. So this version keeps the rules in the Skills.

We also kept effect numbers out of the Skills. The game shows quarterly effects in every observation, so the agent reads them live instead of trusting numbers we wrote down.

### Question 4: How general and robust the Skills are (about 90 s)

[SLIDE 15] Next, how general and robust the Skills are.

[SLIDE 16] Nothing in the Skills recognises a specific event. Story options are judged by their kind: principled, cooperative, effortful, boundary, passive, hostile, risky, or costing money. That works for new events, new wording and a new order of options.

Numbers come from the run itself. If an action's effects change, the agent sees the new numbers in the observation. If a story choice surprises it, it can check the game log and note the lesson. The safety bands are our own margins, and apart from the published review calendar, no rule is tied to a month. The pre-review window works the same way: each turn the agent computes it from the review month the game reports, with no numbers from our dataset.

[SLIDE 17] For robustness, the agent's note carries its whole state, so it can rebuild after a context reset or a restart. And our errors rule always falls back to the safest valid option, never to a new game. The honest weak point is that our cue table is a prior: if an option behaves against its wording, the agent only learns that by measuring.

### Question 5: What we learned about agents and Skills (about 75 s)

[SLIDE 18] Finally, what we learned about agents and Skills.

[SLIDE 19] Skills gave the agent what it doesn't have by default: a plan over four years, priorities it doesn't re-argue every turn, and discipline about tools and tokens. Without them, a model plays each event well on its own terms and drifts over 48 months.

But Skills are only text. They can't force the model to follow them, and the model's own habits stay. Ours sometimes forgot the action call, and its reasoning length was beyond our control. So the biggest wins came from deciding what the agent should not do, and from giving it a memory it can rebuild from. This round taught us one more thing: a rule is followed when the state it needs is computed and written in the note every turn. When a rule asked the model to remember something from earlier turns, it slipped. And we learned to measure, not hope: we only trusted changes that held up on the average.

### Close (about 10 s)

[SLIDE 20] Thanks for watching. The design documents describe each Skill in detail.

---

## Before recording

1. Every claim was checked against the v5.4 Skills (`15f8be2`) and `solution/design/` on 28 October; re-check only if the Skills change.
2. Fill the two placeholders (opening and slide 1) once v5.4-C is in, and apply the slide 11 check.
3. Record the replay clip with `make replay` on run v5.4-A, months 3 to 6, cropped so no event or option text shows.
4. Read each part aloud with a timer: Part 1 at most about 5 minutes 20 including the clip, Part 2 at most about 4 minutes 20 (9 minutes 40 together). If over, trim the effect-numbers paragraph of question 3 first, then the scoring paragraph of question 1.
5. Stitch Part 1 then Part 2, check the total is under 10 minutes, export as `presentation.mp4`, and put it in `solution/`.
