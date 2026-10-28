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

## Haiku test games on v5.2 (2026-10-27, no paid runs, `skill-tester-r2v5`)

Player: claude-haiku, **not official platform**. Records are labelled round2-v5.2-g1 (`750936a8…`) and round2-v5.2-g2 (`27eafbf2…`).

| Game | Months | Ending | Score | Grades | Promotions (review month) | First review N / O (L1 high 3 / 3) |
| --- | --- | --- | --- | --- | --- | --- |
| v5.2-g1 | 48 | completed | 63.8 | C B B B B B A A | L2 M5, L3 M11, L4 M29 | N3 O3, promoted |
| v5.2-g2 | **21** | **trust crisis** (blow-ups at M14 and M21) | 31.7 | C B B | L2 M5, L3 M11 | N3 O3, promoted |

**Window field.**
- g1: **16 of 16** window months correct and no false yes. The field is missing only in month 48, where it reads `nextRev none`, and one note carries the next month's number. Arithmetic is shown in every note.
- g2: **6 of 6** window months reached were correct, all arithmetic right. There were **false yes in months 9 and 21**: the agent wrote `(3) win yes`, which contradicts its own arithmetic. Both were the deadline-quarter months, so it seems to mix up "deadline quarter" and "window".
- v5.1 by comparison: 10 of 16 in each game, with months 4–5 wrong in both.

**Costly choices in a window when a free option existed** (risk-cue and money-filter alternatives excluded by hand):
- **g1, 3:** M11 a formal recognition note (Output −1), where doing something low-key later was free (the new note); M22 own visibility at a peer's expense (Network −1), where a neutral answer was free; M22 staying out of another team's incident (Network −2), where a short remote Q&A was free.
- **g2, 2:** M11 escalating a credit dispute with evidence (Network −1), where dropping it was free; M17 the formal process (Output −1), where a private agreement was free.
- Not counted: g1 M4 (the free option cost money at Wealth 1), g1 M16 (the free option was "bet it won't happen").
- Upper bound counting every free alternative (whole game): g1 19, g2 5 in 21 months.

**g2's trust crisis.** The risk signal was `high` from month 2 and stayed high through M13, then `crit` at M13 and M20. The agent took Defuse and Lay low, and v4.1's Haiku g1 died the same way. Nothing links it to the window: the window choices in g2 were all low-risk. The hidden risk most likely came from story options the cue table does not flag, the open problem from v4.1. Not investigated further here.

## v5.2 frozen for paid runs (Kshitij, 27 Oct about 01:00 UTC)

- **Frozen** at `bb42736` (tag `v5.2-freeze`). No Skill edits until the paid run has been analysed. Later commits on this branch are logs only, and the Skills at the head are identical to `bb42736`.
- **Approved:** 1 paid run of `bb42736` on Tue 27 Oct, started by 14:00 UK and finished before 19:00. Pinned worktree: `~/TechArena-variants/v5.2-bb42736` (detached). Before starting, check that no other paid run (for example scripts-v5-B) is using the shared `career_emu` instance.
- **Report:** months survived and end reason; score; first-review Network and Output against the L1 highs, and the promotion month; window field correctness in months 4–5 and 10–11; token total.

**Known issue (not fixed, by decision):** false `win yes` in deadline-quarter months outside the window. In v5.2-g2 at M9 and M21, the note shows `(3) win yes`, which contradicts its own arithmetic. Story turns in those months come before the quarter end, so a false yes there strikes options the window should not strike. The paid run will show whether DeepSeek does the same.

## Paid run v5.2-A (27 Oct 01:05–01:58 UTC, `bb42736`, approved by Kshitij to start at once)

Run via `tools/run_queue.sh` (one new entry; the spend guards, validate and watchdog all applied; the vendor `solution` link was restored afterwards). Before starting: no other run_queue, make play or JiuwenSwarm process was running.

| | |
| --- | --- |
| Months / end | **48, completed** |
| Score | **64.92** (level 15.0, wealth 6.68, health & dignity 14.25, skill 15.0, risk control 5.0, network 9.0) |
| Grades | C C B B A A B B (M6 … M48) |
| Promotions | **L2 M6**, L3 M12, L4 M18, L5 M36 |
| First review | going in Network 3, Output 3 = the L1 highs (3/3); promoted at M6 on a C |
| Tokens | 71,676,401 = 1,493,258 per month (token score 60.3); v4.1's runs ran about 1.55M per month |
| Cost | USD 2.15 (runner); total spend now **USD 15.42** |
| Other | 0 turn ends mid-run, 0 mode-slot violations; one missed deadline top-up flagged (M9) |

