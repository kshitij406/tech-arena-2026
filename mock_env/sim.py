"""Mock 48-month career simulation.

PRACTICE HARNESS ONLY. This is our stand-in for testing the loop (skill loading, tool calls,
multi-step decisions, logging). It is not a prediction of the real Tech Arena environment.

Randomness is derived from (seed, purpose, month, step), so for a given seed the event
sequence is the same whatever the agent does. State is saved after every call, so a
restarted MCP server resumes the same episode.
"""
from __future__ import annotations

import json
import random
import time
from pathlib import Path
from typing import Any

import yaml

METRICS = ("health", "dignity", "skills", "relationships", "productivity", "wealth")
DEFAULT_CONFIG = Path(__file__).with_name("config.yaml")


def load_config(path: str | Path = DEFAULT_CONFIG) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def clamp(x: float) -> float:
    return max(0.0, min(100.0, x))


def signs(effects: dict) -> str:
    """Effects as a sign-only hint, e.g. '+skills -wealth'. Magnitudes stay hidden."""
    return " ".join(("+" if v > 0 else "-") + k for k, v in effects.items() if v) or "varies"


class CareerSim:
    def __init__(self, cfg: dict, seed: int, run_id: str, log_dir: str | Path):
        self.cfg, self.seed, self.run_id = cfg, seed, run_id
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.log_path = self.log_dir / f"{run_id}.jsonl"
        self.state_path = self.log_dir / f"{run_id}.state.json"
        if self.state_path.exists():
            self.s = json.loads(self.state_path.read_text(encoding="utf-8"))
        else:
            self.s = self._initial_state()
            self._event_roll()  # an event may already be active in month 1
            self._save()

    # ---------- state ----------

    def _initial_state(self) -> dict:
        m = {k: float(self.cfg["start"][k]) for k in METRICS}
        return {
            "month": 1,
            "metrics": m,
            "min": dict(m),
            "actions_left": self.cfg["actions_per_month"],
            "actions_this_month": [],
            "event": None,
            "raise_cooldown_until": 0,
            "penalty": 0.0,
            "zero_hit": [],
            "done": False,
            "step": 0,
            "history": [],  # one compact line per finished month
        }

    def _save(self) -> None:
        self.state_path.write_text(json.dumps(self.s), encoding="utf-8")

    def _rng(self, *parts: Any) -> random.Random:
        return random.Random("-".join(map(str, (self.seed, *parts))))

    def _log(self, tool: str, args: dict, result: dict) -> None:
        rec = {
            "ts": time.time(), "run_id": self.run_id, "seed": self.seed, "step": self.s["step"],
            "month": self.s["month"], "tool": tool, "args": args, "result": result,
            "metrics": {k: round(v, 1) for k, v in self.s["metrics"].items()},
        }
        with self.log_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")

    def _apply(self, effects: dict, scale: float = 1.0, noise_rng: random.Random | None = None) -> dict:
        noise = self.cfg.get("noise", 0)
        changes = {}
        for k, v in effects.items():
            delta = v * scale
            if noise_rng is not None and noise:
                delta += noise_rng.uniform(-noise, noise)
            before = self.s["metrics"][k]
            self.s["metrics"][k] = clamp(before + delta)
            changes[k] = round(self.s["metrics"][k] - before, 1)
        return changes

    def _event_cfg(self) -> dict | None:
        ev = self.s["event"]
        return self.cfg["events"]["types"][ev["type"]] if ev else None

    # ---------- queries ----------

    def available_actions(self) -> dict[str, dict]:
        acts = {k: dict(v) for k, v in self.cfg["actions"].items()}
        ev = self._event_cfg()
        if ev:
            for a in ev.get("blocked_actions", []):
                acts.pop(a, None)
            if not self.s["event"].get("resolved"):
                acts.update({k: dict(v) for k, v in ev.get("extra_actions", {}).items()})
        if self.s["month"] < self.s["raise_cooldown_until"]:
            acts.pop("negotiate_raise", None)
        return acts

    def status(self) -> dict:
        s = self.s
        floor = self.cfg["score"]["floor"]
        out = {
            "month": s["month"],
            "months_total": self.cfg["months"],
            "done": s["done"],
            "metrics": {k: round(v, 1) for k, v in s["metrics"].items()},
            "actions_left_this_month": s["actions_left"],
            "actions_taken_this_month": s["actions_this_month"],
            "low_metrics": [k for k, v in s["metrics"].items() if v < floor],
            "event": None,
        }
        if s["event"]:
            ev = self._event_cfg()
            out["event"] = {"type": s["event"]["type"], "description": ev["description"],
                            "months_left": s["event"]["months_left"]}
        if s["done"]:
            out["final_score"] = self.score()
        return out

    def score(self) -> dict:
        sc = self.cfg["score"]
        w = sc["weights"]
        weighted = sum(self.s["metrics"][k] * w[k] for k in METRICS) / sum(w.values())
        zero = sc["zero_penalty"] * len(self.s["zero_hit"])
        total = weighted - self.s["penalty"] - zero
        return {"score": round(total, 2), "weighted_final": round(weighted, 2),
                "floor_penalty": round(self.s["penalty"], 2), "zero_penalty": zero}

    # ---------- tools ----------

    def tool_get_status(self) -> dict:
        self.s["step"] += 1
        res = self.status()
        self._log("get_status", {}, res)
        self._save()
        return res

    def tool_list_actions(self) -> dict:
        self.s["step"] += 1
        acts = self.available_actions()
        res = {"month": self.s["month"], "actions_left_this_month": self.s["actions_left"],
               "actions": [{"id": k, "description": v["description"], "typical_effects": signs(v.get("effects", {}))}
                           for k, v in acts.items()]}
        self._log("list_actions", {}, res)
        self._save()
        return res

    def tool_take_action(self, action_id: str) -> dict:
        self.s["step"] += 1
        res = self._take_action(action_id)
        self._log("take_action", {"action_id": action_id}, res)
        self._save()
        return res

    def tool_end_month(self) -> dict:
        self.s["step"] += 1
        res = self._end_month()
        self._log("end_month", {}, res)
        self._save()
        return res

    # ---------- mechanics ----------

    def _take_action(self, action_id: str) -> dict:
        s = self.s
        if s["done"]:
            return {"ok": False, "error": "Episode finished. No more actions."}
        if s["actions_left"] <= 0:
            return {"ok": False, "error": "No action points left this month. Call end_month."}
        acts = self.available_actions()
        if action_id not in acts:
            return {"ok": False, "error": f"Action '{action_id}' not available now.", "available": list(acts)}

        rng = self._rng("action", s["month"], len(s["actions_this_month"]))
        ev, ev_cfg = s["event"], self._event_cfg()
        scale = (ev_cfg or {}).get("multipliers", {}).get(action_id, 1.0)
        message = acts[action_id]["description"]

        if action_id == "negotiate_raise":
            nr = self.cfg["negotiate_raise"]
            m = s["metrics"]
            chance = nr["base_chance"] + (m["productivity"] + m["skills"] - 100) * nr["per_point"]
            chance = max(0.05, min(0.9, chance))
            won = rng.random() < chance
            changes = self._apply(nr["success"] if won else nr["failure"])
            s["raise_cooldown_until"] = s["month"] + nr["cooldown_months"]
            message = "Raise granted." if won else "Raise refused."
        else:
            changes = self._apply(acts[action_id].get("effects", {}), scale, rng)

        if ev:
            ev.setdefault("counts", {})
            ev["counts"][action_id] = ev["counts"].get(action_id, 0) + 1
            need = (ev_cfg or {}).get("resolve_after_actions", {})
            if need and all(ev["counts"].get(a, 0) >= n for a, n in need.items()):
                message += f" The {ev['type']} situation is resolved."
                s["event"] = None
            elif action_id in (ev_cfg or {}).get("extra_actions", {}):
                ev["resolved"] = True  # one-shot extra actions (accept_promotion, job_search)

        s["actions_left"] -= 1
        s["actions_this_month"].append(action_id)
        self._track_extremes()
        return {"ok": True, "action": action_id, "message": message, "changes": changes,
                "metrics": {k: round(v, 1) for k, v in s["metrics"].items()},
                "actions_left_this_month": s["actions_left"]}

    def _end_month(self) -> dict:
        s = self.s
        if s["done"]:
            return {"ok": False, "error": "Episode finished.", "final_score": self.score()}
        notes = []
        drift = self._apply(self.cfg["monthly_drift"], noise_rng=self._rng("drift", s["month"]))

        ev, ev_cfg = s["event"], self._event_cfg()
        if ev:
            if ev_cfg.get("monthly"):
                self._apply(ev_cfg["monthly"])
            ev["months_left"] -= 1
            if ev["months_left"] <= 0:
                if ev["type"] == "layoff_rumour":
                    searched = ev.get("counts", {}).get("job_search", 0) > 0
                    if s["metrics"]["productivity"] < ev_cfg["layoff_productivity_threshold"] and not searched:
                        self._apply(ev_cfg["layoff_effects"])
                        notes.append("You were laid off.")
                    else:
                        notes.append("You survived the layoffs.")
                notes.append(f"Event ended: {ev['type']}.")
                s["event"] = None

        self._track_extremes()
        floor = self.cfg["score"]["floor"]
        per = self.cfg["score"]["below_floor_penalty_per_point_month"]
        low = {k: round(v, 1) for k, v in s["metrics"].items() if v < floor}
        s["penalty"] += sum((floor - v) * per for v in low.values())

        s["history"].append(f"m{s['month']}: {','.join(s['actions_this_month']) or 'none'}"
                            + (f" | {' '.join(notes)}" if notes else ""))
        finished = s["month"]
        s["month"] += 1
        s["actions_left"] = self.cfg["actions_per_month"]
        s["actions_this_month"] = []

        res = {"ok": True, "month_finished": finished, "drift": drift, "notes": notes, "low_metrics": low,
               "metrics": {k: round(v, 1) for k, v in s["metrics"].items()}}
        if s["month"] > self.cfg["months"]:
            s["done"] = True
            s["month"] = self.cfg["months"]
            res["done"] = True
            res["final_score"] = self.score()
            return res

        new = self._event_roll()
        res["new_event"] = new
        res["month"] = s["month"]
        return res

    def _event_roll(self) -> dict | None:
        s = self.s
        if s["event"]:
            return None
        ecfg = self.cfg["events"]
        rng = self._rng("event", s["month"])
        if rng.random() >= ecfg["start_chance"]:
            return None
        etype = rng.choice(sorted(ecfg["types"]))
        t = ecfg["types"][etype]
        s["event"] = {"type": etype, "months_left": t["duration"]}
        if t.get("on_start"):
            self._apply(t["on_start"])
            self._track_extremes()
        return {"type": etype, "description": t["description"], "duration_months": t["duration"]}

    def _track_extremes(self) -> None:
        for k, v in self.s["metrics"].items():
            self.s["min"][k] = min(self.s["min"][k], v)
            if v <= 0 and k not in self.s["zero_hit"]:
                self.s["zero_hit"].append(k)
