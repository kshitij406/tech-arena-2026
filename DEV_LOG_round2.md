# DEV_LOG Round 2 (branch `round2-v5`)

Round 2 work log. Round 1 stays frozen on `main` (v4.1 `e0e89bf`, tag `round1`); this branch starts from `e0e89bf`. No paid model calls on this branch without Kshitij's approval.

## v5 (2026-10-26): boundary cue and pre-review protection window

Source: `ROUND2_ANALYSIS.md` (branch `round2-analysis`, `438019a`), proposals 1 and 2 only. Proposal 3 (a 1-point Health cost at Health 5) is **not** applied.

Changes, all in our own words, no option text, no frequencies or stat limits:
1. **event-choice cue table:** new row *Boundary* (declining a request, protecting rest or personal time, a polite "not now"): Health + or Dignity +; likely costs Network with the person turned down, or Output for the work put off. Two notes under the table: taking visibility at a peer's expense likely costs Network; a low-key version of a helpful gesture can avoid a cost.
2. **event-choice pre-review window** (new section; step 6 now applies "until your first promotion, and in every pre-review window"). From the deadline quarter end until that review's grade arrives:
   - the growth filter ranks above the mode rule and the in-every-mode preferences; the Health, risk and money filters (steps 3 to 5) still rank above it, as in v4.1's step order;
   - no optional new commitment, no formal escalation;
   - if every option costs, prefer losing Network over Output (our policy).
