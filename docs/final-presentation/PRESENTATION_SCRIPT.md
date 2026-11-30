# Career Survival Agent: 5-minute final presentation script

**Team PHP Security**: Kshitij Jha (University of Kent) and Rutvi Patel (University of Birmingham)
**Format:** 5 minutes of talk, then 2 minutes of Q&A. Deck: `PHP_Security_Final_Presentation.pptx` (10 talk slides, then 5 backup slides for questions).

## Split at a glance

| Part | Speaker | Slides | Time | Words |
| --- | --- | --- | --- | --- |
| Opening, problem, architecture, key finding | **Kshitij** | 1–4 | 0:00 – 2:22 | ~340 |
| Decision logic, testing, results, generalisation, lessons | **Rutvi** | 5–9 | 2:22 – 4:50 | ~355 |
| Close | **Kshitij** (Rutvi nods) | 10 | 4:50 – 4:55 | ~10 |

Pace: about 145 words a minute. If you are behind at a checkpoint, shorten the next slide to its **bold** sentence.

**Checkpoints:** handover to Rutvi by **2:25**, slide 7 by **3:40**, slide 9 by **4:30**. About 700 words in total, an even split (≈350 each), which leaves ~5 seconds of slack.

---

## SLIDE 1: Title. KSHITIJ (0:00 – 0:22)

> Good afternoon. We're Team PHP Security. I'm Kshitij, from the University of Kent, and this is Rutvi, from the University of Birmingham.
> For the Career Survival challenge we built one JiuwenSwarm agent. It is guided by four Markdown Skills, uses no scripts, and plays the whole 48-month game through the five official MCP tools.

*[Click]*

## SLIDE 2: The challenge. KSHITIJ (0:22 – 1:00)

> The game runs for 48 months, with up to three story events a month. Most of their effects are hidden.
> Each quarter the agent spends three Energy points and picks one main action. Every six months a review can promote it or, after weak grades, dismiss it.
> And take_action returns no state, so the agent must observe before every decision.
> *(point at the chart)* From the runner's score breakdown, level and wealth make up half the score, and wealth follows level.
> So our design question became: **how do we get promoted early, and safely?**

*[Click]*

## SLIDE 3: Our agent. KSHITIJ (1:00 – 1:45)

> Every decision runs the same loop: **observe, assess, route, act.** The agent reads the state, sets a mode and a risk level, routes the decision to the right Skill, and acts.
> The four Skills split the work. *career-run-loop* holds the priorities and the turn protocol. *state-assessment* sets the mode, keeps the risk ledger and tracks reviews. *event-choice* handles story choices, and *quarterly-plan* spends the Energy.
> Two details matter. We make one game call per turn, because calls in the same turn run in parallel and can read stale state. And every action carries a 40-word state note, so the agent can recover after a context reset.

*[Click]*

## SLIDE 4: Key finding. KSHITIJ (1:45 – 2:22)

> This finding shaped everything. In our paid runs, those promoted at the **first review, at month 6, finished between 65 and 77**. Runs first promoted later **finished between 47 and 63**.
> The logs showed why. In **seven out of seven** DeepSeek runs, two or more story choices that cost Output before month 6 meant the promotion was missed.
> So, until the first promotion, every story choice protects Network and Output, and the main action is a key project every quarter.
> Rutvi will now show you how the agent decides.

*[Click, then hand over to Rutvi]*

---

## SLIDE 5: How the agent decides. RUTVI (2:22 – 3:02)

> Thanks, Kshitij. Every decision starts with a **mode**. **Recover** when Health or Dignity drops to 4, a stat falls twice, or a warning arrives. **Push** only when everything is safe, and **Balanced** otherwise.
> Story choices then pass **four filters in a fixed order**: Health when it's low, no shortcuts or cover-ups, no money costs near zero wealth, and protect Network and Output before the first promotion.
> Hidden risk is never shown, so the agent keeps its own **risk ledger** and defuses at two.
> In bot tests, dropping the key project cut completed games from about 60 percent to about 40.

*[Click]*

## SLIDE 6: Testing on a USD 50 budget. RUTVI (3:02 – 3:37)

> We had fifty dollars of API credit for the whole week, so we tested in three layers.
> A free rule-based bot played **over 1,100 games** on the real MCP server to choose the quarter-end policy.
> Claude Haiku stand-ins, locked to the five game tools, checked that the Skills were followed.
> Only then did we pay for DeepSeek runs, one at a time, with a watchdog and spend caps.
> The key number is **plus or minus six**: one run moves about six points either way.

*[Click]*

## SLIDE 7: Results. RUTVI (3:37 – 4:00)

> That noise showed in our results. Locally, v5.4 beat v4.1, **71.8 against 65.4**.
> Officially it was the reverse. v5.4 scored 57.9, while v4.1 scored 71.7 and then **73.35 in the final round**, which put us **eighth after Stage 1** and into this Top 10.
> Two official evaluations agreed, so we resubmitted v4.1.

*[Click]*

## SLIDE 8: Built to generalise. RUTVI (4:00 – 4:27)

> The official dataset is different, so we built for generalisation. The agent knows no specific events: it judges each option by its kind, whether honest, risky or costly.
> Numbers come from each observation, and rules fire on state and trends, never on month numbers.
> Our honest limit: the cue table is a prior. If wording misleads, measurement and Recover mode must correct course.

*[Click]*

## SLIDE 9: What we learned. RUTVI (4:27 – 4:50)

> Our biggest lesson about agents and Skills: **a rule is followed reliably only when the state it needs is written into the note every turn.** If a rule asks the model to remember, the model forgets.
> Next, we would add v5.4's pre-review protection to v4.1, cut thinking tokens, and run ten games per candidate.

*[Click]*

## SLIDE 10: Thank you. KSHITIJ (4:50 – 4:55)

> Thank you. We're happy to take your questions.

*(Leave slide 10 up. Jump to backup slides 11–15 only if a question needs them.)*

---

## Q&A plan (2 minutes)

- **Default owner:** Kshitij takes design, architecture, scoring and token questions. Rutvi takes decision logic, testing, results, robustness and fair-play questions. Whoever is not answering listens and adds one sentence only if something important was missed.
- **Keep each answer to 20–30 seconds.** With 2 minutes that leaves room for 3–4 questions. Open with the direct answer, then give one piece of evidence.
- **Backup slides:** 11 no dev data · 12 tokens · 13 version table · 14 why no scripts · 15 risks and mitigations.
- Full answers are in `QA_PREP.md`.

## Delivery tips

- Rehearse with a timer at least twice. Read aloud, the script takes about 4:50–4:55.
- On slide 4, **pause for a second after "47 to 63"**. It is the key number of the talk.
- Use "we" throughout. Hand over with eye contact: "Rutvi will now show you…" / "Thanks, Kshitij."
- Point at one thing per slide (the chart on 2, the loop on 3, the stat cards on 4, the orange bar on 7).
