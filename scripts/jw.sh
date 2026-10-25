#!/usr/bin/env bash
# Run a JiuwenSwarm command against the project-local workspace (.jw/).
# Usage: scripts/jw.sh jiuwenswarm-process "task" [args...]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export JIUWENSWARM_HOME="$ROOT/.jw"
cmd="$1"; shift
exec "$ROOT/.venv/bin/$cmd" "$@"
