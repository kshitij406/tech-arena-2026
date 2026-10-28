# Video script (presentation.mp4), Round 2

Two separately recorded parts, stitched in this order. **Part 1: Kshitij** (opening, questions 1 and 2). **Part 2: Rutvi** (questions 3 to 5, close). Each part stands alone: its own short greeting, its own hand-off.

- **Length:** at most 10 minutes in total. As written (130 words a minute): Part 1 about 5.5 minutes (651 spoken words, plus a 30 s replay clip), Part 2 about 3.9 minutes (509 words), about 9.4 minutes together, leaving room for the title slide and the stitch.
- **Order:** the five questions must be answered in order, so Part 1 must not touch questions 3 to 5, and Part 2 must not go back to 1 or 2.
- **Rules for what we say:** English only. Never say event titles, story text, thresholds, or numbers taken from the development game (stat values, months of specific events). The exceptions are our own results, said as ours: the local paid-run scores in the opening and the token counts on slide 13. Talk about what we observed, in general terms.
- **Tone:** this is a conversation, not a reading. The lines are written the way we talk; it's fine to rephrase a sentence on the day as long as the facts stay the same.
- **Must match the submission:** the video is judged together with `solution/design/`, so it describes the submitted version: Skills v5.4 (commit `15f8be2`, tag `round2-final`).
- **Recording:** same framing and background for both parts if possible, landscape, 1080p, clear audio. Real people on camera; slides are optional.
- [Stage notes in square brackets are not spoken.] **[SLIDE n]** means: show slide n of the animated deck, `docs/video/deck/present.html` (`#sn` jumps to it; `slides.pdf` has the same slides as a static fallback), before saying the passage that follows; let its build finish first. `docs/video/RECORDING.md` has the full slide-to-line map and recording steps.

---

## Part 1: Kshitij (about 5.5 minutes)

### Opening (about 40 s)

[SLIDE 1] Hi, I'm Kshitij, and together with Rutvi I make up team PHP Security. We built a JiuwenSwarm agent, in single-agent mode, that plays the whole 48-month career game using four Skills. This is our Round 2 version, v5.4. On our own local paid runs, so not official scores, it's scored 65.66, 76.88 and 72.96, a mean of 71.83. Our Round 1 version averaged 65.4 on the same setup. I'll take you through how we designed it and what changed this round, and then Rutvi takes over.

### Question 1: How we thought about designing the Skills (about 105 s)

[SLIDE 2] So, question one: how did we think about the design?

[SLIDE 3] We started with how the game is scored, not with the stories. If a run ends early, you're scored on the state you leave in, and a version is judged on the average of three runs. So job one is finishing every run. Growing the career comes after that.

[SLIDE 4] Then we looked at what the agent actually has to decide. Story events, where you don't see the effects. Quarterly Energy, where you do. And one main action each quarter. Underneath all three is the same question: how healthy is this career, how exposed is it, and how close is the next review? So one Skill runs the loop, one answers that question as a mode, recover, balanced or push, and the other two make the decisions. The filters always run first, so no preference can sneak back an option that hurts Health or adds hidden risk.

[SLIDE 5] Each Skill is a short numbered procedure, about a thousand words, and every rule has to point back to something we saw in the logs. This round added two things. A pre-review window: in the months right before a review, story choices protect Network and Output first. And a Boundary cue, because saying no or protecting your rest is often the right call, but it usually costs Network or Output, and the agent should count that.

### Question 2: What the logs showed, and what we changed (about 150 s, plus the 30 s clip)

[SLIDE 6] Question two: what did the logs show, and what did we change?

[SLIDE 7] The big one came from our Round 1 runs. The first promotion wasn't really decided at the quarter end. By then, the plan had Network and Output right where the review needed them. It was decided in the story events after that, where one or two choices that cost Network or Output were enough to miss it. And missing the first promotion can cost you a year. That's where the window came from.

[SLIDE 8] Getting the agent to actually use it took three tries. We first wrote the window in plain words, and the agent kept getting it wrong. So we turned it into arithmetic: months to review, worked out and written into every note. Then the model counted from month one instead of month zero, so its window opened a month late. One line fixed that: month zero is the start. And a sentence about the deadline quarter, sitting right next to the rule, pulled that quarter into the window as well. This is the commit where we took it out.