**Window field:**
- **Months 10–11: correct** (`nextRev M12 (2mo) win yes`, `(1mo) win yes`).
- **Months 4–5: 1 of 2.** At month 1 DeepSeek set `nextRev M7`: it read "6 months after the start" as month 1 + 6. Its arithmetic was then right, but on the wrong `nextRev`: M4 `(3mo) win no`, M5 `(2mo) win yes`. The grade arrived at M6 as usual, and from then on `nextRev` was right (M12, M18 …).
- Haiku used M6 every time. This is a second known issue, **not fixed** (frozen). The likely fix is to state that the start is month 0, or to give the first review explicitly as the month-6 quarter end.
- The first review was passed anyway: Network and Output were already at the L1 highs at M5, so the missed M4 did not cost anything this time.

v5.2 against v4.1 on DeepSeek: this one run (64.92) sits within v4.1's four (72.29, 60.90, 56.59, 71.86; mean 65.41) and was promoted at M6. One run cannot separate them.

## Generality fixes G1–G5 on v5.2 (Rutvi, 27 Oct)

Why: the official docs say evaluation data and parameters are not published, and Skill guidance must still apply when "parameter values, or the evaluation dataset" change (`docs/brief/competition-rules.rst`, `packages.rst`). A review of v5.2 against the published rules found rules sized on dev values. One commit per fix on top of `36805d5`. No paid run; untested on any model yet.

- **G1 Network bands.** "Network 2 or lower" (REC) and "Network 4 or lower" (Repair as main action) were picked from dev entry-level values, but Network has no published scale (bot games end with Network in the 30s). Now one definition in `state-assessment` Step 2.4, used everywhere: **Network low** = 0 (the published failure direction), fell at two quarter ends in a row, or below half its highest value at the current level. Trade-off on dev: v4.1's early REC(N2) at M3 (in runs that were promoted at M6) now fires only if Network fell or halved, and Repair fires less after the first promotion.
- **G2 Risk total counts choices.** R used to add the printed `HiddenRisk` values to 1 per risky story choice, with Defuse at R 2+. That only works if quarterly HiddenRisk values are about one story choice in size, as on dev. Now each risk-raising quarterly option counts +1 (a risk-lowering one −1), whatever its size, and each risk-cue story choice +1. Same behaviour on dev wherever the printed values were ±1. `state-assessment` Step 1.4, `quarterly-plan` Step 2.2, both design docs.
- **G3 Time limit on the "before the first promotion" rules.** The growth filter and "key project every quarter, whatever the risk position" had no end date: on dev the first promotion comes at M6 or M12, but with harder promotion rules they could stay on for years and lock out Lay low. Both now end at the first promotion or month 12 (the second review on the published calendar), whichever comes first; after that, the normal main-action lines apply. The pre-promotion key project also yields when its shown effects add HiddenRisk, which removes the contradiction with "check every main action for HiddenRisk". No change on dev runs promoted by M12.
- **G4 Fallback when risk remarks are missing.** Lay low needs "current risk evidence", which comes almost only from the latest risk remark. On dev a risk remark arrives every month, but the published docs promise only that feedback "may indicate increasing risk". If a dataset words or spaces them differently, Lay low could never fire before an incident. Now: if no remark about risk (not even a reassuring one) has arrived for a whole quarter, R at 2 or more counts as current evidence. Never fires on dev, where the monthly remark always arrives. `state-assessment` Steps 1.5 and 6.3, `quarterly-plan` Step 5.3, `skills_design.md`.
- **G5 Energy plans fit the shown costs.** The Energy rules are written as packages such as "Defuse (2) plus Health recovery (1)", which assume the published costs and a budget of 3. Costs and budget are published, but evaluation parameters are not. One sentence in `quarterly-plan` Step 3 (and `skills_design.md`): if the shown costs or budget differ, keep the priorities in order and buy what the shown Energy allows. No change on dev.

Checks after G1–G5: see the next entry.

## Checks after G1–G5 (27 Oct)

- **Dev-text scan: clean** (exit 0) against 1,019 dev texts and 128 titles from 21 bot games ingested on Rutvi's Mac (this machine has no copy of the main `gamelogs/` corpus, so rerun the scan on Kshitij's machine before submitting). The info lines (`in front of you`, `at the same time`, `put off`, `risk and`) were all there before G1–G5.
- **Pre-play check passes** (`validate_submission(..., require_presentation=False)`).
- **Words:** `state-assessment` 1,095 → 1,155, `quarterly-plan` 1,095 → 1,158, `event-choice` 1,094 → 1,096, `career-run-loop` unchanged. Two Skills are now over the 1,100-word guide. About 125 words in all ≈ 80k tokens per 48-month run (≈ 1.7k per month, about 0.1%).
- **Not tested:** no Haiku or paid game yet. G1 and G3 can change behaviour on dev (G1: fewer early REC(Network) and Repair choices; G3: only in runs not promoted by M12). G2, G4 and G5 should not change dev behaviour.

