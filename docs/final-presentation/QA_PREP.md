# Q&A prep: Career Survival Agent (Team PHP Security)

Two minutes of Q&A leaves room for 3 or 4 questions. For each one, **say the short answer first (one sentence)**, then give one piece of evidence, and stop. The detail below is there so you understand the answer fully and can handle a follow-up. Don't read it out.

**Owner:** **K** = Kshitij, **R** = Rutvi. The other person adds one sentence only if something important was missed.
**Backup slides:** 11 no dev data · 12 tokens · 13 version table · 14 why no scripts · 15 risks and mitigations.

---

## A. Design and architecture

### A1. Why Skills only, with no scripts? *(K, backup slide 14)*
**Short answer:** We tested a script version, and the script was followed perfectly but the game was still lost, because what decides a run is judgement on story text, not arithmetic.
**Detail:**
- On branch scripts-v5 we gave DeepSeek a quarter-planner script. The platform test passed: it called the planner exactly once at every quarter end and bought exactly the Energy the script printed.
- The run was still dismissed at month 24 (score 20.40, never promoted). The planner only covers quarter ends. Four story choices that cost Output before month 6 left Output at zero for the first review, and that is what lost the game.
- Our bot benchmark agreed: the script policy scored a 44.4 mean and finished 48% of games, against 46.7 and 54% for the v4.1-equivalent rules.
- The state is a handful of numbers that a model can compare directly. A script adds tool calls (which means more tokens, 10% of the score) and another way to fail, without solving the hard part.

### A2. Why four Skills, and how did you divide them? *(K)*
**Short answer:** One Skill for each kind of decision, so the agent only loads the rules it needs, and each Skill stays short enough to follow reliably.
**Detail:**
- **career-run-loop** is the entry point. It sets the priorities (survive to month 48, avoid persistent weakness, climb early, finish safe), the turn protocol (observe, then one game call), the note schema and end detection.
- **state-assessment** sets the mode (Recover / Balanced / Push), finds the weakest growth stat, tracks the review calendar and pre-review window, and keeps the hidden-risk ledger.
- **event-choice** gives the ordered filters for story options (Health, then risk cues, then money, then growth), followed by mode-based tie-breakers.
- **quarterly-plan** spends the 3 Energy points and picks the main action.
- Each Skill is about 1,000–1,100 words (about 4,100 in total), written as numbered steps with one rule per line, because a smaller model follows numbered steps better than prose.

### A3. take_action returns no state. How does the agent keep track? *(K)*
**Short answer:** It observes before every decision, and every action carries a fixed 40-word note holding the mode, the key stats, the risk ledger and the next review date.
**Detail:** The note is the agent's memory. If the context is compressed or reset, the agent reads its last notes and rebuilds its state. Keeping the note short matters because everything written is resent on every later call, about 460 calls per run.

### A4. Why only one game call per turn? *(K)*
**Short answer:** JiuwenSwarm runs tool calls made in the same turn in parallel, so a second call can act on state that the first call has already changed.
**Detail:** We saw this in testing, so the turn protocol is always observe, then exactly one take_action. It costs a few more calls, but it removes a whole class of wrong-option and stale-state errors.

### A5. The score weights aren't published. How do you know them? *(K)*
**Short answer:** We derived them from the runner's own score breakdown on a dev run, and we say so on the slide.
**Detail:** The breakdown showed career level 30, wealth 20, health and dignity 15, skill 15, risk control 10 and network 10. We used the weights only to set priorities (promotion first). No weight appears as a rule or a number in the Skills.

### A6. Why single-agent mode and not a team of agents? *(K)*
**Short answer:** The competition rules require `"mode": "agent"` in the submission. It also suits the game: there is one state and one action per step, so several agents would add coordination tokens without adding information.
**Detail:** Our logs show zero task_tool (sub-agent) calls.

---

## B. Decision logic

### B1. What exactly triggers Recover mode? *(R)*
**Short answer:** Health or Dignity reaching 4, any stat falling twice in a row, or a warning from the game.
**Detail:** It reacts to **trends and warnings**, not only to fixed values, so it still works if the real failure thresholds differ in the official dataset. Push mode is allowed only when nothing is close to a limit. Balanced is the default.

### B2. How do you handle hidden risk you can't see? *(R)*
**Short answer:** The agent keeps its own risk ledger in the note. It counts the HiddenRisk shown in quarterly effects plus every risky story choice, defuses at 2 or more, and lays low only on current evidence.
**Detail:** In early tests a Claude stand-in kept a "high risk" reading for eight months after the game had reassured it. It laid low for whole quarters and missed promotions. So the rule became: **the risk signal is only the most recent risk remark**, and a stale remark never counts. After an incident, a fixed caution window applies until two quarter ends have passed.

