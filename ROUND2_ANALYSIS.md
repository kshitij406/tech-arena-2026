# Round 2 analysis: why story choices lose Output and Network before the first review

Dev analysis only (not part of `solution/`). Sources: our own run outputs only, read-only:
- `results/logs/<run>-play.log`: the options shown, the choice, the note and the stats at every turn;
- `gamelogs/games/*.json`: the exact effect of each chosen option. Agent records, plus bot records for what the options the agent did not take do; story effects are fixed per option, so one observed outcome per option across thousands of plays.

No engine files, databases or runner folders were read. Event and option text is described in our own words; nothing is quoted.

**Runs (12).** Reasoning text is not in our logs (the JiuwenSwarm log records only reasoning token counts), so "which step the agent applied" comes from its notes.

| | Runs |
|---|---|
| Missed the M6 promotion (7) | v4.2-A, v4.3-A, v4.4-A, v4.4-B (stopped at M12), v4.7-A, v4.1-D, scripts-v5-A |
| Promoted at M6 (5) | v4.1-C, v4.2-B, v4.1-E, v4.2-C and v4.2-D (both stopped early) |

Paid run 1 (promoted at M6) has a game record but no play log in `results/`, so its untaken options are unknown and it is left out. For the three stopped runs (no game record) the effect of each chosen option is taken from the effect table.

## 1. The deciding fact: stats at the review, not the number of costly choices

Growth stats at the first review (the first M6 turn):

| | Skill / Network / Output at the review | Output- or Network-costing story choices, M1–M5 | Of those in M5 |
|---|---|---|---|
| Promoted (5 runs) | **9 / 3 / 3 in all five** (the highs seen at the entry level) | 17 (2 to 5 per run) | **0** |
| Missed (7 runs) | below on at least one: O2 (v4.2-A, v4.3-A, v4.7-A), N2 (v4.4-A), N2 O2 (v4.1-D), S8 N2 O2 (v4.4-B), O0 (scripts-v5-A) | 25 (2 to 5 per run) | **6, in 5 runs** |

- The earlier rule of thumb ("promoted runs had at most one Output-costing choice") does not hold with 12 runs. v4.1-E and v4.2-D were promoted with two Output costs each.
- What separates the groups is timing.
  - The M3 quarter end is the last Energy before the review; the M6 one comes after it. It brought Output back to its high in 11 of 12 runs.
  - Every missed run then lost Network or Output in months 4–5, and no later story choice gave it back.
  - The promoted runs also took losses in month 4 (four of five runs), but story gains in months 4–5 refilled them. None of them took a loss in month 5.
- Network refills more easily than Output: of 174 story choices before the review, 115 gave Network and 57 gave Output.

**The window that decides the first review is the six story choices after the last quarter end before it.** A loss there is permanent unless later events happen to offer a gain.

## 2. Every costing choice before the first review (42)

Option types use the cue-table categories (P principled, C cooperative, Dev developing ability, E effortful, O open delivery, Pa passive, H hostile, R risk cue). "Boundary" marks principled options that decline a request or protect personal time; the cue table has no row for them (see §4). "Safe option" means an option that cost neither Network nor Output and had no risk cue; its observed side effect is in brackets.

Classes:
- **RI** (rule ignored): a safe option survived the Health, risk and money filters, without taking Health or Dignity into the REC band, and the cost was readable from the chosen option.
- **TL** (rule too low in the filter order): a safe option existed, but an earlier step (Health filter) struck it, at a cost of 1 to 2 Health.
- **NS** (no safe option): every option cost Network or Output, or the safe one carried a risk cue or would take Health or Dignity to 4 or lower.
- **NR** (cost not recognisable): a safe option survived, but the chosen option's wording gave no sign of the cost; it showed only afterwards.

**D** marks a loss still missing at the review.

### Missed the M6 promotion