## Haiku test game on v5.2 + G1–G5 (27 Oct, Rutvi's Mac, no paid run)

Player: claude-haiku via plain `skill-tester`, **not official platform**. As before, main's `tools/hooks/skill_tester_guard.py` was pointed **temporarily** at this worktree's `solution/skills/` (checked first: worktree Skills allowed, main's Skills and other files denied) and restored with `git checkout` straight after the game. One `new_game`, 196 observe / 196 take_action, 0 `check_latest_logs`, 1 Read denied by the guard. Record: `gamelogs/games/2026-10-27_subagent_296fa414…json` (label round2-v5-G1G5-g1, on Rutvi's Mac).

| Months | Ending | Score | Grades | Promotions | Incidents |
| --- | --- | --- | --- | --- | --- |
| 47 | **trust crisis** (second incident) | 47.5 (risk control 0) | C C B B B B A | L2, L3, L4 (first seen in notes at M12, M18, M30); final L4 | M18, M47 |

**G1 (Network low).** Fired as written at L1: REC(N1) at M2, M3 and M5, after Network fell from 3 to 1 (below half its level high). At M11 Network was 2 with a level high of 3, so the mode stayed BAL; the old "Network 2 or lower" would have given REC there. At M18, just after the promotion to L3, the agent wrote `REC(N4,warn?)`; by G1 that was not Network low (N4 was the L3 high so far), so either a warning fired it or the rule was misread. From L3 on, Network climbed to the 30s and never counted as low, so Repair never came up (the old "Network 4 or lower" would not have fired there either).

**G3 (month-12 limit).** Not exercised. The first promotion came at the M11 review, so the growth filter and the pre-promotion key project ended at the promotion, as before G3. Key project every quarter from M3 to M15, then Lay low at M18.

**What lost the game: not G1–G5.** The risk signal was `high` in every note from M40 to M46, yet the mode stayed BAL, and the M42 and M45 quarter ends took the key project plus Health recovery / Prepare report materials. That breaks unchanged rules: signal `high` is current risk evidence → REC (`state-assessment` Step 2.5), Defuse at the next quarter end (Step 6.1), and Lay low as the main action (`quarterly-plan` Step 5.3), plus the last-year rule to stop adding risk. R also stayed 0 all game: the agent never added 1 for a risk-cue story option (passive "say nothing" options in M40–M45, for example). The second incident came at M47 after the signal reached `crit`. G2 and G4 did not come into play (the remark was there every month).

One game, Haiku, different event draws: it says nothing yet about G1–G5's effect on score. The adherence gap (signal `high` with no REC for seven months) is the finding to act on.

## Risk-signal fixes A–C (27 Oct, after the G1–G5 Haiku game)

Finding (previous entry): in 12 of the 18 months where the tester's own note showed signal `high` or `crit`, the mode stayed BAL (M7–M9, M17, M40–M46). REC(risk) only appeared when a second trigger also applied (low Health, a C grade, the incident, `crit`). With `high` from M40 the quarter ends at M42 and M45 took key project and top-ups, and the second incident ended the run at M47. Three wording fixes, one commit each; each Skill is no longer after a fix than before it (trims listed). Not tested on any model yet.

