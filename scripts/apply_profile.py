"""Write JiuwenSwarm's config.yaml from the pristine init config plus overlays.

Usage: apply_profile.py <config_dir> <repo_root> <profile> [mcp]
  profile: default -> no profile overlay; else config/profiles/<profile>.yaml
  mcp:     optional; config/mcp/<mcp>.yaml (attaches MCP servers)
Env MODEL_CONTEXT_WINDOW (int, optional) sets models.defaults[0].model_config_obj.context_window,
which JiuwenSwarm otherwise assumes is 256K (it drives context compression).
With profile=default, no mcp and no MODEL_CONTEXT_WINDOW, config.yaml is an exact copy of config.default.yaml.
Overlays are deep-merged in that order. "{{ROOT}}" in an overlay becomes the repo root.
"""
import os
import shutil
import sys
from pathlib import Path

from ruamel.yaml import YAML


def merge(base, overlay):
    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            merge(base[key], value)
        else:
            base[key] = value


def main(config_dir: str, root: str, profile: str, mcp: str = "") -> None:
    cfg, repo = Path(config_dir), Path(root)
    pristine, target = cfg / "config.default.yaml", cfg / "config.yaml"
    overlays = []
    if profile != "default":
        overlays.append(repo / "config" / "profiles" / f"{profile}.yaml")
    if mcp:
        overlays.append(repo / "config" / "mcp" / f"{mcp}.yaml")
    ctx = os.environ.get("MODEL_CONTEXT_WINDOW", "").strip()
    if not overlays and not ctx:
        shutil.copyfile(pristine, target)
        return
    yaml = YAML()
    yaml.preserve_quotes = True
    data = yaml.load(pristine.read_text(encoding="utf-8"))
    for path in overlays:
        if not path.exists():
            sys.exit(f"overlay not found: {path} (check JW_PROFILE / JW_MCP in .env)")
        merge(data, yaml.load(path.read_text(encoding="utf-8").replace("{{ROOT}}", str(repo))) or {})
    if ctx:
        entry = data["models"]["defaults"][0]
        if entry.get("model_config_obj") is None:
            entry["model_config_obj"] = {}
        entry["model_config_obj"]["context_window"] = int(ctx)
    with target.open("w", encoding="utf-8") as f:
        yaml.dump(data, f)


if __name__ == "__main__":
    main(*sys.argv[1:5])
