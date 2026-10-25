#!/usr/bin/env bash
# One-command setup on a fresh Linux/macOS machine. Safe to re-run.
# Needs: git, uv (https://docs.astral.sh/uv/). Ollama is optional (local model).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# JiuwenSwarm is cloned (gitignored) and pinned by commit, not a submodule:
# simpler for two people, and the pin lives in one visible place.
JW_REPO="https://github.com/openJiuwen-ai/jiuwenswarm"
JW_COMMIT="fd8f735c9fcb9b08657632fece07858be6ca4dc1"  # develop, 2026-10-24
PYTHON_VERSION="3.12"

command -v git >/dev/null || { echo "git not found"; exit 1; }
command -v uv  >/dev/null || { echo "uv not found: curl -LsSf https://astral.sh/uv/install.sh | sh"; exit 1; }

if [ ! -d vendor/jiuwenswarm/.git ]; then
  echo "==> Cloning JiuwenSwarm @ ${JW_COMMIT:0:10}"
  mkdir -p vendor/jiuwenswarm
  git -C vendor/jiuwenswarm init -q
  git -C vendor/jiuwenswarm remote add origin "$JW_REPO"
fi
git -C vendor/jiuwenswarm fetch -q --depth 1 origin "$JW_COMMIT"
git -C vendor/jiuwenswarm checkout -q "$JW_COMMIT"

echo "==> Installing JiuwenSwarm from its uv.lock into .venv (Python $PYTHON_VERSION)"
( cd vendor/jiuwenswarm && UV_PROJECT_ENVIRONMENT="$ROOT/.venv" uv sync --frozen --python "$PYTHON_VERSION" )

echo "==> Installing project dependencies"
uv pip install --python .venv/bin/python -r requirements.txt

[ -f .env ] || { cp .env.example .env; echo "==> Created .env from .env.example (edit it)"; }

# Keep JiuwenSwarm's state in the project, not in ~/.jiuwenswarm.
export JIUWENSWARM_HOME="$ROOT/.jw"
CFG="$JIUWENSWARM_HOME/.jiuwenswarm/config"
if [ ! -f "$CFG/config.yaml" ]; then
  echo "==> Initialising JiuwenSwarm workspace in .jw/"
  mkdir -p "$JIUWENSWARM_HOME"
  .venv/bin/jiuwenswarm-init < /dev/null
  # Non-interactive init defaults to zh; interactive init would ask.
  sed -i.bak 's/^preferred_language: zh$/preferred_language: en/' "$CFG/config.yaml" && rm -f "$CFG/config.yaml.bak"
fi
# Pristine copy; scripts/jw.sh rebuilds config.yaml from it per JW_PROFILE.
[ -f "$CFG/config.default.yaml" ] || cp "$CFG/config.yaml" "$CFG/config.default.yaml"
# JiuwenSwarm loads <config>/.env; point it at the project .env.
ln -sf "$ROOT/.env" "$CFG/.env"

bash scripts/install_skill.sh

echo "==> Done. Smoke test: scripts/jw.sh jiuwenswarm-process \"Reply with exactly: MODEL_OK\" --timeout 600"
