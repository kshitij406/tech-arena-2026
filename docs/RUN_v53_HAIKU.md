# Running free Haiku games for round2-v53 (Linux, dev MCP server)

The dev career-emulator MCP server (`.mcp.json`) runs only on the Linux box where it was set up. These games cost nothing (they are Claude subagent games, not paid runner calls).

## 1. Fetch and add the worktree (once)

```bash
cd ~/TechArena
git fetch origin round2-v53
git worktree add ~/TechArena-wt/round2-v53 round2-v53
```

## 2. The tester agent

`~/.claude/agents/skill-tester-r2v53.md` is a user-level agent with `model: haiku`. Its hook passes the agent name and Skills folder as arguments:

```text
python3 /home/kxitiz/TechArena/tools/hooks/skill_tester_guard.py --agent skill-tester-r2v53 --skills /home/kxitiz/TechArena-wt/round2-v53/solution/skills
```

So no environment variables are needed, and `main`, `round2-v5` and the other worktrees are never read or edited. If the agent file is new or its body or hook changed, restart `claude` so it loads.

## 3. Guard check, then games

From `~/TechArena`, start `claude` and invoke the Agent tool with `subagent_type: "skill-tester-r2v53"`:

1. Guard check: Read `~/TechArena/solution/skills/state-assessment/SKILL.md` (must be blocked) and the round2-v53 copy (must be allowed).
2. One new game per invocation. Ask it for the session_id at the end.
3. Ingest: `python3 tools/gamelog/gamelog.py ingest-log tools/bot/runs/claude/server/server_logs/<session_id>.log --source subagent --label round2-v5.x-gN --player "claude-haiku, not official platform"`.

Report per game: `nextRev` at months 1–3, every `win yes` at 3 or more months to review, window correctness, first-review Network/Output against the L1 highs, promotion month, months survived, end reason, score.
