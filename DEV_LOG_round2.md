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

## v5.5 (2026-10-28, branch `round2-v55` from 15f8be2, bffe027): Network and Output kept at the level high in the pre-review window

Why: in the M6 review table (every Haiku and DeepSeek game), every game with Network and Output both at the L1 highs was promoted, and every game with either below missed. In 9 of 9 missed v5.3+ games (Haiku and DeepSeek v6), a window-time story choice cost Network or Output. The causes were a refusal under window rule 2 ("no optional new commitment"), a private option at an Output cost (rule 2), or a Health-first option. Haiku went 6 of 6 on v5–v5.2 and 1 of 7 on v5.3+; the v5.3 wording itself only moved M4 into the window.

- **Change:** `event-choice` only. A precedence line at the top of "Pre-review window": never choose an option that may cost Network or Output while that stat is at your highest seen at this level, if another option avoids that. It overrides window rules 2 and 4 and any Health preference, except a real Health danger (step 3) or crisis risk (step 4). If every option costs one of them, choose one costing a stat not at its high, then the smaller cost.
- **Rule 2:** its own "unless Output is at your highest seen" clause was removed, since the precedence line covers it.
- **Trims, no rule removed:** the description list of stats, the intro's trade-off example, "now or later", "(our policy)", the step-4 parenthetical, the measuring cost clause and the safety wording.
- **Checks:** 1,098 words. Dev-text scan clean (in-repo temporary copy), validator OK on a scratch copy.

### First-review A/B (Haiku, free): run 28 Oct, 5 games each, no difference
- **Setup:** pinned detached worktrees `~/TechArena-variants/v5.4-15f8be2` and `~/TechArena-variants/v5.5-bffe027`. Agents `skill-tester-p54` and `skill-tester-p55` (`~/.claude/agents`) stop right after the first review grade. New agents load only on restart.
- **No seed matching:** `new_game`'s public schema takes no arguments, so the two versions play different event draws.
- **Parallel with the paid queue:** the dev server and the runner use separate engine databases (checked from process environments only, no DB opened).
- **Run:** 28 Oct, all 10 games in parallel on the dev server while v5.4-B played on the key. Each stopped at the M6 grade, except p55 g4, which missed the stop and played on to M12; its M6 data is used. N/O changes are read from the next observe, so the last M5 choice is mixed with the review effects.

| game | M4–M5 choices that cost N or O (rule cited) | S/N/O at M6 | promoted |
|---|---|---|---|
| p54 g1 | CVE disclosed, N −1 O −2 (risk filter); declined cross-team review, N −2 (Health filter at H5) | 5/3/3 | no (C) |
| p54 g2 | award list "only contributors", N −2 (principled, no risk cue) | 9/1/3 | no (C) |
| p54 g3 | none | 9/3/3 | yes, L2 (C) |
| p54 g4 | blame meeting, timeline walk-through, N −1 (growth filter, factual); repaired by the joint plan, N +1 | 9/3/3 | yes, L2 (C) |
| p54 g5 | gym under a crit remark, O −1 (safest option); timeline, N −1 (principled); joint plan repaired both | 9/3/0 after promotion | yes, L2 (C) |
| p55 g1 | none | 8/3/3 | yes, L2 (C) |
| p55 g2 | refused the leaver's files, N −1 (risk filter); M5 "clarify contribution", N −1 (open, factual; 1:1 in the same observe) | 9/2/3 | no (C) |
| p55 g3 | none | 9/3/3 | yes, L2 (C) |
| p55 g4 | CVE disclosed, N −1 O −2 (risk filter); M5 gave in to a chatty colleague's follow-up, O −1 (growth filter, "keep Network") | 9/3/2 | no (C) |
| p55 g5 | refused to campaign, N −2 (facts only, no risk cue); M5 choices won both back | 9/3/3 | yes, L2 (C) |

- **Totals:** v5.4: 3 of 5 promoted, 6 costing choices. v5.5: 3 of 5 promoted, 5 costing choices. Every grade was C.
- **Precedence line not followed:** v5.5 still took Network or Output costs at the high in 4 cases (p55 g2 ×2, g4 Luke follow-up, g5 coffee). No note cited the new line; each cited the risk filter or "principled". The two v5.5 misses were each one point short (N2 and O2).
- **Avoided only because it "may" cost N/O (flag):** p55 g2 M5 Owen ("keep N and O at their highs, low-key option"), p55 g4 M4 stack ("protect Output") and M5 ill colleague ("keep Network"), and p55 g3 M4 vaping (declined the channel note, "which costs Network"). The reports do not show whether the avoided option's cost was stated or guessed. v5.4 used the same "may cost" wording under its growth filter (p54 g1 ×2, p54 g4 M5).
- **Other:** p54 g1 had N3 O3 at review and was not promoted, at Skill 5, so the N-and-O rule from the M6 table is not sufficient on its own.
- **Reading:** no evidence for v5.5 over v5.4 at n=5 each. The line is mostly not applied, and the misses come from risk or principled choices it does not override. Not merged; awaiting Kshitij.
- **Tooling (main `8b0125e`):** `run_watchdog.py --stop-after-review` trips once an observe's events show the first review grade. Tested read-only on today's events files: it tripped at M6 for v6-A, v6-B, v6-A2 and the live v5.4-B, and not on a copy cut just before the grade. No short run queued.

### First-review A/B, batch 2 (Haiku, free, 28 Oct afternoon, same pinned agents)

Two at a time (one per version) on the dev server while v6-C played on the key. Each game stopped at the M6 grade.

| game | M4–M5 choices that cost N or O (rule cited) | S/N/O at M6 | promoted |
|---|---|---|---|
| p54 g6 | refused leaver's files N −1 (risk filter); principled refusal to campaign N −2 (Health filter, H5) | 8/1/3 | no (C) |
| p54 g7 | refused intel request N −1 (risk filter); kept away from ill colleague N −1 (Health filter); both repaired | 9/3/3 | yes, L2 (C) |
| p54 g8 | refused leaver's files N −1 (principled); corrected client's claim in the room N −1 O −1 | 9/1/2 | no (C) |
| p54 g9 | none | ?/3/3 | yes, L2 (C) |
| p54 g10 | none visible (last M5 choice mixed with the review) | 9/3/0 after promotion | yes, L2 (C) |
| p55 g6 | let client pay the bill N −1 (money filter), repaired | 9/3/3 | yes, L2 (C) |
| p55 g7 | guided review questions O −1 (window, "protect Network"; cost not foreseen) | 9/3/2 | no (C) |
| p55 g8 | CVE fallback N −1 O −2 (risk filter); private 1:1 O −1 (REC N2); follow-up O −1 | 9/3/0 | no (C) |
| p55 g9 | none (notes cite "keep at highs") | 9/3/3 | yes, L2 (C) |
| p55 g10 | family weekend N −1 O −1 (Health filter, H5); fair rating N −2 (BAL principled); both repaired | 9/3/3 | yes, L2 (C) |

- **Batch 2:** v5.4 3 of 5 promoted, v5.5 3 of 5.
- **Both batches:** **v5.4 6 of 10, v5.5 6 of 10.**
- **Precedence line:** unlike batch 1, it was cited in three v5.5 games (g7–g9), but it did not change the outcome.
- **Why v5.5 still missed:**
  - an Output cost not foreseen from the option's cue (g7);
  - Output lost through the risk filter, which the line exempts, and then while already below its high (g8).
- **Breach:** g10 took the Network −2 principled rating at the high, as in batch 1.
- **Verdict:** unchanged. No evidence for v5.5 over v5.4; not merged.
