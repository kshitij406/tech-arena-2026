# Mechanics draft (auto-generated)

Generated 2026-10-26 01:56 from 1745 bot games (`tools/bot/runs/exp1/results.jsonl`). Regenerated at every checkpoint; the curated, human-checked version is `MECHANICS.md`. Development notes only: nothing here goes into `solution/`.

All policies share one frozen story-choice table (`kb_snapshot1.json`), so story choices follow the same rules in every policy. The remaining noise is the game's own draw of events. Policies differ only in quarterly Energy and main-action rules.

## Policy comparison

| Policy | n | Completed (±se) | Mean score | Mean score, completed | Event-caused endings | Quarterly-caused endings | Mixed (reviews) | Score excl. event-caused | Grades |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| skillv2 | 100 | 61% ±5% | 48.3 | 63.0 | 21 | 0 | 18 | 53.7 | A93 B308 C201 D32 |
| skillv6 | 100 | 63% ±5% | 48.0 | 62.7 | 15 | 0 | 22 | 51.9 | A96 B294 C200 D42 |
| skillv4 | 100 | 57% ±5% | 47.9 | 64.1 | 14 | 0 | 29 | 50.3 | A91 B287 C209 D49 |
| skill | 100 | 58% ±5% | 47.8 | 63.5 | 20 | 0 | 22 | 52.1 | A82 B307 C202 D38 |
| laylow | 100 | 53% ±5% | 46.5 | 62.4 | 26 | 0 | 21 | 51.3 | A88 B298 C193 D36 |
| skillv5 | 100 | 56% ±5% | 46.0 | 62.8 | 22 | 0 | 22 | 51.6 | A74 B280 C217 D36 |
| skillv1 | 100 | 53% ±5% | 45.6 | 61.9 | 22 | 0 | 25 | 49.4 | A85 B286 C211 D40 |
| skillv3 | 100 | 53% ±5% | 45.4 | 63.0 | 19 | 0 | 28 | 48.9 | A75 B268 C210 D55 |
| defuse | 100 | 51% ±5% | 44.5 | 62.8 | 28 | 0 | 21 | 50.8 | A73 B267 C201 D47 |
| alt | 100 | 47% ±5% | 42.2 | 62.5 | 20 | 0 | 33 | 46.1 | A62 B239 C217 D66 |
| skill_laylow | 100 | 50% ±5% | 41.6 | 58.9 | 17 | 0 | 33 | 44.6 | A44 B263 C219 D68 |
| mentor | 100 | 40% ±5% | 41.3 | 63.8 | 37 | 0 | 23 | 48.3 | A53 B248 C209 D45 |
| safe | 100 | 41% ±5% | 40.4 | 62.1 | 32 | 0 | 27 | 46.6 | A55 B240 C196 D50 |
| report | 100 | 45% ±5% | 40.4 | 60.5 | 28 | 0 | 27 | 46.0 | A60 B251 C190 D50 |
| alt2 | 100 | 42% ±5% | 40.1 | 62.7 | 24 | 0 | 34 | 44.5 | A45 B243 C192 D65 |
| adaptive | 100 | 35% ±5% | 38.7 | 62.5 | 30 | 0 | 35 | 41.8 | A60 B208 C200 D65 |
| push | 100 | 15% ±4% | 31.1 | 57.2 | 1 | 71 | 13 | 31.2 | A27 B181 C183 D37 |
| greedy | 45 | 2% ±2% | 18.1 | 52.2 | 1 | 39 | 4 | 18.0 | A1 B28 C63 D11 |

Score excl. event-caused = mean score after removing games whose ending is attributed to story choices; it is the cleanest comparison of quarterly rules.

## Ending attribution

| Ending | Attributed to | Games |
| --- | --- | --- |
| Completed | - | 821 |
| Dismissed | mixed | 437 |
| Trust | event | 360 |
| Trust | quarterly | 90 |
| Blackout | quarterly | 20 |
| Blackout | event | 9 |
| Broke | event | 8 |

Rules: Trust crisis counts as quarterly-caused if the policy's quarterly actions added hidden risk in that game (game-reported HiddenRisk on the chosen options), otherwise event-caused. Blackout or Breakdown counts as quarterly-caused if a Health-costing Energy action (High-intensity work or Skill learning) was taken in the last two quarters, otherwise event-caused. Broke is event-caused (no quarterly action costs Wealth). Dismissal and other endings are mixed: reviews depend on growth that both shape.

## Robustness check (exp2: keyword story choices instead of the learned table)

