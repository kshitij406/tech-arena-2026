#!/usr/bin/env bash
# Commit below the rolling checkpoint commit, so history stays: real commits, then one checkpoint.
#   tools/commit.sh "message" path...
set -euo pipefail
cd "$(dirname "$0")/.."
msg="$1"; shift
if [[ "$(git log -1 --format=%s)" == Checkpoint:* ]]; then git reset -q --mixed HEAD~1; fi
git add -- "$@"
git commit -q -m "$msg" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" -- "$@"
python3 tools/bot/checkpoint.py      # recreates the checkpoint commit on top and pushes
