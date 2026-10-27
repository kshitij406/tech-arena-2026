# Running 2 free Haiku games for round2-v53 (Linux, dev MCP server)

This branch's worktree is Windows-only for editing; the dev career-emulator
MCP server (`.mcp.json`) only runs where it was set up (Linux). Run these on
that box, in a shell that then launches `claude` directly (the guard hook
reads the env vars below once, from that shell, on every tool call).

## 1. Fetch and add the worktree

```bash
cd ~/TechArena
git fetch origin round2-v53
git worktree add ~/TechArena-wt/round2-v53 round2-v53
```

## 2. Point skill-tester at this worktree's Skills only

Does not touch `main`, `bb42736`/v5.2, or the `round2-v5` worktree:

```bash
export SKILL_TESTER_AGENT=skill-tester-r2v53
export SKILL_TESTER_SKILLS=~/TechArena-wt/round2-v53/solution/skills
```

(`skill-tester-r2v53` is a distinct name from the earlier `skill-tester-r2v5`
run against `round2-v5`, so the two don't collide if both are kept around.)

## 3. Launch Claude Code from the main checkout

```bash
cd ~/TechArena
claude
```

The guard hook (`tools/hooks/skill_tester_guard.py`) picks up
`SKILL_TESTER_AGENT`/`SKILL_TESTER_SKILLS` from this shell's environment, so
they must be exported in the same shell before `claude` starts.

## 4. Run two games

In that session, invoke the `skill-tester` subagent (Agent tool,
`subagent_type: "skill-tester"`) twice, one new game each. The agent's own
file still names the old default Skills path; tell it explicitly in the
prompt to load from `~/TechArena-wt/round2-v53/solution/skills/` instead —
the hook denies `Read` anywhere else once the env vars above are set.

Report per game: `nextRev` at months 1-3, window field correctness (x/16
window months, plus any false "yes"), first-review Network/Output vs L1
highs, promotion month, months survived, end reason.