| Policy | n | Completed (±se) | Mean score | Mean score, completed | Event-caused endings | Quarterly-caused endings | Mixed (reviews) | Score excl. event-caused | Grades |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| laylow | 80 | 8% ±3% | 22.4 | 51.3 | 56 | 0 | 18 | 27.2 | A1 B49 C121 D45 |
| skillv6 | 80 | 9% ±3% | 22.0 | 45.5 | 54 | 1 | 18 | 25.8 | B46 C125 D48 |
| skillv1 | 80 | 1% ±1% | 20.1 | 53.3 | 55 | 0 | 24 | 19.8 | B26 C140 D59 |
| safe | 80 | 2% ±2% | 20.0 | 44.7 | 72 | 0 | 6 | 24.4 | B25 C109 D20 |
| report | 80 | 0% ±0% | 19.8 | 0.0 | 71 | 0 | 9 | 17.1 | A1 B20 C116 D30 |
| skill | 80 | 0% ±0% | 19.6 | 0.0 | 70 | 2 | 8 | 17.1 | B22 C106 D29 |
| skillv4 | 80 | 1% ±1% | 19.6 | 56.0 | 61 | 1 | 17 | 22.9 | B15 C122 D42 |
| skillv2 | 80 | 1% ±1% | 18.2 | 38.6 | 69 | 0 | 10 | 21.4 | B5 C121 D38 |

If the order of the main policies is the same here, the quarterly conclusions do not depend on how story choices are made.

## Raw mechanics output

```text
games: 1745

1. Stats just before a review, by grade (mean)
   grade     n  health  dignit   skill  networ  output  wealth  level  risk
   A      1164     9.0    10.0    88.5    35.6    25.8    24.8    4.0   0.2
   B      4496     8.9     9.9    48.1    21.4    16.7    13.8    3.2   0.3
   C      3513     8.1     9.8    10.8     3.2     2.9     3.7    1.2   0.1
   D       832     8.9     9.8     9.5     2.7     2.5     6.6    1.0   0.3
   grade by level (count):
     L1: {'C': 2949, 'D': 798}
     L2: {'B': 1020, 'C': 529, 'D': 31}
     L3: {'B': 1811, 'C': 29, 'D': 3}
     L4: {'A': 1135, 'B': 1340, 'C': 2}
     L5: {'A': 29, 'B': 323, 'C': 4}
     L6: {'B': 2}
   grade by review number (count):
     review 1: {'C': 1732}
     review 2: {'B': 401, 'C': 1262}
     review 3: {'B': 812, 'C': 320, 'D': 455}
     review 4: {'A': 4, 'B': 924, 'C': 162, 'D': 374}
     review 5: {'A': 70, 'B': 863, 'C': 27, 'D': 2}
     review 6: {'A': 257, 'B': 651, 'C': 3, 'D': 1}
     review 7: {'A': 439, 'B': 420, 'C': 5}
     review 8: {'A': 394, 'B': 425, 'C': 2}
   Output gained since previous review vs grade (mean):
     A: 1.5 (n=1164)
     B: 4.9 (n=4496)
     C: 0.8 (n=1781)
     D: 0.3 (n=832)

2. Change across a promotion notice (after - before, mean; includes one story action)
   n=3835 health=-0.1 dignity=-0.4 skill=0.2 network=-1.5 output=0.0 wealth=0.8
   promotions per completed game: 3.7

3. Hidden risk
   games with >=1 first blow-up message: 1237 / 1745; trust-crisis deaths: 458
   HR levels in the two months before a first blow-up: [((0, 0), 226), ((2, 2), 218), ((0, 1), 176), ((1, 2), 113), ((0, 2), 108), ((1, 1), 87)]
   risk from quarterly actions (game-reported, mean per game): -3.7

4. Endings
   Completed     813  months median 49
   Trust         458  months median 23.0
   Dismissed     437  months median 24
   Blackout       29  months median 7
   Broke           8  months median 11.0

5. Completed games: 821
   mean weighted: level=14.2 wealth=8.2 resilience=14.5 skill=12.5 risk_control=6.3 network=6.6
   bottom third: q=54.9 level=4.2 health=9.3 dignity=9.9 skill=79.7 network=33.6 output=25.3 wealth=28.0 promos=3.2 grades=Counter({'B': 1246, 'C': 761, 'A': 161, 'D': 16})
   top third: q=69.1 level=5.1 health=9.5 dignity=10.0 skill=118.4 network=46.1 output=34.8 wealth=36.5 promos=4.1 grades=Counter({'B': 1257, 'A': 551, 'C': 376})

```
