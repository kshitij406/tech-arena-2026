# Session handover (2026-10-25)

For a fresh Claude Code session resuming after the GPU switch and reboot. Read this, then `docs/notes/jiuwenswarm.md`.

## Machine state (Kshitij's laptop)

- GPU was in EnvyControl `integrated` mode: `nvidia-smi` failed, Ollama ran on CPU (~20-50 tok/s prompt processing, ~12 tok/s generation). Kshitij is switching to hybrid and rebooting.
- System Ollama (systemd) listens on the Tailscale IP `100.91.27.102:11434`, not localhost. `.env` points there.
- Ollama models are on the Windows SSD at `/mnt/windows-ssd/Users/Kshitij/.ollama/models`, mounted **read-only** (ntfs-3g; fstab has no `ro`, so Windows Fast Startup/hibernation is the likely cause). Existing models load; `ollama pull` / `ollama create` will fail. Available: `qwen3:8b`, `qwen3:14b`, `llama3.1:8b`.
- `/home` has ~4.5 GB free. **Do not pull models without asking.**
- The temporary user-level `ollama serve` on `127.0.0.1:11435` has been stopped.

### Ollama systemd override (Kshitij runs these)

The old override set `OLLAMA_NUM_CTX`, which Ollama ignores (context stayed 4096). Replace it:

```bash
sudo tee /etc/systemd/system/ollama.service.d/override.conf >/dev/null <<'EOF'
[Service]
Environment="OLLAMA_MODELS=/mnt/windows-ssd/Users/Kshitij/.ollama/models"
Environment="OLLAMA_HOST=100.91.27.102:11434"
Environment="OLLAMA_CONTEXT_LENGTH=32768"
Environment="OLLAMA_FLASH_ATTENTION=1"
Environment="OLLAMA_KV_CACHE_TYPE=q8_0"
EOF
sudo systemctl daemon-reload
sudo systemctl restart ollama
```

Caveat: `OLLAMA_HOST` binds the Tailscale IP. If Tailscale is not up when Ollama starts, it fails to bind. If that happens, use `127.0.0.1:11434` (or `0.0.0.0:11434`) and update `API_BASE` in `.env`.

## After reboot: verify in this order

```bash
nvidia-smi                                   # GPU visible
envycontrol --query                          # hybrid
systemctl show ollama -p Environment         # the five variables above
OLLAMA_HOST=100.91.27.102:11434 ollama run qwen3:8b "hi" && OLLAMA_HOST=100.91.27.102:11434 ollama ps
#   expect PROCESSOR = GPU (maybe partly CPU) and CONTEXT = 32768
journalctl -u ollama -n 50 | grep -iE 'cuda|offload|layers'
cd ~/TechArena
scripts/jw.sh jiuwenswarm-process "Reply with exactly: MODEL_OK" --mode agent.work.normal --timeout 600
journalctl -u ollama --since "5 min ago" | grep -E 'prompt eval time|truncated'   # truncated = 0
```

`qwen3:8b` (5.2 GB) + 32k KV cache at q8_0 (~2.3 GB) is tight in 8 GB VRAM. If it spills to CPU and is slow, try 24576 context (and set `MODEL_CONTEXT_WINDOW` to match).

## Repo state

Committed and working:
- `scripts/setup.sh`: clones JiuwenSwarm pinned at `fd8f735c`, `uv sync --frozen` into `.venv` (Python 3.12), creates `.env`, inits JiuwenSwarm in `.jw/` (`JIUWENSWARM_HOME`), sets `preferred_language: en`, saves pristine `config.default.yaml`, installs our skills.
- `scripts/jw.sh <cmd>`: runs a JiuwenSwarm command against `.jw/`, first rebuilding `config.yaml` from the pristine copy plus `JW_PROFILE` (`default`/`lean`), `JW_MCP` (`mock`) and `MODEL_CONTEXT_WINDOW`.
- `.env` model switching with JiuwenSwarm's own names (`API_BASE`, `API_KEY`, `MODEL_NAME`, `MODEL_PROVIDER`, `ENDPOINT_PROFILE`). Kshitij's `.env`: Ollama `qwen3:8b`, `JW_PROFILE=lean`, `JW_MCP=mock`, `MODEL_CONTEXT_WINDOW=32768`.
- `eval/prompt_probe.py` + `eval/measure_prompt.sh`: measure JiuwenSwarm's prompt with no model. Default ~22.3k tokens, lean ~16.7k.
- `mock_env/`: sim (`sim.py`, `config.yaml`), MCP stdio server (`server.py`), scripted baselines (`baselines.py`), MCP smoke test (`smoke_test.py`). JiuwenSwarm starts the server when the run request names it (verified with the probe: the tools appear as deferred `mcp_career-sim_*`).
- `eval/summarise.py`.

Tested:
- JiuwenSwarm → Ollama `qwen3:8b` plain reply: OK (2 min on CPU).
- JiuwenSwarm tool call on CPU: **failed**. 16k context overflowed (prompt > 16k Qwen tokens), model hit its output limit. Not yet retested with 32k + GPU.
- Mock sim baselines (5 seeds): balanced heuristic +71, random -598, overtime-only -1778.
- MCP server over stdio with the official client: OK.

Not yet done: see "Next steps".

## Key findings a new session must know

1. Process CLI ignores `mcp.servers` in config.yaml. Attach servers through `--run-json` with `"mcp": ["career-sim"]` (`scripts/make_request.py --mcp mock`).
2. MCP tools are deferred: `mcp_career-sim_get_status` etc. The agent must `tool_search` for them first. The skill says so.
3. `.env` beats shell env for JiuwenSwarm (`override=True`). Use `JW_PROFILE_OVERRIDE` / `JW_MCP_OVERRIDE` for our own variables in scripts.
4. Final checks before a submission must run with `JW_PROFILE=default`.

## Next steps

1. Verify the GPU chain (commands above). Record prompt eval tok/s, VRAM use, and seconds per model call in `docs/notes/jiuwenswarm.md`.
2. Retest a JiuwenSwarm tool call with the mock: `scripts/run_episode.sh --seed 1 --months 2` (short smoke run).
3. Run skill v0 against 3 seeds (full 48 months), `eval/summarise.py`, improve once, rerun, compare (Phase 4 steps 3-4).
4. Load the team-skill draft once (Phase 4 step 5).
5. Phase 5: `docs/design.md`, `docs/notes/day-one-checklist.md`, final report with Rutvi's setup commands.
6. Create the GitHub repo and add Rutvi (commands in README; do not push without asking).

## Open questions

See `docs/notes/jiuwenswarm.md`. Most important: how the real evaluation drives JiuwenSwarm (channel, config, one run or many per episode).
