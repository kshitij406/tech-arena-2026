# exp6: v8 vs v8b2 (candidate b with a lowest-risk filter on story options first)

Same frozen story table and seed indices 1000+i as exp1; 200 games per policy, run together on 2026-10-26.

| Policy | n | Completed (±se) | Mean score | Mean score, completed | Event-caused endings | Quarterly-caused endings | Mixed (reviews) | Score excl. event-caused | Grades |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| skillv8 | 200 | 55% ±4% | 46.4 | 63.7 | 45 | 0 | 46 | 51.3 | A166 B565 C416 D94 |
| skillv8b2 | 200 | 32% ±3% | 35.3 | 64.3 | 65 | 0 | 70 | 41.6 | A122 B297 C341 D129 |
skillv8: n=200 promoted by M12 64% promos/game 2.42 causes [('Completed', 109), ('Dismissed', 46), ('Trust', 43), ('Blackout', 2)]
skillv8b2: n=200 promoted by M12 36% promos/game 1.37 causes [('Dismissed', 69), ('Completed', 65), ('Blackout', 27), ('Broke', 23), ('Trust', 15), ('You', 1)]