[SLIDE 9] Here are the real notes from one of our v5.4 runs, up to its first review. Watch the end of each line: months to review, and the window switching on.

[CLIP: `make replay`, run v5.4-A, months 3 to 6, about 30 s, no narration. Crop or blur event and option text so only the stats and the agent's notes show: no story text on screen.]

[SLIDE 10] We tried more than we kept. We had rules that asked the agent to track things across quarters, like trend marks for each stat or a count of risk reduction, and a version where the window overrode everything. The agent didn't apply them reliably, and the extra fields nearly doubled the length of every note, which then gets resent on every call. None of that made it in.

[SLIDE 11] We only kept a change when the average over several runs backed it up, never because of one good run. And on our local runs, v5.4's average sits above our Round 1 version's.

[Hand-off] Over to Rutvi for scripts, robustness, and what all this taught us about agents and Skills.

---

## Part 2: Rutvi (about 3.9 minutes)

### Opening and question 3: Why we did or did not use scripts and reference files (about 90 s)

[SLIDE 12] Hi, I'm Rutvi, also from PHP Security. I'll pick up at question three: scripts and reference files.

[SLIDE 13] One thing you notice quickly on this platform: every model call sends the whole conversation again. This is one of our real runs. The input starts at a few tens of thousands of tokens and climbs to almost three hundred thousand by the end. So a script call or a file read isn't free. It's one more full call. That's why we kept a single reference file, the published rule tables with their source, and the agent only opens it if it hasn't read the in-game handbook.

[SLIDE 14] We did try a script. In Round 1 we built a quarter-end planner and ran it on the real platform. The model called it every time and followed it exactly, and the run still failed, because the losses were in the story choices, and a planner only runs at quarter ends. This round settled it for us. The fix for the first promotion turned out to be the window, and the window is arithmetic the model does itself and writes in its note. It didn't need a script, so v5.4 doesn't have one.

### Question 4: How general and robust the Skills are (about 85 s)

[SLIDE 15] Question four: how general, and how robust, is this?

[SLIDE 16] Nothing in the Skills knows a specific event. Options are judged by the kind of option they are: principled, cooperative, effortful, risky, and now boundary. A new event, new wording, a different order, it's all handled the same way. The effects come from the run, too. The game shows quarterly effects in every observation, and if a story choice surprises the agent, it can check the log.

[SLIDE 17] The window works the same way. It isn't a list of months from our dataset. Each turn, the agent takes the month its last grade actually arrived and counts from there, so if the reviews moved, the window would move with them. The month-zero bug taught us something too: write your conventions down, or the model quietly picks its own. And because the note carries the whole state, the agent can pick up again after a context reset. Our honest weak spot is still the cue table. It's a prior, so if an option behaves against its wording, the agent only finds out by measuring.

### Question 5: What we learned about agents and Skills (about 50 s)

[SLIDE 18] And the last question: what did we learn about agents and Skills?

[SLIDE 19] The clearest lesson this round: the model follows a rule when the state behind it is worked out and written down every turn. The window worked once it was a number in every note. The rules that asked it to remember things from earlier quarters slipped. Skills give an agent things it doesn't have on its own: a long-term plan, fixed priorities, some discipline about tools and tokens. What they can't do is make it comply, or change its habits. So we wrote less, had the agent write down what matters, and judged every change on averages rather than hope.

### Close (about 10 s)

[SLIDE 20] That's our Round 2 agent. Thanks for watching, and the design documents go into each Skill in more detail.

---

## Before recording

1. Every claim was checked against the v5.4 Skills (`15f8be2`) and `solution/design/` on 28 October; re-check only if the Skills change.
2. The numbers are final: three completed v5.4 runs, 65.66, 76.88 and 72.96, mean 71.83, said as our local paid runs, not official scores. (Another run, v5.4-C, was stopped by our own watchdog at month 34 and has no score.)
3. Record the replay clip with `make replay` on run v5.4-A, months 3 to 6, cropped so no event or option text shows.
4. Read each part aloud with a timer: Part 1 at most about 5 minutes 40 including the clip, Part 2 at most about 4 minutes 5 (9 minutes 45 together; 10 minutes is the hard limit). If over, trim the effects sentences on slide 16 first, then the scoring paragraph on slide 3.
5. Stitch Part 1 then Part 2, check the total is under 10 minutes, export as `presentation.mp4`, and put it in `solution/`.