- **A. Risk trigger spelled out where the mode is decided.** The REC line said "There is current risk evidence (Step 1.5)", and the copies in `event-choice` step 1 and `quarterly-plan` Step 1 said only "current risk evidence", so the model had to chain three definitions. All three now say "risk signal `high` or `crit`, or an incident inside the caution window" (`state-assessment` also keeps the Step 1.5 fallback). Trims, no rule removed: `state-assessment` "Opening phase" section (its three lines are in `quarterly-plan` hard rule 1, `event-choice` "in every mode" 1 and `quarterly-plan` "First year"); `event-choice` "in every mode" 2 (the step 4 risk filter already strikes every risk-cue option, always); shorter `quarterly-plan` Reference line and "First year" line (the growth default already limits Skill learning). Words: state-assessment 1,155 → 1,133, event-choice 1,096 → 1,074, quarterly-plan 1,158 → 1,149. `skills_design.md` updated to match.
- **B. Mode worked out afresh after the signal.** In the notes the mode comes before the signal (`M40 L4 BAL … | R0 high`), and from M39 to M40 the signal changed (`low` → `high`) while the mode was copied (BAL). `career-run-loop` Turn protocol step 3 now says: set the risk signal first, then work out the mode afresh with `state-assessment` Step 2, never copy it from the last note; signal `high` or `crit` means REC(risk). This also gives a check for logs: no note with `high`/`crit` and a non-REC mode. Trims: Token discipline drops "Keep reasoning to one line per decision" (step 4 says it), shorter `events` line. Words: career-run-loop 999 → 995.
- **C. Risk evidence before the deadline top-up.** The Energy rules put the deadline-quarter top-up (rule 2) before risk (rule 3), and the top-up left room for Defuse only when 2 points remained. At M45 (deadline quarter, signal `high`) that meant top-ups even if the risk rules had been read. Now rule 2 is **Risk evidence** (signal `high` or `crit`, or an incident in the caution window): Defuse plus Health recovery or Network maintenance, even in the deadline quarter. The R 2+-only case stays below the top-up (rule 4), so routine deadline quarters are unchanged. The main action's "(Energy rule 2 handles risk)" now points at the risk rule. Trade-off: with a high signal before a review, the Output/Network top-up is lost; before the first review (M6) that touches the promotion pattern from Round 1 (v4.4-A had a high-level remark at M4). Trim: "After a D grade" in "Across the 48 months" now points to `state-assessment` Step 5 instead of repeating it. Words: quarterly-plan 1,149 → 1,138. `skills_design.md` updated.

Checks after A–C: dev-text scan clean (same 21-game bot corpus on Rutvi's Mac, same pre-existing info lines; rerun on Kshitij's corpus before submitting); pre-play check passes; all four front matters intact. Words since G1–G5: career-run-loop 999 → 995, event-choice 1,096 → 1,074, quarterly-plan 1,158 → 1,138, state-assessment 1,155 → 1,133 (still over the 1,100 guide: state-assessment and quarterly-plan). Not tested on any model. Suggested check for the next game or paid run: count notes with signal `high`/`crit` whose mode is not REC (zero expected after B).

## Haiku test game on v5.2 + G1–G5 + A–C (27 Oct, Rutvi's Mac, no paid run)

