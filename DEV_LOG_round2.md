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

## v6 (2026-10-27, branch `v6` from `15f8be2`): Skill at the level limit, risk duty

Source: `docs/V6_ANALYSIS.md` on branch `v6-analysis`, top changes 1 and 2. The window rule and the story filter are unchanged.
- **state-assessment Step 3.4, growth trend.** At each quarter end, for Skill, Network and Output: `+` if the stat rose since the last quarter end at this level, else `lim` (this level's limit). All three reset to `+` at the first quarter end and after a promotion.
- **quarterly-plan Energy rule 6, Skill at the level limit** (from L3 on). When Network and Output are both `lim`, Health is 6+ and not falling, and the risk signal is `none` or `low`: Skill learning (2), plus Health recovery if Health is below 8, else Network maintenance. The deadline top-up spends its leftover points on Skill learning when this rule applies.
- **state-assessment Step 6.5, risk duty.** After any `high` or `crit` signal, Defuse at the very next quarter end, even if the signal has eased, and even before the first promotion. Also Defuse at least once every 4 quarter ends (our margin).
- **quarterly-plan Energy rule 1, risk duty.** Defuse (2), plus Health recovery if in REC, else Network maintenance.
  - It outranks the Health-first rule (now rule 2); Health still gets the third point.
  - Before the first promotion the duty is paid in Energy, and the main action stays the key project.
- **Trims, no rule removed.** quarterly-plan Step 1 now points to state-assessment for the REC list, "still rising" points to Step 3.4, "After a D grade" points to Step 5.5, and two duplicate lines were dropped. state-assessment's wording was shortened; the duplicate opening-phase 2-point rule stays in quarterly-plan's hard rules.

Words: quarterly-plan 1,100, state-assessment 1,100. Dev-text scan clean; validate OK on a scratch copy.

### v6 review fix (c0e2814)

Diff review of `15f8be2..bbd4f5b`. Every number in the changed lines already appears in the 15f8be2 Skills, or is a published level name (L3), or is labelled our margin ("every 4 quarter ends"). The D-grade text and the opening 2-point rule are still reachable: Step 5.5, and quarterly-plan hard rule 1, which handles every Energy phase.

One meaning was lost, and it is now restored. The weak-reviews row had become "Step 5.5; key project every quarter". That dropped "no new risk" for C grades, and it left the "a year unpromoted" trigger pointing at a step that only covers grades. The row now reads "Output push (Step 5.5), key project every quarter, no new risk". To fit the word limit, the "Name the REC line" sentence was removed; career-run-loop already says it.

Left as it is: "still rising" now means trend `+` only, and the old fallback ("or the last action spent on it raised it") is gone. This is intended for v6.

Words: state-assessment 1,096, quarterly-plan 1,100. Dev-text scan clean (run from a scratch copy of the script, since the worktree has no gamelogs). Validate OK on a scratch copy.

Guard: `skill-tester-v6` is blocked reading the round2-v53 state-assessment, and allowed reading the v6 copy (line 75 is "Risk duty").

### v6 Haiku smoke game (free subagent, not the official platform)

Session `8c84d3c6…`, label `v6-haiku-g1`. It completed 48 months, scored 55.4, grades CCBBBBBA, final level L4. Promotions: L2 at M12, L3 at M18, L4 at M30. There was one incident (M29). Hidden risk from quarterly actions: −5.
- **Calendar:** `nextRev` was M6 for M1–3, with `win no`. M4–5 were `win yes`, which is correct. But the months-to-review field shows `(6)` in every note all game. One flag was wrong: M32 says `win yes` at 4 months to review.
- **Trend marks:** none were written at any quarter end. The note schema in career-run-loop has no trend field.
- **Skill learning:** never chosen. From M36 on, Network (about 34–36) and Output (about 24–26) were flat at L4, so rule 6 should have fired at M39 and M45 (deadline top-up leftover) and possibly M42. Skill still finished at 86, all from story events.
- **Risk reduction:**
  - M36: Defuse + Lay low, after high signals at M34–35 (correct).
  - M42: Defuse, with the note "duty" (late: the duty was due at M39 after M36–37).
  - M48: Defuse + Lay low, under the last-year rule.
- **Missed duties:** the crit signal at M28 and the incident at M29 got no Defuse at M30 or M33. The agent marked "risk duty" at M29, then let "just promoted" win at M30. B stayed 0 and R stayed 0 in the notes all game. There was no Defuse at all before M36, so the 4-quarter-end clause was never applied.
- **Conflicts reported:** none.

**Reading:** the v6 rules don't take hold unless they are carried in the note. Candidate fixes, not applied and waiting on Kshitij:
1. Add `trend S? N? O?` and `duty` to the note schema.
2. Make the months-to-review count explicit at every note.
3. Check incident counting (B) against "turned into actual damage" messages.

### v6 note fields, duty precedence, incident counting (85b396e)

Approved by Kshitij. Changes from 0a8f517:
- **career-run-loop note:** adds `trend S<t> N<t> O<t> | duty <QE M<month> or none> lastDefuse M<month>`. Months to review (`nextRev` minus this month, recomputed every turn), `win`, `trend`, `duty` and `lastDefuse` are required in every note. The note limit is now 50 words (was 40), changed in the manifest instruction, both design docs and the tester agent too.
- **state-assessment 6.5:** a duty is owed after any `high` or `crit` signal or incident, and when `lastDefuse` is 4 quarter ends old. A promotion, a new level or the key project never cancels it, even before the first promotion.
- **state-assessment 1.2 and 1.4:** any message that a problem has blown up or done real damage is an incident, however it is worded. That same note adds 1 to B and 2 to R and starts the caution window. R is updated in the note of the action that changed it. In the caution window, "keep R at 0" became "add no new risk".
- **Step 5:** the window and `nextRev` wording was already identical to 15f8be2; only "always" was restored in the intro.
- **Trims to fit, no rule removed:** the Result example, "Work through the steps in order", the risk-signal label wording, the warning list in REC line 6, the trend example, the frontmatter description, and "(our margin)" on R 2+ (the preamble covers it).

Words: state-assessment 1,099, career-run-loop 1,071. Dev-text scan clean; validate OK on a scratch copy.

### v6 Haiku game 2 (free subagent, not the official platform)

Session `0529a194…`, label `v6-haiku-g2`. It completed 48 months, scored 65.4, grades CCBCBBAA, final level L5. Promotions: L2 at M12, L3 at M18, L4 at M30, L5 at M48. The engine logged no serious incident (risk control 100).
- **Fields:** all 204 notes carry `trend`, `duty`, `lastDefuse` and the months-to-review count.
- **Months to review:** the count is correct in 204/204 notes, including M1–6 (5, 4, 3, 2, 1, then 6 after the grade).
- **Window flag:** wrong in 49/204 notes. Every deadline-quarter month (M3 from its third Energy point on, then M9, 15, 21, 27, 33, 39, 45) shows `(3) win yes`. This is the v5.3 problem again.
- **Trend:** S and N were `+` at every quarter end. O was `lim` at M6, 15, 18, 27, 36 and 39, and the mark often flipped back to `+` within the same quarter end after Prepare report materials. Rule 6 never fired, because N was never `lim`.
- **Energy by quarter end:**

| Quarter end | Energy | Main |
| --- | --- | --- |
| M3 | HR, NM, PR | KeyProj |
| M6 | PR, PR, NM | KeyProj |
| M9 | DF, HR | KeyProj |
| M12 | PR, NM, HR | KeyProj |
| M15 | PR, PR, HR | KeyProj |
| M18 | DF, NM | LayLow |
| M21 | DF, PR | LayLow |
| M24 | NM, HR, PR | KeyProj |
| M27 | PR, PR, HR | KeyProj |
| M30 | NM, PR, HR | KeyProj |
| M33 | PR, SL | KeyProj |
| M36 | NM, PR, PR | KeyProj |
| M39 | PR, PR, PR | KeyProj |
| M42 | NM, PR, PR | KeyProj |
| M45 | HR, HR, PR | KeyProj |
| M48 | NM, PR, PR | KeyProj |

- **Duties:**
  - Paid: M9 (high signal), M18 (an "incident" judged by the player, owed from M17), M21 (a second such "incident").
  - Missed: the caution-window Defuse at M24 and M27, and the 4-quarter-end duty from M33 on (`lastDefuse M21` until the end, `duty none` throughout).
- **Over-counting incidents:** the player counted two story events as incidents (B2), although the engine logged none. These cost Lay low main actions at M18 and M21.
- **Skill learning:** once, at M33 (PR + SL). No rule supported it: trend S+ N+ O+ in a deadline quarter.
- **Conflicts reported:** none.

**Reading:** the fields work, the 4-quarter-end clause doesn't take hold, and the incident wording now over-counts. The `win yes` at 3 months comes back whenever the deadline quarter is close in the text. Rule 6's both-`lim` condition did not trigger in this game. No change applied.

## v6.1 (2026-10-27, dd27e26): numbers in the note for trend and duty, narrower incidents

Approved by Kshitij. Changes from 84fbc19:
- **state-assessment 3.4:** at each quarter end, before spending, record `qe S<n> N<n> O<n>`. Mark `+` if higher than the previous `qe` at this level, else `lim`. All are `+` at a level's first quarter end. Marks are set once.
- **career-run-loop note:** carries `qe … trend …` and `lastDefuse M<month> (QE+<count>)`, recomputed at each quarter end.
- **6.5:** the 4-quarter-end duty is due at QE+4.
- **1.2:** an incident is only harm from your own earlier risk (legacy risk blowing up), not an ordinary story setback.
- **Step 5:** the window rule and the deadline-quarter definition are identical to 15f8be2. The C-grade line differed and is restored ("C: a warning. Push Output harder in the next deadline quarter."). The intro line (Result example) also differs but is outside Step 5, so it was left as is.
- **Trims, each already stated in quarterly-plan:** "Lay low if Health is 3 or lower" (main action 1 already lays low at 4 or lower) and the caution-window "before your first promotion" aside (main action 5.2).

Words: state-assessment 1,098, career-run-loop 1,090. Dev-text scan clean; validate OK on a scratch copy.

### v6.1 Haiku game 3 (free subagent, not the official platform)

Session `46a7d709…`, label `v6.1-haiku-g3`. It completed 48 months, scored 62.8, grades CBBBBABA, final level L5. Promotions: L2 at M6, L3 at M12, L4 at M24, L5 at M48. The engine logged one incident (M38).
- **Fields:** `qe` and `trend` in 204/204 notes; the `lastDefuse` count in 189/204.
- **qe records and marks (S N O):**

| QE | qe | Marks |
| --- | --- | --- |
| M3 | 6 3 3 | + + + |
| M6 (first at L2) | 11 7 4 | + + + |
| M9 | 16 7 5 | + **=** + |
| M12 (first at L3) | 24 3 5 | + + + |
| M15 | 36 11 10 | + + + |
| M18 | 42 16 15 | + + + |
| M21 | 41 20 12 | lim + lim |
| M24 (first at L4) | 44 17 15 | + + + |
| M27 | 55 22 18 | + + + |
| M30 | 69 30 19 | + + + |
| M33 | 79 35 21 | + + + |
| M36 | 83 35 23 | + **=** + |
| M39 | 88 36 21 | + + lim |
| M42 | 94 36 23 | + **=** + |
| M45 | 104 35 25 | + lim + |
| M48 (first at L5) | 109 40 26 | + + + |

  The marks match the numbers everywhere except N at M9, M36 and M42: the record was unchanged, so the mark should be `lim`, but the player wrote `=`.
- **Rule 6 (N and O both `lim`):** never held, and no Skill learning was chosen. That is correct.
- **lastDefuse count:**
  - M3–M18: stuck at `M- (QE+0)` (should be 1 to 6), so the duty owed from M12 was missed until M21.
  - M27: shows QE+1 (should be 2).
  - Correct at M24, M30, M33, M36, M42, M45 and M48.
- **Duties:**
  - Missed: the 4-quarter-end duty owed from M12, until M21; the caution-window Defuse at M24 and M42.
  - Paid: M21 (high signal at M19–20), M33 (QE+4, after one Report prep point), M39 (the engine incident at M38).
  - Extra: Defuse at M45, because R was 2 (6.3).
- **Incidents:** the player counted 2 against 1 in the engine. M20 was a story setback counted as an incident, and B went back to 0 by M24. M38 was the real legacy-risk blow-up, counted correctly.
- **Window:** 43 false `yes` notes, all at 3 months to review in deadline-quarter months.
- **Energy by quarter end:**

| Quarter end | Energy | Main |
| --- | --- | --- |
| M3 | HR, NM, PR | KeyProj |
| M6 | HR, PR, NM | KeyProj |
| M9 | PR, PR, NM | KeyProj |
| M12 | NM, NM, PR | mentorship |
| M15 | NM, PR, PR | KeyProj |
| M18 | PR, PR, PR | KeyProj |
| M21 | DF, PR | LayLow |
| M24 | NM, PR, NM | KeyProj |
| M27 | NM, PR, HR | KeyProj |
| M30 | PR, PR, NM | KeyProj |
| M33 | PR, DF | KeyProj |
| M36 | NM, PR, PR | KeyProj |
| M39 | DF, HR | LayLow |
| M42 | NM, PR, PR | KeyProj |
| M45 | PR, DF | KeyProj |
| M48 | HR, NM, PR | LayLow |

**Reading:**
- The `qe` record works: the marks follow the numbers, apart from `=` used for "no change".
- The count works once a Defuse exists. It needs a rule for `M-`: count quarter ends from the start.
- The incident wording halved the false count but did not remove it, and B does not stick.
- The window false-yes problem at 3 months to review is unchanged.

No change applied.

## v6.2 (2026-10-27, ee6ad35, tag `v6.2-candidate`): mechanical fixes

Approved by Kshitij.

**Why the caution-window Defuse was missed in game 3.** No precedence rule overrode it.
- At M24, the player had reset B to 0, so the window was lost.
- At M42, the note said `duty none`, because 6.5 did not count the caution window as a duty (it sat separately in 6.4). Energy rule 4 should have fired but was not applied.
- A latent gap also existed: at a deadline quarter inside the window, rule 3 outranks rule 4.

Fix: each quarter end inside the caution window is now an owed risk duty in 6.5. That makes it Energy rule 1, which outranks every other rule. The Defuse clause in 6.4 was removed.

Other changes:
- Only `+` or `lim` are valid trend marks; no change is `lim`.
- Before the first Defuse the note reads `lastDefuse none (QE+<n>)`, counted from month 0, and the 4-quarter-end duty applies from month 0.
- B is a running total that never decreases.
- Note example: `M9 … nextRev M12 (3) win no`. The window rule text is unchanged.
- Trims, wording only.

Words: state-assessment 1,100, career-run-loop 1,097. Dev-text scan clean; validate OK on a scratch copy.

### v6.2 Haiku game 4 (free subagent, not the official platform)

Session `46af9d75…`, label `v6.2-haiku-g4`. It completed 48 months, scored 59.8, grades CCBBBBBA, final level L5. Promotions: L2 at M12, L3 at M18, L4 at M30, L5 at M48.
- **Marks other than `+` or `lim`:** `=` and `-` appear at M6–12, M18–21, M27–33 and M39–48. The player keeps using the Health and Dignity notation from Step 4.
- **lastDefuse count:**
  - Correct from M3 to M24 (none QE+1, none QE+2, M9 +0, +1, M15 +0, M18 +0, +1, +2).
  - From M27 it stalls: +2, +3, +3, +3, +3, +4, +4, +4, where the true values are 3 to 10.
- **Duties:**
  - Paid: M9 (high signal at M7–8; main action stayed the key project before the first promotion, which is correct), M15 (engine incident at M13 and crit signal), M18 (caution window).
  - Missed: the 4-quarter-end duty, owed from M30 to M48. The count stalled, and even when the note reached QE+4 (M42 to M48) it said `duty none`.
- **Incidents:** 1 counted, matching the 1 the engine logged (M13). B stayed at 1.
- **Window:** 27 false `yes`, down from 43. M27, M39 and M45 are correct at `(3) win no`; M9, M15, M21 and M33 are still `yes`.
- **Skill learning:** none. Rule 6 held at M42 (N 36 and O 25, both unchanged from M39, at L4, Health 10, risk low), but the marks were `=`, and the player chose PR, PR, NM.

**Reading:** the caution-window duty and incident counting now work. Trend marks and the 4-quarter-end count still drift in long stretches with no Defuse, and the window example halved the false yes count.

## v6.2 final (a6a96b3, tag `v6.2-candidate` moved here): worked note example

Note format only, no rule changes. career-run-loop gains the example `qe S20 N9 O9 trend S+ Nlim Olim | lastDefuse M18 (QE+4) duty QE M30 | nextRev M33 (3) win no`, plus the line "trend marks use only `+` and `lim`, unlike Step 4's `=` and `-`". It replaces the earlier `M9 … (3) win no` example. Wording trims: the six-dimension list in the intro (also in `public_rules.md`), and the priority 3, two-calls, `logs://` and token-discipline lines. Words: career-run-loop 1,100. Dev-text scan clean; validate OK on a scratch copy.

### v6.2 Haiku game 5 (free subagent, not the official platform)

Session `7e519eb1…`, label `v6.2-haiku-g5`. It completed 48 months, scored 61.5, grades CCCBBBBA, final level L4. Promotions: L2 at M12, L3 at M24, L4 at M30. No incidents (the engine logged 0; B stayed 0).
- **Trend marks:**
  - Only `+` and `lim` were used; one malformed `lim+?` at M6.
  - Against the `qe` numbers, the marks are right everywhere except M48: N 35→36 and O 24→26 were marked `lim`.
- **lastDefuse count:**
  - Correct at M3–M12 (none QE+1 to QE+4), M30–M36 and M45, and reset at each Defuse.
  - Wrong at M21 (QE+3, should be 1).
- **Duties:**
  - Missed at M12: QE+4 was written, but the note said `duty none`.
  - Paid at M15, M18, M24, M27 (high signals), M39 (QE+4) and M42 (high signal at M41); Defuse also at M48.
  - The notes kept a stale `high-risk` from M28 to M36 (engine signal below 2), and the player did not act on it.
- **Skill learning:**
  - M36 (SL + HR): rule 6 did not hold (trend S+ N+ O+).
  - M45 (SL + NM): rule 6 held (N and O `lim`, at L4, risk low). Correct.
  - At M42 rule 6's marks held, but the signal was high, so the risk duty came first. Correct.
- **Window:** 40 false `yes`.
- **Broken:** nothing. No early death and no action errors. The notes were well formed apart from `lim+?` and a stray `R2?`.

v6 is frozen at `v6.2-candidate` (a6a96b3). The paid runs approved for tonight were cancelled by Kshitij before anything was queued; the queue file in main is unchanged.

## v6.2 paid runs (2026-10-28, a6a96b3, deepseek-v4-flash, queue in main)

Approved by Kshitij on 28 Oct: today's session cap is USD 8, the total cap USD 30, and no new run starts at or after 17:30 GMT.

### v6-A: false abort at M12 (watchdog bug, not a game result)
- The watchdog stopped the run at M12 with a projected 4.47M tokens per month.
- **Cause:** calls 84–87 were side calls with an 82k context, among main calls of about 130k. They fell at the start of the watchdog's 21-call slope window and tripled the slope. Without them the projection was 1.76M.
- **Fix (main `388eb91`):** the slope now runs from the highest of the first 5 calls to the highest of the last 5.
- **Before the abort:** grades C (M6) and C (M12); promoted to L2 at M12; 0 action errors.
- **Spend:** 9.8M tokens, USD 0.52 at most (list price; there is no score report, so no runner cost).

### v6-B: aborted at M12 (projected 2.19M tokens per month, limit 2.0M)
- **Spend:** 7.1M tokens, USD 0.37 at most.
- **With the slope fix:** the projection would have been 2.44M per month.

### Watchdog limit raised to 2.5M tokens per month, for v6 runs only
- v6's context grows about 1,045 input tokens per call, against 772 for v5.4-A over the same calls (+35%). The cause is the new note fields: `qe`, `trend`, `duty` and `lastDefuse` with its count, which are resent in history on every call.
- So the 2.0M projection limit would cut every v6 run around M12. On the v5 runs the projection overstated the final figure: v5.4-A projected 1.54–1.75M after M12 and finished at 1.49M.
- Kshitij approved 2.5M for v6 only (queue flag `tpm2.5`). The USD 5 cost limit is unchanged.
- v6-A2 (rerun of v6-A) is queued with this limit. v5.4-B is now gated on v6-A2 reaching 48 months, with v6-A2 and v6-B both ended before 16:30 GMT.

### v6-A2: aborted at M12 (projected cost USD 5.78 at list price, limit USD 5), still L1
- **Game:** M6 review S9 N2 O2, graded C and not promoted. The M5 window notes show Network and Output falling from 3 to 2 in story choices. M12 was also C with no promotion. 0 action errors.
- **Energy:** M3 and M6 bought HR, NM, PR, with the key project as the main action. No Defuse (`lastDefuse none (QE+0)`).
- **Abort cause:** input jumped about +21k at call 68 and +22k at call 91, with 4 `skill_tool` calls in the run; v5.4-A had no jump over 15k. The 21-call window after the call-91 step read 1,849 per call, against 734 over the whole run. At the whole-run rate the projected cost is USD 3.46.
- **Spend:** 6.7M tokens, USD 0.35 at most (list price).
- **Across v6-A, v6-B and v6-A2:** v6-A and v6-A2 both missed the M6 promotion with Output 2 after M5 story choices.

### v6-C paid run (2026-10-28, a6a96b3, deepseek-v4-flash; limits 2.5M tokens/month and USD 6.50)

- **Result:** completed 48 months, score **59.48**. Final level L4.
  - Dimensions: level 12.0, wealth 5.1, health & dignity 15.0, skill 11.37, risk 10.0, network 6.0.
- **Grades:** C C C B B B A B. Promotions L2 at M18, L3 at M24, L4 at M36.
- **First two reviews missed:**
  - **M6:** N3 O3 but Skill 7. Three window choices in M4–M5 each took Skill −1 to protect Output ("keep output pre-review"). The engine risk signal was crit at M5.
  - **M12:** O2. At M10–M11, window rule 2 choices cost Output and Network: a private 1:1 (O −1) twice, and "decline mentoring, no new commitment" (N −1).
- **qe and trend at L3+ quarter ends:**
  - Correct at M27, M30, M33 (Nlim, 21 = 21), M39 and M45 (Nlim, Olim).
  - Wrong at M42 (O 26 = 26 marked `O+`) and M48 (N 36 = 36 marked `N+`).
- **Skill learning:** none bought all run. Rule 6 never held on the true marks: at M45 both N and O were `lim` but Health fell 9 → 8, and at M42 and M48 only one stat was `lim`. So not applying it was correct.
- **lastDefuse count:** correct at every quarter end except M3 (`none (QE+0)`, should be QE+1).
- **Duties** (engine signal 2+ at M5 crit, M10, M18, M25, M46, M47; no engine incidents):
  - **Paid:** M6 (for M5), M12 (for M10), M27 (for M25), M48 (for M46–47 and QE+4), and M24 (QE+4).
  - **Missed:** the M18 high was owed at M21; the notes said `R0 none`, `duty none`.
  - **Extra:** the agent counted a false incident (B1 from M27). It then paid caution-window Defuse at M30 and bought Defuse at M33 and M36 with `duty none`. That cost 8 Energy points over three quarters.
- **Window:** 40 `win yes`, 0 false.
- **Behaviour:** 0 action errors, 1 turn end. Notes averaged 41.4 words (max 45).
- **Tokens:** 67,857,218, or 1,413,692 per month (token score 63.5). USD 2.01 runner-reported, 3.46 at list price.
- **Automated estimate (live 0.8, tokens 0.1, doc quality left out):** 0.8 × 59.48 + 0.1 × 63.5 = **53.9**. v5.4-A 58.6, v5.4-B 67.3.
