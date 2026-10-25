# Mock environment notes (practice only)

Applies only to our practice simulation, tools `mcp_career-sim_*`. Delete or replace for the real environment.

- Tools: `mcp_career-sim_get_status`, `mcp_career-sim_list_actions`, `mcp_career-sim_take_action(action_id)`, `mcp_career-sim_end_month`.
- 3 action points per month. `end_month` is free and returns the new metrics, so status at the next month start is a cheap confirmation.
- `list_actions` shows effect directions only (`+skills -wealth`), not sizes.
- Monthly drift: health and relationships fall about 2 per month, skills about 1. Wealth rises slowly.
- `negotiate_raise` succeeds more often with high productivity plus skills and has a 6-month cooldown. A refusal costs dignity.
- `toxic_manager` ends after `set_boundaries` twice.
- `layoff_rumour`: on its last month you lose your job if productivity is below 50, unless you used `job_search`.