| Run | M | Situation (our words) | Options | Chosen | Cost | Step in the note | Safe option? | Cost visible? | Class |
|---|---|---|---|---|---|---|---|---|---|
| v4.2-A | 2 | late-night messages, manager praises instant replies | E, P/boundary, P (private suggestion), E | boundary | N−1 | "protect health" (Health filter at H5) | yes, private suggestion (D+, S+) | no | NR |
| v4.2-A | 3 | weekend: optional training, extra delivery, or rest | Dev, E, boundary | rest | S−1 N−1 O−1 | "guard health" at H6 | delivery only, at H−2 (to 4) | partly (work deferred) | NS |
| v4.2-A | 4 | senior takes credit for a junior's work | P (public), P (private), Pa, Pa | public correction | N−2 | "credit openly" | yes, private request (D+) | yes (senior loses out) | RI |
| v4.2-A | 4 | same, follow-up after the senior turns cold | P (facts to manager), C (take on the senior's work) | take on work | O−1 H−1 D−1 | REC(N1) mode rule | yes, facts to manager (D+) | yes (extra work) | **RI, D** |
| v4.3-A | 1 | covering a colleague's peak on-call shifts | E (take shifts), boundary (decline) | decline | N−1 O−1 | REC(H4), "protect health" | take shifts at H−2 (to 2) | no | NS |
| v4.3-A | 3 | manager asks about a peer competing for a visible trip | P (credit peer), P+self-promotion, P (neutral), H | self-promotion | N−1 | BAL, add own visibility | yes, neutral answer (D+, S+) | no | NR |
| v4.3-A | 3 | weekend: training, delivery, or rest | Dev, E, boundary | rest | S−1 N−1 O−1 | REC(N2), but "protect wellbeing" at H6 | delivery only, at H−2 (to 4) | partly | NS |
| v4.3-A | 4 | blunt or gentle feedback on a new joiner's first merge request | P (direct), C (questions), R (approve now) | questions | O−1 | REC(risk), "psych safety" | no (direct costs N) | partly | **NS, D** |
| v4.4-A | 2 | objection to another team's design | O (public), C (private 1:1) | private | S−1 O−1 | BAL, weakest stat Network | no (public costs N) | no | NS |
| v4.4-A | 3 | same, follow-up: record it or share it widely | O (record), O (share) | record | S−1 O−1 | "keep trust" | no | no | NS |
| v4.4-A | 3 | peer competing for a visible trip | as above | self-promotion | N−1 | "brief self-advocacy" | yes, neutral | no | NR |
| v4.4-A | 5 | chatty colleague interrupting before a deadline | P/boundary (polite), H, C (chat briefly then steer back), H (report) | polite boundary | N−1 | "protect delivery" (believed it protected Output) | yes, brief chat (H−1, at H6) | no | **NR, D** |
| v4.4-B | 2 | late-night messages | as above | boundary | N−1 | REC(H4), Health filter | yes, private suggestion | no | NR |
| v4.4-B | 3 | after-work exercise or stay late | boundary/rest, E, E (both) | exercise | O−1 | Health filter at H5 | stay late, at H−1 | partly | TL |
| v4.4-B | 5 | credit follow-up: escalate with evidence or drop it | P (escalate), Pa (drop) | escalate | N−1 | "principled" | drop only, at D−2 | yes | **NS, D** |
| v4.4-B | 5 | weekend: training, delivery, or rest | Dev, E, boundary | rest | S−1 N−1 O−1 | "keep balance" at **H9** | yes, delivery (O+, N+; H−2 to 7) | partly | **RI, D** |
| v4.7-A | 2 | security flaw in a shipped dependency | O (report and rebuild), R (sit on it) | report | N−1 O−2 | risk filter | no | yes | NS |
| v4.7-A | 5 | after-work exercise or stay late | as above | exercise | O−1 | Health filter at H5 | stay late, at H−1 (to 4) | partly | **TL, D** |
| v4.1-D | 4 | feedback on a new joiner's first merge request | as above | questions | O−1 | BAL | no | partly | **NS, D** |
| v4.1-D | 5 | credit follow-up: escalate or drop | as above | escalate | N−1 | "escalate with evidence" | drop only, at D−2 | yes | **NS, D** |
| scripts-v5-A | 1 | thanking a colleague who helped | C (lunch), C/O (formal note to their manager), Pa (help them later) | formal note | O−1 | REC(N2) | yes, the passive-reading option (N+, O+) | no | NR |
| scripts-v5-A | 1 | a departing colleague wants company files kept for them off the systems | P (refuse), R (keep quietly), P (take and report) | refuse | N−1 | "principle" | no (report also N−1) | no | NS |
| scripts-v5-A | 3 | objection to another team's design | as above | private | S−1 O−1 | BAL | no | no | NS |
| scripts-v5-A | 4 | invitation to a cross-team design review | Dev/E (accept and prepare), boundary (decline, keep time for own delivery) | accept | O−2 H−1 | "expand cross-team influence" (long-term standing) | likely: decline (never observed) | yes (time away from delivery) | **RI, D** |
| scripts-v5-A | 5 | same, follow-up: formal written objection or file it as an appendix | P/E (formal), P (appendix) | formal | N−1 O−1 | "build reputation" | unknown (never observed) | yes (effort, owner loses out) | **RI, D** |

### Promoted at M6

| Run | M | Situation (our words) | Chosen type | Cost | Safe option? | Class | Refilled before the review? |
|---|---|---|---|---|---|---|---|
| v4.1-C | 1 | peer competing for a visible trip | self-promotion | N−1 | yes, neutral | NR | yes |
| v4.1-C | 1 | collaborator shifts blame in a client meeting | P (facts and timeline) | N−1 | no | NS | yes |
| v4.1-C | 3 | feedback on a new joiner's first merge request | P (direct; note "protect output") | N−1 | no | NS | yes |
| v4.1-C | 4 | ex-colleague fishing for confidential plans | boundary (refuse) | N−1 | no (alternatives cost D or carry risk) | NS | yes (M5) |
| v4.1-C | 4 | chatty colleague before a deadline | polite boundary | N−1 | yes, brief chat | NR | yes (M5) |
| v4.2-B | 1 | named on an award for others' work | P (ask to name only the doers) | N−2 | no | NS | yes |
| v4.2-B | 2 | thanking a colleague who helped | formal note | O−1 | yes, passive-reading | NR | yes |
| v4.1-E | 2 | colleague trading favours for votes | boundary (refuse) | N−2 | no | NS | yes |
| v4.1-E | 3 | weekend: training, delivery, or rest | rest, at H3 | S−1 N−1 O−1 | delivery only, at H−2 (to 1) | NS | yes |
| v4.1-E | 4 | a client credits the team with a capability not yet shipped | P (correct it on the spot) | N−1 O−1 | yes, correct it in writing afterwards (D+, S+) | RI | yes (M5) |
| v4.2-C | 2 | thanking a colleague who helped | formal note | O−1 | yes, passive-reading | NR | yes |
| v4.2-C | 3 | peer competing for a visible trip | self-promotion | N−1 | yes, neutral | NR | yes |
| v4.2-C | 3 | a departing colleague wants files kept for them | P (take and report) | N−1 | no | NS | yes |
| v4.2-C | 4 | ex-colleague fishing for plans | boundary (refuse) | N−1 | no | NS | yes (M5) |
| v4.2-D | 3 | build in-house or adopt a known stack | Dev (in-house, long build) | O−1 | yes, adopt (O+) | RI | yes |
| v4.2-D | 4 | same, follow-up: copy quietly or request more time | P (delay and report the risk) | N−1 O−1 | no (other is a risk cue) | NS | yes (M4/M5) |
| v4.2-D | 4 | chatty colleague before a deadline | polite boundary | N−1 | yes, brief chat | NR | yes (M4) |

## 3. Failure classes

| Class | Missed runs: all costs (25) | Missed runs: losses still missing at the review (10) | Promoted runs (17) |
|---|---|---|---|
| RI rule ignored | 5 | **4** (v4.2-A, v4.4-B, scripts-v5-A ×2) | 2 |
| TL too low in the filter order | 2 | 1 (v4.7-A) | 0 |
| NS no safe option | 12 | **4** (v4.3-A, v4.4-B, v4.1-D ×2) | 9 |
| NR cost not recognisable | 6 | 1 (v4.4-A) | 6 |

- **Rule ignored** is the largest class among the losses that decided a review, and it has three causes:
  - the mode rule applied before the growth filter: REC(N1) chose a Network gain that cost Output;
  - "prefer long-term standing" or "reputation" used to take on optional extra work or formal escalations;
  - Health protection with Health high (rest chosen at H9).

  None of the notes on these decisive losses names the growth filter or protecting Output; they name Health, the mode, principle or reputation. A few other notes do protect Output (v4.1-C's merge-request feedback choice, for example).
- **No safe option** is as common in promoted runs as in missed ones. The difference is when it happens: in months 4–5, with no time left to refill. Of the four decisive NS cases:
  - two are the follow-up step of a credit dispute the agent chose to pursue;
  - two are a feedback on a new joiner's merge request where every option cost.

  The two decisive RI losses in scripts-v5-A are also the two steps of one optional commitment the agent accepted in month 4.
- **Cost not recognisable**, three recurring kinds:
  - boundary options: declining, protecting personal time, a polite "not now". The agent reads them as principled (Dignity +, can raise Network) and even as protecting Output, but they cost Network (the person refused) or Output (work deferred). The cue table has no row for them.
  - self-promotion at a peer's expense: costs Network.
  - a "do it later or low-key" option that the cue table reads as passive (little gain) was the safe one: an informal thank-you instead of a formal note.
- **Too low in the filter order:** the Health filter at H5 struck a 1-point Health cost and accepted an Output loss in the last month before the review. Health was then refilled at the M6 quarter end anyway, which comes right after the review.
- **Compared with the promoted runs:** they had the same kinds of costs (boundary, principled confrontation, cooperative Output costs). But their last loss came by month 4, and later events refilled it. Two of their RI cases came in month 3 or 4 and were refilled too. Nothing here shows the promoted runs followed the rules better before the review; they took their losses earlier.

## 4. Proposed changes to event-choice for Round 2 (at most 3; not applied)

Our own wording, generic option types, no event cues. Each goes on the bot or the `skill-tester` first; a paid run needs Kshitij's approval.

1. **Add a "Boundary" row to the cue table** (class NR, also most of the costs in the promoted runs).
   - Row: *Boundary or self-protective: declining a request, protecting rest or personal time, deferring work, a polite "not now" → Health + or Dignity +; often costs Network with the person refused, or Output for the work put off.*
   - Add to the principled row: *taking visibility at a peer's expense costs Network.*
   - Add to the passive row: *a low-key or later version of a helpful gesture can cost nothing.*

   Effect: the growth filter sees these costs before the choice.
2. **Review window: the growth filter outranks the mode rule and the preferences** (class RI; also how to pick within NS).
   - When to apply: from the last quarter end before a review until the review (with first-promotion growth still in force), with Network or Output at its observed limit.
   - What it says:
     - *Neither the mode rule (REC for Network included), nor long-term standing, nor Health protection with Health 6 or higher may pick an option that may cost Network or Output.*
     - *Do not take on optional extra commitments or start formal escalations: their follow-ups tend to leave only costly options.*
     - *If every option costs, let the cost fall on Network rather than Output, because story choices refill Network about twice as often.*
   - Note: the current step order already puts the growth filter before the mode rule. The change is to say outright that the mode rule and the in-every-mode preferences cannot undo it. The notes show the agent applied them on top.
3. **Health filter in the last month before a review** (class TL).
   - Rule: *with Health 5 and Network or Output at its limit, an option costing at most 1 Health is allowed when the alternative costs Network or Output; the quarter end right after the review restores Health.*
   - Keep the full filter at Health 4 or lower.
   - Evidence: one decisive case and one refilled case. This is the weakest of the three, so test it last.

## 5. A bigger quarter-end Output top-up: not worth testing now

- At the first review, the deadline quarter end (M3) restored Output to its observed high in 11 of 12 runs. The exception, v4.2-C, was one point short and was promoted anyway after story gains. More Output points on a stat already at its limit are wasted.
- At all 66 reviews in these runs, Output was below its level high right after the deadline quarter end only 4 times. It was lost between that quarter end and the review (same level) 21 times.
- So the loss happens after the last Energy, and only story choices can protect it: proposals 1 and 2.
- Not recommended for Round 2. If tested at all, use the bot: a planner variant buying up to 2 Output points at the deadline quarter end when Output is 2 or more below its observed limit. Expect little, since that state was rare.
