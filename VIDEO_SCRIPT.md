# Video script (presentation.mp4), Round 2 version

For the Skills on `rutvi/round2-v7` (v5.2 + G1–G5 + A–C + V1–V8). Target about 8 minutes, about 1,200 spoken words; the limit is 10 minutes. English. Two speakers (K = Kshitij, R = Rutvi); one person on camera is fine. The five questions are answered in the required order. Lines in [brackets] are stage notes, not spoken.

Keep it consistent with `solution/design/` and the Skills as submitted. Do not mention event titles, story text or numbers from the development game on camera. If a different version is submitted, change section 2 and the closing summary to match it.

---

## Opening (15 s)

K: We're team PHP Security, Kshitij and Rutvi. Our submission is one JiuwenSwarm agent with four Skills that play the 48-month career simulation through the five official game tools.

## 1. How we thought while designing the Skills (about 90 s)

R: We started from the scoring, not the story. A run that ends early keeps only the state at exit, and the live score is the mean of three runs. So the first job is to finish every run reliably, and only then to grow.

K: Then we looked at what the agent actually decides. Story events have text options with hidden effects. Quarterly Energy and the quarterly main action show their effects. Behind all three is one question: how healthy, how exposed and how close to a review is the career right now? So one Skill answers that question, one Skill handles each kind of decision, and one runs the loop.

R: The answer to that question is a mode: recover, balanced or push. Recover fires on trends and warnings, not only on low values, because every published failure is "something stayed bad for too long". Each half-year has a build quarter and a deadline quarter before the review.

K: And we designed for cost. The whole conversation is resent on every call, and a game is about 460 calls. So the agent writes one line of reasoning, makes two calls per decision, and carries its state in a short fixed note that it can rebuild from after a context reset.

R: [show `skills_design.md` section 1] Two rules shaped how every Skill is written: numbered steps with filters before preferences, and the deciding condition written out where it is used, not referenced from somewhere else. Both came from the logs.

## 2. What the logs showed, and what we changed (about 150 s)

K: We tested three ways: a bot that plays with fixed rules and no model, test games with a small model reading only our Skills, and runs on the official setup with the designated model. Every game is logged the same way, so we can compare versions on the mean, not on the best run.

R: Early logs showed the small model skipping rules written as prose, so every Skill became numbered steps with filters first.

K: The runs on the official setup showed what decides a career. The runs that were promoted at the first review were the ones that gave up the least Output in story choices just before it. So we added a pre-review window: in the months before each review, story choices protect Network and Output, the agent starts no formal escalation, and it prefers a partial yes to a flat refusal.

R: The biggest story is risk. In one test game the agent wrote "risk high" in its note for seven months and never changed what it did, and a second incident ended the run. The rule said "current risk evidence", defined in another step. The mode sat earlier in the note than the signal, so it was copied forward. And the deadline top-up outranked Defuse. We fixed all three: the trigger is written in full in every mode check, the agent sets the signal first and recomputes the mode every turn, and real risk evidence now beats the top-up. In the retest every high-risk note was in recover mode.

K: Then the opposite problem appeared. With the signal now taken seriously, one game kept an old warning for a year and a half after the remarks had turned reassuring, and laid low quarter after quarter. The rule said "the latest remark about risk", and a reassuring remark wasn't read as one. Now any new remark, warning or reassuring, replaces the signal. We also saw warnings come and go between two quarter ends, so the agent never defused. Now a warning at any point in the quarter buys Defuse at the quarter end, without giving up the key project. Over three test games before and three after, the average went up, incidents went down, and the long runs of stale warnings disappeared.

R: Two more came from reading notes closely. The agent sometimes counted a bad-sounding story outcome as a real incident and laid low for no reason, so now only the game's own incident message counts. And when risk and a weak review collided, the rules disagreed. We decided: after a D grade, the key project stays and Energy handles the risk, because a second weak review ends the run for certain.

K: Not every idea worked. We checked whether more option types should count as risky, using every logged game. Apart from shortcuts and cover-ups, nothing stood out, so we left the list alone.

## 3. Why we did not use scripts (about 45 s)

K: We built a quarter-end planner script and tested it on the official platform. The model called it exactly once every quarter and bought exactly what it printed, so scripts do work there. But on our bot the scripted policy scored below the same rules written as Skill steps, and the run that used it was lost on story choices, which a quarter-end script can't reach. The state is a handful of numbers the model compares easily. So there are no scripts, and nothing of ours runs in the evaluation environment. There is one reference file: the published rule tables with their source, read only if the agent hasn't seen the in-game handbook.

## 4. How general and robust the Skills are (about 75 s)

R: Nothing recognises a specific event. Story options are judged by kind: principled, cooperative, boundary, risky, costly. Quarterly effects, including hidden risk, are read from each observation.

K: We also reviewed every number in the Skills against the published rules, assuming the evaluation data and parameters will be different. Where a stat has no published scale, the trigger is relative to the run: Network is low at zero, after two falls, or below half its high at the current level. The risk total counts risky choices, not their printed size. Early-game rules have a time limit. If risk remarks are rarer, the risk total stands in. If Energy costs change, the priorities keep their order. And the first review is stated as month six on the published calendar, after one model counted it as month seven.

R: The honest limit is the cue table. It's a prior. If options behave against their wording, the agent has to measure and recover, and that costs some score first.

## 5. What we learned about agents and Skills (about 70 s)

K: Skills give the agent what it lacks by default: fixed priorities across 460 calls, one shared definition of the state, an order for checking conditions, and a memory format. That makes runs consistent with each other, which matters when the score is a mean.

R: But a Skill can say what to do, not make the model do it. Our agent recorded the right risk signal and didn't act on it. Another copied its own note forward and ignored good news. One phrase was read two ways by two models. Each time, the fix was in how we wrote the rule: where the condition sits, in what order, and which fields the note makes visible.

K: And every word costs tokens on every call. So we add a rule only with log evidence, and remove a duplicate whenever we add one. For us a Skill is less a manual and more a contract: when to use it, what to decide, and what to do near a limit.

## Close (10 s)

R: Thanks for watching. The design documents have the full evidence table and every rule in detail.

---

Spoken words: about 1,200, roughly 8 minutes at a normal pace. If the Round 2 runs on the designated model show something new, add one sentence to section 2 ("On the official setup we saw ___, so we changed ___") and trim section 5 to stay under 8 minutes.