### B3. Why apply for a key project every quarter? Isn't that risky or costly? *(R)*
**Short answer:** It's the only main action that raises Skill, Network and Output together, and those are what the review weighs.
**Detail:** In the bot tests, policies that replaced it completed 35–47% of games, against 56–63% for policies that kept it. Wellbeing is protected separately, through the Health filter and Recover mode, so the agent doesn't have to give up growth to stay safe.

### B4. In what order do the story-choice filters run, and why that order? *(R)*
**Short answer:** Health first, then risk cues, then money, then growth. Survival comes before score.
**Detail:**
1. Health is 5 or lower: no options that cost Health.
2. The option hints at a shortcut or cover-up: rejected.
3. Wealth is near zero: no money costs.
4. Before the first promotion: protect Network and Output.

After the filters, the mode and tie-breakers pick among the options left. The order is the same as the priorities in career-run-loop.

---

## C. Evidence, testing and results

### C1. "7 of 7" is a small sample. Is it really meaningful? *(R or K)*
**Short answer:** It's small, and we say so. But it is consistent with no exceptions, it has a clear mechanism, and it matches the score gap.
**Detail:** Every run with at most one Output-costing story choice before month 6 was promoted at month 6. Every run with two or more was not. The mechanism makes sense: the review weighs Output, and those choices directly lower it. The outcome gap is large (65–77 against 47–63), far bigger than the ±6 run-to-run noise. We treat it as a strong pattern, not a law.

### C2. Why did v5.4 beat v4.1 locally but lose officially? *(R)*
**Short answer:** Mostly noise and small samples. One run moves about ±6 points, and we had only 3–4 runs per version.
**Detail:** Locally v5.4 averaged 71.83 over 3 runs and v4.1 averaged 65.41 over 4. Officially v5.4 scored 57.92 and v4.1 scored 71.72 and then 73.35. Each official score is itself a mean of three runs on a different dataset. With samples that small, a 6-point local gap isn't significant. Two separate official evaluations both favoured v4.1, so we trusted them over our local ranking. The lesson: run 10 or more games per candidate before switching.

### C3. Why resubmit an older version? *(R)*
**Short answer:** Stage 1 keeps a team's best valid score, so resubmitting v4.1 could only help, and the official evidence favoured it.

### C4. How did a rule-based bot help, when the real agent is an LLM? *(R)*
**Short answer:** The bot let us test *quarterly policies* for free, over more than 1,100 games on the real MCP server, which separated policies that one or two paid runs never could.
**Detail:** For example, the bot showed the value of the key project, and that "lay low on any risk" led to more dismissals. We used the bot only for policy choices, never for story-text knowledge. Its learned table never went into the Skills.

### C5. Why test with Claude Haiku when the official model is DeepSeek? *(R)*
**Short answer:** Haiku runs checked that the Skills were followed (rule adherence), not the score. They were free, and a guard locked them to the five game tools and to reading only the Skills.
**Detail:** Any score decision was made on DeepSeek runs on the official stack. Haiku was a cheap way to catch unclear wording, such as the stale-risk problem, before spending credit.

### C6. How did you stay within USD 50? *(K)*
**Short answer:** One paid run at a time, each approved in advance, with a watchdog that aborted runs early on token, cost or loop limits.
**Detail:** In total we spent about USD 44.5 over 20+ Skill versions. The watchdog projected tokens and cost from the run's own slope and stopped runs that broke the limits or got stuck in observe loops. We also tuned it when it produced false aborts. Every run and its cost is logged in our dev log.

---

## D. Generalisation, robustness and fair play

### D1. Did you overfit to the development dataset? *(R, backup slide 11)*
**Short answer:** No. The Skills contain no event knowledge, no dev text and no month schedules, and a scanner enforces this.
**Detail:**
- Every rule is tagged with its source: public docs, the handbook, a live value or a dev observation. Rules that depended only on dev data were removed.
- `devtext_scan.py` fails on any 5-word overlap with dev story or remark text, and we ran it after every Skill change.
- Story options are judged by their *kind* (honest, cooperative, risky, costly), not by which event they belong to.
- Our official scores (71.72, then 73.35 on unseen data) are the best evidence that the design generalises.

### D2. What happens if the game settings change, for example different review timing or thresholds? *(R)*
**Short answer:** The agent reads the calendar and the numbers from the run itself, so the rules move with them.
**Detail:**
- The agent notes when reviews actually arrive and plans its build and deadline quarters from that.
- Quarterly effects, including hidden risk, are read from each observation, and story effects are measured from the log when it matters.
- Recover mode reacts to trends and warnings, so it doesn't depend on where the real failure thresholds sit.
- The 40-word note means long or interrupted runs behave the same as short ones.