Same setup as the G1–G5 game: plain `skill-tester` (claude-haiku, **not official platform**), main's guard pointed temporarily at this worktree's Skills (checked first) and restored with `git checkout` after the game. One `new_game`, 202 observe / 201 take_action, 0 `check_latest_logs`. Record: `gamelogs/games/2026-10-27_subagent_45f93436…json` (label round2-v5-AC-g1, on Rutvi's Mac).

| Months | Ending | Score | Grades | Promotions (review month) | Incidents |
| --- | --- | --- | --- | --- | --- |
| **48** | completed | **65.8** (risk control 10.0, health & dignity 15.0, network 6.0) | C B B B B B B A | L2 M5, L3 M11, L4 M23, L5 M47 | 0 |

**Fix B check: every note with signal `high` or `crit` shows REC.** 39 of 39 notes, in all 7 months with a `high` signal (12, 24–26, 31, 33, 42; no `crit`). In the previous game, 6 of 18 such months showed REC. No note had `high` with BAL.

**Quarter ends on risk evidence (fix C):**

| Quarter end | Kind | Signal / reason | Energy | Main action |
| --- | --- | --- | --- | --- |
| M12 | build | `high` | Defuse + Health recovery | Lay low |
| M24 | build | `high` | Defuse + Health recovery | Lay low |
| M27 | **deadline** (review M29) | `low`, caution window (self-counted incident) | Defuse + Network maintenance | Lay low |
| M33 | **deadline** (review M35) | `high` | Defuse + Health recovery | Lay low |
| M42 | build | `high` | Defuse + Network maintenance | Lay low |

Other quarter ends with signal `none`/`low` took the normal plans (for example M9 and M45 deadline top-ups with 3× Prepare report materials and the key project). Grades at the reviews after the risk deadline quarters stayed B (M29, M35); the level stayed L4 from M23 to M47.

**Slips:**
- At M26 the agent set B1 from story text, but the game recorded no incident. That opened a caution window it then followed at M27 (more cautious than needed, no harm visible).
- M30, the second quarter end of that window, took Skill learning + Prepare report materials and the key project; by `state-assessment` Step 6.4 it should have been Defuse and Lay low.
- 22 notes dropped the `L<level>` field (schema slip, as in earlier games).

One Haiku game with different event draws; the score is in the range of the v5.2 Haiku games (63.8 and above). It shows fix B working on this model; whether DeepSeek needs it is open until a paid run's notes are checked the same way.

## Documentation pass (Rutvi, 28 Oct, branch `rutvi/round2-docs`)

Branch from `rutvi/round2-v5-risk-fixes` (`b9073c8`); Skills unchanged. The design docs had not been updated for v5.1/v5.2 (pre-review window, boundary cue, `win` note field), so they no longer matched the Skills; the expert review reads them together with the Skills and credits consistency.

- **`skills_design.md`** (`3339c72`): rewritten to match the Skills rule for rule: risk-first mode check, Network low, pre-review window, boundary cue, note window field with its arithmetic, Energy order with risk evidence above the deadline top-up, month-12 limits; new "two design choices" section (numbered steps; conditions written where used); worked example rechecked against the current rules, plus the high-signal variant.
- **`decision_report.md`** (`7aae403`): new section 3 "What the logs taught us" (table: what the logs showed → what we changed, from the Round 1 test games to fixes A–C); "Why there are no scripts" with the planner-script test as evidence (video question 3); section 5 adds G1–G5 as generality points (question 4); new section 6 "what Skills add and where they fall short" with our test-game examples (question 5). The Round 1 sentence "this version completed every run" is not carried over (it described v4.1). No dev numbers, event text or month schedules beyond the published calendar and the month-12 limit.
- **`README.md`** (`a325009`): risk-first turn, event-choice line, evidence behind "no scripts", the new report sections. A second commit credits Rutvi Patel by full name in the team line.

Checks: dev-text scan clean (1,455 dev texts, 167 titles: the 21 bot games and 2 Haiku games on Rutvi's Mac plus main's local records); pre-play check passes; every rule named in the docs found in the Skill it is attributed to. Words: skills_design 2,010 → 2,429, decision_report 1,918 → 3,107 (the design docs are not loaded by the agent, so no token cost). Open: the video script (`VIDEO_SCRIPT.md`, main) still describes v4.1.

## v6 baseline: 3 Haiku games on the Skills at `9e0d952` (Rutvi, 28 Oct, branch `rutvi/round2-v6`)

Skills = v5.2 + G1–G5 + A–C. Player: claude-haiku via plain `skill-tester`, **not official platform**; three games in parallel on one dev server; main's guard pointed temporarily at this worktree's Skills. Each game: one `new_game`, observe/take_action paired, 0 `check_latest_logs`. Labels round2-v6-base-g1..g3 (records on Rutvi's Mac). No paid run (no key on this machine; DeepSeek runs need Kshitij's go-ahead).

| Game | Months | Ending | Score | Grades | First promotion | Incidents |
| --- | --- | --- | --- | --- | --- | --- |
| g1 | 24 | trust crisis | 31.1 | C B B B | M5 review | M20, M24 |
| g2 | 48 | completed | 70.1 | C C C B B A A B | M11 review | 0 |
| g3 | 48 | completed | 53.7 | C C B B B B B B | M11 review | M10 |

Mean 51.6 (v5.2 + G + A–C single earlier game: 65.8).

**Fix B held:** no note with `high`/`crit` and a non-REC mode in g1 and g2; quarter ends with a high signal took Defuse and Lay low (g1 M21; g2 M33; g3 M12–M42). Pre-promotion M6 in g2 took the key project with a high signal, as the rule allows.

**Problems found:**
1. **Stale signal (g3, g2).** The game's monthly risk remark was reassuring from M30 to M48 in g3 (once mildly worried, twice at the "piled up" level), but every note kept `high`. The agent laid low at 6 of the last 7 quarter ends (M30–M42 and M48) and was not promoted after M23. g2 kept `low` from M21 to M48 through reassuring remarks. Cause: the Skill says "the most recent remark **about risk**"; a reassuring remark was not read as one, so the old warning stayed "most recent", and the note's signal field was copied forward.
2. **Warnings between quarter ends are lost (g1).** The signal was high at M16–M17 and M20, but low at the M18 quarter end, so Energy rule 2 (current evidence) did not fire; incidents followed at M20 and M24. Defuse is decided only on the signal at the quarter end.
3. **Network lost just before the first review (g2, g3; g1 too).** Before the M5 review every game took story options that cost Network: declining, refusing, leaving a channel, keeping distance. In g2 two of them were justified in the note by the pre-review window itself ("no new commitment", "low-key exit"). The window's rule 2 ("take on no optional new commitment") pushes towards refusals, which usually cost Network. g2 and g3 missed the first-review promotion.
4. R stayed 0 in all three games (no story option was counted as a risk cue); incidents still came from story choices. Not addressed this round.
5. g1 bought Skill learning at the M6 opening quarter end (hard rule 1). Single slip, not addressed.

## v6 fixes (one commit each)

- **V1. Risk signal resets on reassurance** (problem 1). `state-assessment` Step 1.1: the signal is the latest remark on how things stand for you, warning **or reassuring**; each new one replaces the signal, and it is never copied from the last note. `career-run-loop` Turn protocol step 3: set the signal from the latest remark (a reassuring one resets it to `none`); never copy the mode or the signal from the last note. Trims: "Story effects are not shown in advance" (run loop), shorter salary note in the wealth row. Words: state-assessment 1,133 → 1,130, career-run-loop 995 → 993.
- **V2. A warning during the quarter buys Defuse** (problem 2). New `state-assessment` Step 1.6 "warned this quarter": any note since the last quarter end shows `high` or `crit`. It triggers Defuse at the quarter end (Step 6.3, and `quarterly-plan` Energy rule 2, which ranks above the deadline top-up), but not Lay low: the main action still needs current evidence, so a passing warning costs 2 Energy, not the quarter's growth. Trims: the after-promotion line, the trend line's second sentence, the three Energy-buying lines merged into one, the Reference line. Words: state-assessment 1,130 → 1,129, quarterly-plan 1,138 → 1,136.
- **V3. Keep the relationship before a review** (problem 3). `event-choice` pre-review window rule 2 no longer says "take on no optional new commitment" (which the agent read as "decline", costing Network); it now says: start no formal escalation, avoid flat refusals or stepping away, and prefer a partial yes, a smaller or later version of the request, or a private word. The growth filter (step 6) now names refusing, declining or stepping away as likely Network costs. This also removes the dev-sized "Output cost of 1" from the window rule (item 6 of the generality review). Words: event-choice 1,074 → 1,073.

## v6 retest: 3 Haiku games on V1–V3 (`29edc5a`, 28 Oct)

Same setup as the baseline (plain `skill-tester`, claude-haiku, **not official platform**, three games in parallel, guard pointed at this worktree and restored with `git checkout` afterwards). Labels round2-v6-g1..g3. Each game: one `new_game`, observe/take_action paired, 0 `check_latest_logs`.

| Game | Months | Ending | Score | Grades | First promotion | Incidents |
| --- | --- | --- | --- | --- | --- | --- |
| g1 | 47 | trust crisis | 48.6 | C B B B B A A | M5 review | M39, M47 |
| g2 | 48 | completed | 57.1 | C C C B B B B A | M11 review | 0 |
| g3 | 48 | completed | 61.8 | C C C B B B A A | M11 review | 0 |

| | Baseline (3 games) | v6 (3 games) |
| --- | --- | --- |
| Mean score | 51.6 | **55.8** |
| Completed 48 months | 2 of 3 | 2 of 3 |
| Earliest death | M24 | M47 |
| Incidents | 3 | 2 |
| Months with a stale signal (note `high`/`low` while the game's remark was reassuring for 3+ months running) | g3 M30–M48, g2 M21–M48 | g2 M38–M48 (`low` only) |
| Notes with `high`/`crit` and a non-REC mode | 56 (g3) | 6 (g3, one quarter end, M39; Defuse and Lay low were still bought) |

**V1 (signal resets):** works. The agent's signal now follows the game's remark (one month behind, because the remark is read at the next observation), and falls back to `none` after reassurance; no more runs of Lay low on a stale warning.
**V2 (warning during the quarter buys Defuse):** fired at the quarter end after most warnings (g1 M12, M30, M39; g2 M21, M27, M30, M36; g3 M21, M39). Missed once (g2 M12: a `high` at M10, quarter end bought recovery and the key project).
**V3 (partial yes before a review):** no visible effect on the first review. In all six games, the Network losses before the first review come mostly from **principled refusals of questionable requests** (refusing to campaign for someone, refusing to take files, insisting on accurate credit, raising an issue formally), where the alternative carried a risk cue. The risk filter ranks above the growth filter by design, so these are the cost of avoiding hidden risk. Early Health was 3 or 4 in most games (Health filter active), which also narrows the options. One formal escalation inside the window (g3 M4) broke window rule 2.

**Not fixed, for the next round:** hidden risk from story choices still causes incidents (R stayed 0 in all six games: the agent never labels its own choice as a risk cue); first-review promotion with Haiku stays at 1 of 3. Haiku is not the competition model: v5.2-A on DeepSeek was promoted at the first review.

## Request for Kshitij: paid DeepSeek runs of v6 (not started)

Rutvi's Mac has no competition key, and every paid run needs Kshitij's go-ahead, so nothing was run on DeepSeek. Proposal, after `rutvi/round2-v6` is pushed:

- **Version:** v6 = v5.2 + G1–G5 + A–C + V1–V3. Skills are final at `29edc5a`; later commits change only logs and design docs, so pin the run to `29edc5a` (or the branch tip; the Skills are identical).
- **Runs:** three, the minimum for the freeze rule (mean live score + 0.1 × token score), compared with v4.1 (four runs) and v5.2 (one run, 64.92).
- **Queue line** for `tools/run_queue.sh`: `"v6-A v6 29edc5a"` (then `v6-B`, `v6-C`), with the usual spend guards and watchdog; the pre-play check passes on this branch.
- **What to check in each run's notes** (these are what the Haiku games tested):
  1. no note with signal `high`/`crit` and a mode other than REC;
  2. the signal goes back to `none` after a reassuring remark (no stale `high` across quarters);
  3. a quarter end after any `high`/`crit` month buys Defuse (V2);
  4. Network and Output going into the first review, and whether it promotes;
  5. tokens per month against v4.1's (about 1.5M) — V1–V3 left every Skill the same length or shorter.

## v7 (Rutvi, 28 Oct, branch `rutvi/round2-v7` from `rutvi/round2-v6`)

**Negative finding first (no Skill change):** can the risk-cue list be widened from data? Across all 54 local game records (bot and Haiku, 2,283 story choices with the game's monthly risk level), the rise in that level over the next two months was compared by the kind of option chosen (matched by plain-English keywords). Mean rise after any story choice +0.37; after shortcuts or cover-ups +0.53 (already a risk cue); after delaying a known problem +0.40, vague or rosy reporting +0.40, going along +0.37, staying silent +0.34, open or honest options +0.33. Apart from shortcuts and cover-ups, no type stands out from the average, so the cue list is unchanged. Hidden risk looks spread across many choices rather than tied to one option type the agent could learn to avoid.

- **V4. First review month stated as a number.** v5.2-A (DeepSeek) set `nextRev M7` at month 1, reading "6 months after the start" as month 1 + 6; Haiku used M6. `state-assessment` Step 5.2 now says: before any grade, `nextRev` is M6 (the published six-monthly calendar; never M7). Docs updated where they described the old wording. Words: state-assessment 1,129 → 1,120.
- **V5. Opening quarters named where they are used.** In the v6 baseline, g1 bought Skill learning (2 points, costs Health) at the M6 quarter end, against hard rule 1. The growth default only said "the opening quarters are over", with the months defined further down in the hard rules. It now says "the opening quarters (months 3 and 6) are over"; hard rule 1 is shortened to match. Words: quarterly-plan 1,136 → 1,135.

## v7 retest: 3 Haiku games on V4–V5 (`c590741`, 28 Oct)

Same setup (plain `skill-tester`, claude-haiku, **not official platform**, three games in parallel, guard restored with `git checkout` afterwards). Labels round2-v7-g1..g3. Each game: one `new_game`, observe/take_action paired, 0 `check_latest_logs`.

| Game | Months | Ending | Score | Grades | First promotion | Incidents |
| --- | --- | --- | --- | --- | --- | --- |
| g1 | 48 | completed | **71.0** | C B B B B A A B | M5 review | 0 |
| g2 | 48 | completed | 55.1 | C C B B B B B B | M5 review | M20 |
| g3 | 48 | completed | 54.4 | C C C B C B B B | M11 review | M24 |

| | Baseline | v6 | v7 |
| --- | --- | --- | --- |
| Mean score (3 games each) | 51.6 | 55.8 | **60.2** |
| Completed 48 months | 2 of 3 | 2 of 3 | **3 of 3** |
| Promoted at the first review | 1 of 3 | 1 of 3 | 2 of 3 |
| Incidents | 3 | 2 | 2 (none a second) |

- **V4:** all three games wrote `nextRev M6` before the first grade.
- **V5:** no 2-point Health-costing Energy at the opening quarter ends.
- **High signal → REC:** 4 of 109 high/crit notes in the three games had a non-REC mode (g1 M40, three notes; g2 M6, one); the quarter-end actions were right in both.
- **V2 adherence, measured across the six v6 and v7 games:** of 28 quarter ends with a `high`/`crit` note earlier in the quarter, 22 bought Defuse. Of the 6 misses, 1 was Health REC taking every point (rule 1, correct) and the rest came when the signal had eased by the quarter end (v7-g2 M9, M12, M33; v7-g1 M42; v6-g2 M12): the agent did not look back at its earlier notes.
- A mild `low` signal was still carried through reassuring months in v7-g1 (M9–M37); it triggers nothing.

Six-game samples on a different model and different event draws: the direction is consistent across the three steps, but the DeepSeek runs decide.
- **V6. The quarter note says whether there was a warning.** Most V2 misses came when the signal had eased by the quarter end and the agent did not look back. `quarterly-plan` Step 1 now asks it to look back at its notes since the last quarter end and, if any shows `high` or `crit`, to write `warned` in this quarter's notes and apply Energy rule 2. Making a judgement visible in the note worked for the pre-review window arithmetic (v5.2) and for the risk-first mode (B). Trims: "taking no main action wastes the quarter", the rotation example, the schema reminder in Step 6, "each review is a deadline" (already in the build/deadline rules). Words: quarterly-plan 1,135 → 1,132.

## V6 retest: 3 Haiku games (`e36fd8c`, 28 Oct)

Same setup; labels round2-v7b-g1..g3; guard restored afterwards. Each game: one `new_game`, observe/take_action paired, 0 `check_latest_logs`.

| Game | Months | Ending | Score | Grades | First promotion | Game incidents | Incident counted by the agent |
| --- | --- | --- | --- | --- | --- | --- | --- |
| g1 | 48 | completed | 54.9 | C B B B B B B A | M5 review | M21 | from M16 (false) |
| g2 | 24 | dismissed (second weak half-year review) | 28.8 | C C D C | none | 0 | from M18 (false) |
| g3 | 48 | completed | 65.1 | C C C B B B A A | M11 review | 0 | none |

Mean 49.6 (v7 on V4–V5: 60.2). The drop is the g2 dismissal; three-game samples swing widely.

- **V6 did not come into play:** in these games every quarter end after a warning still showed `high` at the quarter end, and Defuse was bought at 6 of 7 (the miss, g2 M15, put every point into Health recovery). The word `warned` was never written. V6 stays (no cost, no harm seen) but is unconfirmed.
- **False incidents (new problem):** in g1 and g2 the agent raised its incident count from story text that described damage, with no incident in the game. Each opened a caution window: g1 laid low at five quarter ends in a row (M15–M24); in g2 the false incident came right after a D grade at M17, and the agent laid low at M18 instead of pushing for the next review, which was also weak (C), and the run was dismissed. The same false count appeared once in the v5.2 + A–C game.
- **Policy conflict exposed by g2:** after a D the Skills say the next review is survival-critical (push Output, no optional risk), but the main-action list puts Lay low (risk evidence) above the key project, so a high signal after a D gives up the review.
- **V7. Only the game's own incident message counts.** `state-assessment` Step 1.2: add 1 to B only when the `events` text reports actual damage to you; a story situation or an option's outcome never counts, however bad it sounds. Fixes the false incidents (V6 retest g1, g2; v5.2 + A–C game). Trim: the weak-reviews row of the near-limit table points to Step 5 and `quarterly-plan` instead of repeating them. Words: state-assessment 1,120 → 1,120.
- **V8. After a D, the key project stays until the next review.** The Skills already say a D makes the next review survival-critical (push Output, no optional risk), but the main-action list put Lay low (risk evidence) above the key project, so a high signal after a D gave up the review (V6 retest g2, dismissed). `quarterly-plan` Step 5 line 3 now ends: after a D, until the next review, use line 5 (Energy rule 2 still defuses); `state-assessment` Step 6.4 says the same for the caution window. Both outcomes end a run, a second weak review for certain and a second incident only with some chance, and Defuse still answers the risk. Trims: the "After a D grade" line of "Across the 48 months" (now in the rule itself), the rotation example in the skill row, a shorter tie-break line. Words: quarterly-plan 1,132 → 1,131, state-assessment 1,120 → 1,119.

## V7–V8 retest: 3 Haiku games (`a61b2ca`, 28 Oct)

Same setup; labels round2-v7c-g1..g3; guard restored afterwards.

| Game | Months | Ending | Score | Grades | First promotion | Game incidents |
| --- | --- | --- | --- | --- | --- | --- |
| g1 | 48 | completed | 58.0 | C B B B B B A A | M5 review | M46 |
| g2 | 24 | dismissed (second weak half-year review) | 23.7 | C C D D | none | 0 |
| g3 | 32 | trust crisis | 41.9 | C B B B B | M5 review | M5, M32 |

Mean 41.2. V7: no false incident in any game (the M5 incident in g3 was real and counted). V8 did not come into play (g2's D at M17 came with no risk evidence; it was a growth failure: Network and Output lost in story choices before each review).

**Across all 16 Haiku games on round-2 versions with our changes** (G1–G5 onwards), 7 were promoted at the first review; on Kshitij's v5, v5.1 and v5.2 games, 6 of 6 were. Every game that reached the first review with Network at 2 or below missed it (5 of 5), but in most of them the agent did not apply the Network-low recover rule at all (Network 0 with no REC(N) note), so G1's wording is not shown to be the cause. Open question for the next round: compare G1 against v4.1's "Network 2 or lower" on the DeepSeek runs, or restore the fixed band for entry level only. Haiku scores swing widely between batches (means 51.6, 55.8, 60.2, 49.6, 41.2 for five batches of three); the DeepSeek runs decide.
