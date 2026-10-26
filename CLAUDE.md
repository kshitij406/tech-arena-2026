# Project rules for Claude

- Fair play: never search, open or read engine state databases (`*.sqlite3`, `*.db`), `.data` files or package internals (engine and dataset packages under any `.venv`/`site-packages`, `.career_sim_runner/`, `tools/bot/runs/`). Always scope searches to named folders (for example `grep -rn PATTERN solution tools/gamelog`), never the repo root or `tools/` as a whole; `.ignore` and `.rgignore` list the excluded paths.
- The API key goes only in `vendor/techarena-career-sim/.env` (no root `.env` exists); never write it anywhere else or print it. Every paid run needs Kshitij's go-ahead (`RUN_PLAN.md`).
- `solution/` is the submission: no dev-dataset text, numbers or month schedules in it; run `python3 tools/devtext_scan.py solution` after every Skill change and log changes in `DEV_LOG.md`.
