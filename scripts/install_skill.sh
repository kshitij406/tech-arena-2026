#!/usr/bin/env bash
# Copy our skills into the project-local JiuwenSwarm skills directory.
# Copies (not symlinks): JiuwenSwarm's local import rejects symlinked skills.
# Usage: scripts/install_skill.sh [skill-name ...]   (default: all under skills/)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$ROOT/.jw/.jiuwenswarm/agent/workspace/skills"
[ -d "$DEST" ] || { echo "Missing $DEST. Run scripts/setup.sh first."; exit 1; }

names=("$@")
if [ ${#names[@]} -eq 0 ]; then
  for d in "$ROOT"/skills/*/; do [ -f "$d/SKILL.md" ] && names+=("$(basename "$d")"); done
fi
for n in "${names[@]}"; do
  rm -rf "${DEST:?}/$n"
  cp -r "$ROOT/skills/$n" "$DEST/$n"
  echo "installed skill: $n"
done
