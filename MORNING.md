# Morning summary (26 October)

No paid runs, **USD 0 spent**. Everything is on branch `overnight-2026-10-26`, pushed to the private GitHub repo. `main` is untouched.

## What we found

Bot evidence: about 2,400 dev games through the official MCP server, no model. Details: `MECHANICS.md`.

1. **Story choices decide most runs.** With random story picks, every quarterly policy died within about 7 months. Story options are where Health is lost and where most hidden risk comes from. Shortcut options *look* good on visible stats.
2. **Trust crisis (second serious risk incident) is the top killer,** then **dismissal**. Dismissal means two D grades, which only happened to players still at the entry level at the 3rd and 4th review. C grades are survivable; the first review is always weak.
3. **Grades follow level.** Leaving the entry level by the 2nd review is the key early milestone.
4. **Quarterly rules that win** (100 games each, ± 5 points):
   - Skill learning paired with Health recovery.
   - Apply for a key project as the main action nearly every quarter.
   - A 1-point Output push before each review.
   - Lay low on moderate risk evidence.
   - Our v1 rules: 53% completion. **v2.1: 63%.** High-intensity-work push: 15%.
5. **Robustness:** under much worse story choices, only the policies with the cheap Lay-low risk response held up. The v2.1 rule adds it without cost in the good case.
6. Your manual lessons hold:
   - Health binds first.
   - Ambitious options cost Health.
   - The HR line is an escalating risk gauge, but it doesn't always warn in time.
   - Events chain into follow-ups.

## What changed in the Skills (v1 → v2.1)

- **Main action:** key project in almost every quarter, including before reviews and after a C. It was Report results.
- **Energy:** Skill learning plus Health recovery from month 9; 1-point actions in the opening two quarters; 1-point Output push in the deadline quarter.
- **Risk:**
  - A risk ledger in every note.
  - Lay low and Defuse once the ledger reaches 2, the risk signal is high, or there was an incident in the last 6 months.
  - Much stricter after a first incident.
- **Unchanged rules you asked for:** observe before every decision, one game call per turn, rebuild after promotion, fixed note schema.
- **Cue table:** checked against about 30,000 measured story choices. One row softened.

Design docs and the video script match v2.1. `DEV_LOG.md` lists every change with its evidence, plus what was tested and rejected.

## Ready

- **`solution/`** passes `validate` except for the empty `presentation.mp4`.
  - Team **PHP Security**, submission `php-career-survival`.
  - Every Skill is under about 1,100 words.
  - No dev text in it (scanned).
- **`dist/preliminary.zip`** (team PHP Security). Upload it if you haven't.
- **`RUN_PLAN.md`:** exact commands, what to measure, abort rules, and a budget of about 15 runs.
- **`tools/play_agent.sh`:** one paid run, then logging (`tools/gamelog`) and `tools/analyze_run.py`. **Untested on a real run**, only on a synthetic run folder.
- **`VIDEO_SCRIPT.md`:** about 7 minutes; question 2 has one slot to fill from the first paid runs.
- **`make setup` done:** the official install step loads all four Skills, and the manifest instruction lands in the agent's identity prompt.

## Needs your decision

1. **Approve paid run 1** when the key arrives. v1 must be submitted before **24:00 tonight (27 Oct cutoff)**, so we need runs 1 and 2 today. Put the key in `vendor/techarena-career-sim/.env` yourself.
2. **Merge `overnight-2026-10-26` into `main`.** I suggest squash-merging, or merging without the final "Checkpoint" commit (it holds only auto-generated summaries).
3. **Before open-sourcing:**
   - `tools/bot/bot.py` keyword lists contain a few short phrases taken from dev option text.
   - `docs/brief/` is a copy of the organisers' docs.
   - Both are fine for a private repo; decide whether to scrub them before publishing.
4. **Discord questions:** `DISCOVERY.md` §6. Most important are the deadline and whether the official run limits context, iterations or time.
5. **Video:** record after the first paid runs.

## Caveats

- The bot is not the LLM. The quarterly conclusions are solid, but how well the agent reads story options, follows the Skills and uses tokens is unknown until run 1. That run decides the next changes.
- Tokens per month is still an estimate (~0.9M, which would score about 85 on token efficiency).

If anything breaks: `PROGRESS.md` explains how to resume. `tools/bot/resume.sh` restarts the experiments, though all planned games are finished.