3. **state-assessment Step 5.4:** one sentence naming the window, so both Skills use the same definition. The window comes from `nextRev` (published six-monthly calendar before the first grade, then the agent's record of when grades arrive), and ends when the grade arrives.

Choices made while applying it:
- The window applies before **every** review, not only before the first promotion: the analysis' mechanism (losses after the last Energy are permanent until refilled by chance) is the same at later reviews. Say if it should be limited to the first promotion.
- The money filter is not mentioned in the brief; it stays above the growth filter (v4.1 order) so the Skill does not contradict its own step order.

Checks: words event-choice 1,099, state-assessment 1,065, quarterly-plan 1,095 (unchanged), career-run-loop 989 (unchanged). `python3 tools/devtext_scan.py solution`: clean. Runner `validate` on a scratch copy with a 1-byte placeholder video: all four checks OK (on the worktree itself only `presentation.mp4` is missing, as on main).

Test setup: `~/.claude/agents/skill-tester-r2v5.md` (haiku, same prompt as `skill-tester`, Skills path = this worktree) with `tools/hooks/skill_tester_r2v5_guard.py` (five game tools and Read under this worktree's `solution/skills/` only; checked: a Read of main's Skills is denied).

## Haiku test games on v5 (2026-10-27, no paid runs)

Player: claude-haiku through the dev MCP server, **not official platform** (not deepseek-v4-flash, no IDENTITY.md, no JiuwenSwarm prompt). First message: the runner's `play_headless.md` plus one line giving the Skills path.

Setup note: the new `skill-tester-r2v5` agent type was not loaded until after the games had started. So the games ran on the existing `skill-tester`, with main's `tools/hooks/skill_tester_guard.py` pointed **temporarily** at this worktree's `solution/skills/` only (a Read of main's Skills was denied, checked before the games). It was restored with `git checkout` straight after; main's tree is clean. Neither game read anything outside the worktree's Skills: both report that IDENTITY.md was blocked. Records: `gamelogs/games/2026-10-27_subagent_76ac8ab7…json` (label round2-v5-g1) and `…6433d6db…json` (round2-v5-g2), ingested with `--player "claude-haiku, not official platform"`. Untaken options were read from the testers' own transcripts; their effects come from our gamelog records.

| Game | Months | Ending | Score | Grades | Promotions (review month) | Network / Output going into each review vs the highest seen at that level in these two games |
| --- | --- | --- | --- | --- | --- | --- |
| v5-g1 | **48** | completed, 0 incidents | **68.0** | C C B B B A A A | L2 M5, L3 M17, L4 M23, L5 M47 | M5 N3 O3 (L1 6/3); M11 **N3/7 O6/7**; M17 N7/7 O5/7; M23 N22/21 O16/16; M29 N30/36 O20/30; M35 N36/36 O26/30; M41 N37/36 O26/30; M47 N34/36 O25/30 |
| v5-g2 | **48** | completed, 0 incidents | **70.1** | C B B B B A A B | L2 M5, L3 M11, L4 M23, L5 M41 | M5 N4 O3; M11 N7/7 O8/7; M17 N21/21 **O7/16**; M23 N21/21 O16/16; M29 N35/36 O21/30; M35 N36/36 O25/30; M41 N35/36 O27/30; M47 N37/41 O33/34 |

Compared with v4.1's two Haiku games (DEV_LOG "Haiku retest on Skills v4.1"): v41-g1 21 months, trust crisis, 23.2; v41-g2 48 months, 52.2; both first promoted at M11. On v5 **both games were promoted at the first review (M5)**, both completed, and both ended at L5 (68.0, 70.1). n = 2, a different model and different event draws, so this does not isolate the window rule.

**Did the window rule fire?** The agent never named the window ("window" and "pre-review" appear in no note or reasoning text). "Growth filter" is named 4 times in g1 and 2 times in g2. Choices inside the windows (story choices in the two months after each deadline quarter end):
- **Followed, Network over Output:** g1 M11 (mentoring intensity: took Output +2, Network −2, note "growth filter: protect Output"); g1 M46 and g2 M47 (declined an optional organiser role: Output up, Network down).
- **Followed, no costly option chosen:** most window choices in g2 (M5, M17, M23, M41 windows: almost no Network or Output losses).
- **Cost taken while a costless option existed (rule ignored):**
  - g1 M4: a fair rating at a friend's expense, Network −2, when recusing cost nothing. Refilled before M5.
  - g1 M16: the strongest principled refusal (Network −2) over a version costing Network −1 with Output +1.
  - g1 M29: a quality lecture (Network −2) over admitting the process was too rigid (Network +1). The note reads it as principled.
  - g1 M47: the boundary option (protect family weekend, Network −1, Output −1) at Health 10, when the delivery option cost only Health. The note cites "final year": the last-year "prefer the safest" preference beat the window rule, which is exactly what rule 1 forbids.
  - g2 M22: own visibility at a peer's expense (Network −1) when a neutral answer cost nothing. This is the new peer note, not applied. Refilled before M23.
- **No safe option (after the risk filter):** g1 M10–M11, the window that cost g1 its M11 promotion. The mentoring follow-ups (the other option was blame-shifting), a code-review block (the alternatives read as risk cues), and a refusal to leak to a competitor (boundary, Network −1; the alternative was gossip). Network fell from 7 to 3 across the window. That leaves the analysis' NS class unfixed by these two changes.

**Ambiguities the agent hit:**
1. **No formal escalation vs Network over Output** (g1 M22): the only options were escalating to senior leadership (Network −2, Output +1) or coordinating privately (Network +2, Output −1). Rule 2 forbids the first and rule 3 prefers it. The agent escalated. Promoted anyway at M23.
2. **Last-year preference vs window** (g1 M47): the agent read "prefer the safest option" as allowing a Network and Output cost. Rule 1 says preferences cannot bring back a struck option, but the agent did not apply it there.
3. No conflict seen with the Health or risk filters. The risk filter correctly outranked the window (g1 M10–M11).

## v5.1 (2026-10-27): window tie-break rules and a per-turn window field

Kshitij's three edits before any paid run:
1. **event-choice window rule 2:** prefer a private or low-key option to a formal escalation, even at an Output cost of 1, unless Output is at the highest seen at the current level. "Its level's limit" becomes the agent's own record of the highest Output seen at that level, because no limit values may go in the Skill. The rule only matters when Output is below that high.
2. **event-choice window rule 3:** the last-year "safest option" preference wins only when the safer option avoids a Health cost or crisis risk; otherwise the window wins.
3. **state-assessment result line:** it now always ends with the required field `Pre-review window: yes/no (next review month N)`. So the field can be seen every turn (and in the official notes), the run-loop note schema carries it as `nextRev M<month> win <yes or no>`. That adds about 2 words per note.

Trims to stay under 1,100 words (no rule removed): the intro sentence on event frequency, a shorter follow-up step 1, and the two notes merged into the "our own estimates" line. Words: career-run-loop 996, event-choice 1,098, quarterly-plan 1,095, state-assessment 1,080. Dev-text scan clean; validate OK on a scratch copy with a placeholder video.

Tooling: main's `tools/hooks/skill_tester_guard.py` now takes `--agent` and `--skills` (or `SKILL_TESTER_AGENT` / `SKILL_TESTER_SKILLS`); the defaults are unchanged (main `d57012c`, not pushed). `skill-tester-r2v5` calls it with this worktree's Skills, so the branch's own guard copy is removed. Checked: main's Skills are denied to r2v5, Bash is denied, worktree Skills are allowed, and plain `skill-tester` is unchanged.

Correction (same day): the session had cached `skill-tester-r2v5` with its old hook path, so the first two v5.1 games were blocked before `new_game` (no session created, nothing played). `tools/hooks/skill_tester_r2v5_guard.py` is back as a 5-line wrapper that runs main's guard with `--agent skill-tester-r2v5 --skills <this worktree>/solution/skills`. Checked: worktree Skills are allowed, main's Skills are denied, game tools pass. Both games were relaunched.

## Haiku test games on v5.1 (2026-10-27, no paid runs, `skill-tester-r2v5`)

Player: claude-haiku, **not official platform**. Agent `skill-tester-r2v5` with its own guard (main's guard via the wrapper); main was not edited. Records are labelled round2-v5.1-g1 (`44a2e531…`) and round2-v5.1-g2 (`c0c74726…`).

| Game | Months | Score | Grades | Promotions (review month) | First review: Network / Output (L1 high 3 / 3) |
| --- | --- | --- | --- | --- | --- |
| v5.1-g1 | 48, completed | 66.9 | C C C B B B A A | L2 M5, L3 M23, L4 M29, L5 M47 | N3 O3, promoted |
| v5.1-g2 | 48, completed | 55.7 (risk control 4 of 10) | C B B B B A A A | L2 M5, L3 M11, L4 M23 | N3 O3, promoted |

**(a) Window field.** `win yes/no` was present in **every note**: 203 of 203 in g1, 206 of 206 in g2. **The value was often wrong.** Of the 16 story months inside a window (the two months after each deadline quarter end), g1 marked 10 as `yes` and g2 marked 10. **Both games wrote `win no` in months 4–5, before the first review**, the window that matters most. g1 also missed the M23 and M29 windows; g2 missed M5, M11 and M47. The agent wrote `nextRev M6` with `win no` at M4–M5, so "the last quarter end before `nextRev`" was not read as M3. The first-review stats were at the L1 highs anyway, so these two promotions owe nothing to the window rule.

**(b) Costly choices when a free option existed** (a free option has no Network, Output or Health cost in our effect records, and its text carries no risk cue; I judged the risk cues by hand):
- Inside a window: **g1 4** (M4 a project handed to someone else, M17, M22 forced ranking with recusal free, M35 CI suite) and **g2 4** (M17 blame-shift, M22 forced ranking, M23 a leak where a private message was free, which is exactly rule 2, and M46 mentoring). Several more window costs had only risk-cue alternatives (g1 M11, M35 award, M47).
- Whole game, counting every alternative without an N/O/H cost even if it reads as a risk cue: g1 18 and g2 20. That is an upper bound; many of those alternatives are quiet acceptance or cover-ups.
- v5 games for comparison (same method, window only): g1 4, g2 1. No improvement.

**(c)** Both games were promoted at the first review with Network 3 and Output 3 (the L1 highs).

**Reading:** the field is followed as a format but computed wrongly, and the principled-option habit (fair rating, refusing, reporting) still beats the growth filter in the window. A window definition the agent can check is needed: for example `win yes` when `nextRev` is 2 months away or fewer, or the grade has not yet arrived. Not applied; awaiting Kshitij.

## v5.2 (2026-10-27): window defined by arithmetic the agent shows

Check of the v5.1 logs first (both games, testers' transcripts):
- `nextRev` was M6 in every note in months 3, 4 and 5.
- The first grade arrived in `events` at the first `observe` of month 6; from then on the notes show `nextRev M12`.
- Month 3's story turns come before the M3 quarter end.

So "months to review = `nextRev` − current month, yes if 2 or less" gives months 4 (2) and 5 (1). That is exactly the story months after the deadline quarter end, until the grade arrives. Month 3 gives 3, so no. In month 6 the grade has already arrived and `nextRev` = 12, so no. **No change to the number.** The "at or past `nextRev` with no grade yet" clause covers a late grade.

Edits:
- **state-assessment Step 5.4:** Kshitij's definition, verbatim, with "show the arithmetic".
- **event-choice:** the window section now starts "While the pre-review window is yes".
- **Note schema:** `nextRev M<month> (<months to review>) win <yes or no>`, e.g. `nextRev M6 (2) win yes`.

Trims to fit, no rule removed: "(those are not published)", the trailing "Then use …", and two cross-reference wordings. Words: career-run-loop 999, event-choice 1,094, quarterly-plan 1,095, state-assessment 1,095. Dev-text scan clean; validate OK (scratch copy with a placeholder video).

## Haiku test game on v5.3 (2026-10-27, no paid runs, `skill-tester-r2v53`)

Guard test first: a Read of main's `state-assessment/SKILL.md` was denied ("Read outside …/round2-v53/solution/skills/ is not allowed for skill-tester-r2v53"); the worktree copy was allowed and contains "month 0 is the start". Record: `gamelogs/games/2026-10-27_subagent_003efb4e…json` (label round2-v5.3-g1, `--player "claude-haiku, not official platform"`).

| Game | Months, end | Score | Grades | Promotions | First review |
| --- | --- | --- | --- | --- | --- |
| v5.3-g1 | 24, dismissed (second weak review) | 18.8 | C C D D | none (L1 throughout) | N3 O1, not promoted |

**(a) First-review month: fixed.** `nextRev M6` with months to review 5, 4, 3 in months 1–3. After each grade the notes switch to M12, M18 and M24.

**(b) Window field: the old miss is fixed, but there is a new error the other way.** Every window month (4–5, 10–11, 16–17, 22–23) was `win yes`, 8 of 8, and none of them had a false `no`. Months 6–8, 12–14 and 18–20 were correctly `no`. But **25 notes say `win yes` when months to review is 3**: from the second story turn of M3, M9, M15 and M21 through that month's Energy and main actions. The M3 Energy note says "deadline top-up", so the agent seems to merge the deadline quarter end with the window. The rule says 2 or less.

**(c) The run failed on Output, not on the window.** At the first review it had Network 3 and Output 1 (the L1 highs are N3 O3), and was graded C. Output never went above 3. The HR risk signal stayed at "piled up" from M4 to M16 and was never defused. Energy rule 1 (Health recovery, with leftover points going to Network) won every quarter in REC, and before the first promotion the key project outranks lay low. Old risks blew up at M17 (B1, grade D), and the second D at M24 ended the run.

**Rule conflicts reported by the tester:**
1. The run-ending rule (repeated weak reviews) appears only via the handbook, which it never called. "C: push Output harder" does not say that a second weak grade ends the run.
2. quarterly-plan Energy rule 1 (Health first, leftover to Network) outranks rule 3 (defuse risk), while state-assessment 6.1 says defuse at the next quarter end.
3. "Push Output harder in the deadline quarter" against rule 1's leftover-to-Network wording.
4. Key project before the first promotion outranks lay low, so a high or critical risk signal never triggers lay low at L1.
5. The "piled up" risk remark is not mapped; it was read as `high` (the "building" cue), which kept the mode at REC for about 20 months.

**Reading:** the v5.3 date fix works, but the window needs a one-line clarification ("3 months to review is no, even at the deadline quarter end"). The bigger problem is that this game never treated Output as the review driver while in REC, and it let risk pile up. Not applied; awaiting Kshitij.

## v5.4 (2026-10-27): numeric window rule, no deadline-quarter wording beside it

In v5.3, fix 2 backfired. Every deadline-quarter month (3, 9, 15, 21) was marked `win yes` at 3 months to review, probably because the clause about the deadline quarter sits right beside the window rule. state-assessment Step 5 only:
- Kept fix 1 ("month 0 is the start, so the first review is due at month 6").
- Removed ", not itself the pre-review window" from the deadline-quarter line, which now reads "push Output.".
- Window rule replaced with Kshitij's wording: "Window = yes only when months to review is 0, 1 or 2, or the current month is at or past `nextRev` and that review's grade has not arrived. At 3 or more months to review it is no."
- Trims inside Step 5, no rule removed: "actually", "our policy is to", "the next review is expected" → "the next is due", "until it has passed" → "until it passes".

state-assessment is 1,100 words. No other Skill changed. The dev-text scan is clean and `validate_submission(require_presentation=False)` is OK, both on a scratch copy. Also: the `skill-tester-r2v53` description now names round2-v53, and `docs/RUN_v53_HAIKU.md` uses that agent with no environment variables.

## Haiku test game on v5.4 (2026-10-27, no paid runs, `skill-tester-r2v53`)

Record: `gamelogs/games/2026-10-27_subagent_976e34a4…json` (label round2-v5.4-g1).

| Game | Months, end | Score | Grades | Promotions | First review |
| --- | --- | --- | --- | --- | --- |
| v5.4-g1 | 24, dismissed (second weak review) | 19.7 | C C D D | none (L1 throughout) | N3 O3 (at the L1 highs), graded C, not promoted |

**nextRev:** M6 with months to review 5, 4 and 3 in months 1–3. Then M12, M18 and M24.

**Window, `win yes` at 3 or more months to review: 8 notes, down from 25 in v5.3.**
- All 7 notes in M9 say `yes` at 3, including the Energy and main actions. Those notes also carry `REC(C,deadline)`, so after a C grade the deadline-quarter push still leaks into the window field.
- The first story note in M15 also says `yes` at 3.
- M3 and M21 were fully correct (`no`).

Months 3–12 are correct except M9: M3 `no`, M4–5 `yes`, M6–8 `no`, M10–11 `yes`, M12 `no`. Months 21–24 are all correct: M21 `no`, M22–23 `yes`, and M24 has no decisions because the run ended at that review. No window month was marked `no`.

**Outcome:** Network and Output were already at the L1 highs at the first review, yet the grade was C. Old risks blew up in the M8–9 quarter (B1). Output never went above 3 in 24 months. The second weak review at M24 ended the run. Again the window field is not what loses games; reviews do, at L1 with Output capped at 3.

**Tester-reported unclear rules:** key project vs lay low under current risk before the first promotion (quarterly-plan 5.2/5.3, state-assessment 6.4); whether the M12 grade counts as a review grade; whether the review month itself can be the deadline quarter; Energy rule 2 (deadline top-up) vs rule 3 (risk/caution); the timing of the REC line for a C grade. It never called `show_employee_handbook`.

## v5.4-A paid run (2026-10-27, `15f8be2`, deepseek-v4-flash, approved by Kshitij)

Skills frozen at `15f8be2`: `git diff 15f8be2 HEAD -- solution` is empty. Queue run 15:54–16:36 UK with the watchdog; no other run was using the instance. 0 take_action errors, 8 turn ends, notes average 22 words.

| Run | Months, end | Score | Grades | Promotions | Tokens/month | Cost |
| --- | --- | --- | --- | --- | --- | --- |
| v5.4-A | 48, completed | 65.66 | C B B B B B A B | L2 M6, L3 M12, L4 M24, L5 M42 | 1,488,406 (token score 60.5) | USD 0.81 runner-reported (71.4M tokens) |

Dimensions: level 15.0, wealth 6.2, health & dignity 15.0, skill 14.12, risk 8.0, network 7.33. For comparison, v5.2-A scored 64.92 (risk 5.0, network 9.0).

**nextRev:** M6 in months 1–3, written as "(5mo)", "(4mo)" and "(3mo)".

**Window, months 3–12:**
- M3 `no` in all 7 notes, including Energy and main. **No `win yes` at 3 or more months to review anywhere in the run.**
- One false `no`: the first story note of M4 (2 months to review). The other two M4 notes are `yes`.
- M5 `yes`. M6–8 `no`. M9's first note is `no`, and the rest drop the field (written as "deadline Q"). M10–11 `yes`. M12 `no` in 2 notes, then the field is dropped.

**Field drift:** the `win` field is in 41 of 51 notes in months 1–12 but only 6 of 149 in months 13–48. Later notes write "pre-review" or "deadline Q" instead, and often drop `nextRev (n)`.

**First review (M6):** S9 N3 O3 in month 5, all at the L1 highs. Grade C, but still promoted to L2 at M6.

Spend: USD 15.42 + 0.81 = **USD 16.23** of 50 (USD 33.77 left).

### v5.4-B paid run (2026-10-28, 15f8be2, deepseek-v4-flash, queue in main)

- **Result:** completed 48 months, score **76.88**, the best paid result so far (v5.4-A 65.66, run 1 v4.1 72.29).
  - Dimensions: level 18.0, wealth 9.88, health & dignity 15.0, skill 15.0, risk 10.0, network 9.0.
- **Grades and promotions:** grades C B B B A A B B. Promoted L2 at M6, L3 at M12, L4 at M18, L5 at M36, L6 at M48.
- **First review:** at M4–M5 the notes show S9 N3 O3 (all L1 highs) with `win yes`; no story choice lost Network or Output.
- **Window:** 48 `win yes`, 0 false (none at 3 or more months to review).
- **Risk:** no incidents (B0). The risk signal was `high` at M48, answered with Defuse and Lay low.
- **Behaviour:** 0 action errors; turn ends 2 (1 mid-run re-prompt).
- **Tokens:** 74,978,611, or 1,562,054 per month (token score 57.5). USD 2.23 runner-reported, 3.82 at list price.
- **Automated estimate (live 0.8, tokens 0.1, doc quality left out):** 0.8 × 76.88 + 0.1 × 57.5 = **67.3**, against v5.4-A's 0.8 × 65.66 + 0.1 × 60.5 = 58.6.