### D3. What's the weakest part of your design? *(R, be honest)*
**Short answer:** Two things. The option-cue table is a prior, and v4.1 still uses some absolute margins.
**Detail:**
- If a dataset's option wording runs against its real effect, the agent loses some score before measurement and Recover mode correct it.
- v4.1 uses absolute margins such as "Network 2 or lower". In v5.x, Rutvi's review replaced these with relative bands. The plan is to bring that improvement back into v4.1 and test it properly.

### D4. Did you read the engine, database or data files? *(R)*
**Short answer:** No. We interacted only through the CLI and the five MCP tools.
**Detail:** Engine databases, `.data` files and engine package internals were excluded from every search by rule. We read only JiuwenSwarm and runner source from the official install, which is allowed.

---

## E. Tokens and efficiency

### E1. Why 1.4–1.6M tokens per month, when 500k is full marks? *(K, backup slide 12)*
**Short answer:** Most of the cost is history being resent, and its size depends on how long the model thinks per action, not on how we word the Skills.
**Detail:**
- In run 1, take_action replies were 41.9% of tokens, observe results 23.6% and the resent baseline 20.5%.
- About 200 thinking tokens per action gave 0.94M a month; about 600 gave 1.45M. The same v5.4 Skills ranged from 936k to about 1.5M per month across runs.
- 58% of the 36.7k first-call baseline is JiuwenSwarm's 40 built-in tool schemas, which are outside our control.
- Wording changes (a terse-reply cap, a "lean" version) did not move it. The real lever is shorter reasoning per action, which is our next step.

### E2. Why not just make the Skills shorter? *(K)*
**Short answer:** We did keep them short, at about 1,000 words each, but the Skills are a small, fixed share of the cost. Thinking and replies dominate. Cutting rules risks the promotions that make up most of the score.

---

## F. Agents and Skills (the reflective questions)

### F1. What do Skills add to an agent, and where do they fall short? *(K or R)*
**Short answer:** Skills give an agent priorities and a repeatable procedure. They fall short whenever a rule depends on state the model has to remember instead of read.
**Detail:**
- **They add:** a fixed order of priorities, a turn protocol that prevents whole classes of errors, and domain judgement packaged as cues, such as how to read a risky option.
- **They fall short:** rules that need the agent to carry state across quarters (trend marks, counts, precedence chains) were not applied reliably, and the extra note fields made every call longer. A rule is followed reliably **when the state it depends on is computed and written into the note every turn**.
- Skills also can't remove model variance: the same Skills produced 56–72 locally.

### F2. If you had another week, what would you do? *(K)*
**Short answer:** Make one targeted change and test it properly.
**Detail:** Add only v5.4's numeric pre-review protection to v4.1, cut thinking length per action to bring tokens toward 500k a month, and run 10 or more paid games per candidate before choosing.

### F3. What was the hardest bug or surprise? *(R)*
**Short answer:** The stale risk signal. The agent kept acting on an old "high risk" remark for eight months and hid instead of growing.
**Detail:** We fixed it by making the risk signal only the latest remark, and by allowing Lay low only on current evidence. A runner-up surprise: the agent counted the first review from month 1 instead of month 0, which shifted the pre-review window by a month. One explicit sentence fixed it.

### F4. How did you split the work? *(both, adjust to what's true)*
**Suggested answer:** Kshitij led the agent runs, the testing pipeline (bot, watchdog, run queue) and the paid-run budget. Rutvi led the Skill review, including the relative bands in v5.x, plus analysis and documentation. We made every version decision together.
*(Check this against what you actually did and change it before presenting.)*

---

## Numbers to have ready

| Fact | Value |
| --- | --- |
| Best official score (Stage 1) | **73.35** (v4.1, final round); 71.72 at cut-off 1 |
| Rank after Stage 1 | **8th**, in the Top 10 |
| v4.1 local paid runs | 4 runs, mean 65.41, all reached month 48 |
| v5.4 | 3 runs, local mean 71.83; official 57.92 |
| First-review promotion effect | 65–77 if promoted at month 6, 47–63 if later |
| Output-cost pattern | 7 of 7 runs with 2+ Output-costing choices before month 6 missed the promotion |
| Bot games | 1,100+ on the real MCP server |
| Skill versions tested | 20+ |
| Spend | ~USD 44.5 of 50 |
| Run-to-run noise | about ±6 points |
| Tokens (v4.1) | 1.42–1.56M per month, token score 58–63 |
| Skills size | 4 Skills, about 4,100 words, no scripts |
| Final competition score formula | 0.70 × Stage 1 + 0.30 × expert review |
