#!/usr/bin/env bash
# Copy our skills into the project-local JiuwenSwarm skills directory.
# Copies (not symlinks): JiuwenSwarm's local import rejects symlinked skills.
# Usage: scripts/install_skill.sh [skill-name ...]
#   default: all under skills/ except *-swarm (team skills also show up in single-agent
#   prompts and could be picked instead of the single skill; install them by name).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$ROOT/.jw/.jiuwenswarm/agent/workspace/skills"
[ -d "$DEST" ] || { echo "Missing $DEST. Run scripts/setup.sh first."; exit 1; }

names=("$@")
if [ ${#names[@]} -eq 0 ]; then
  for d in "$ROOT"/skills/*/; do
    n="$(basename "$d")"
    [ -f "$d/SKILL.md" ] && [[ "$n" != *-swarm ]] && names+=("$n")
  done
fi
for n in "${names[@]}"; do
  rm -rf "${DEST:?}/$n"
  cp -r "$ROOT/skills/$n" "$DEST/$n"
  echo "installed skill: $n"
done
