"""Unit tests for solution/skills/quarterly-plan/script/plan_quarter.py (dev only).

    python3 tools/tests/test_plan_quarter.py
"""

import ast
import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True  # keep solution/ free of __pycache__
SCRIPT = Path(__file__).resolve().parents[2] / "solution/skills/quarterly-plan/script/plan_quarter.py"
spec = importlib.util.spec_from_file_location("plan_quarter", SCRIPT)
pq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pq)


def run(**kw):
    """Plan for the given keys; returns the output as a dict."""
    base = {"M": 9, "L": 1, "H": 8, "D": 8, "S": 5, "N": 3, "O": 3}
    base.update(kw)
    line = pq.plan(pq.parse([f"{k}={v}" for k, v in base.items()]))
    head, why = line.split(" WHY=")
    why = why.split(" IGNORED=")[0]
    out = dict(part.split("=", 1) for part in head.split())
    out["WHY"] = why
    out["E"] = out["ENERGY"].split(",") if out["ENERGY"] != "-" else []
    return out


def cost(codes):
    return sum(pq.COST[c] for c in codes)


class Calendar(unittest.TestCase):
    def test_first_quarter_is_deadline_before_any_grade(self):
        r = run(M=3, q1="")
        self.assertEqual((r["nextRev"], r["DEADLINE"]), ("M6", "yes"))
        self.assertEqual(r["TOPUP"], "Network,Output")

    def test_build_quarter_after_grade(self):
        r = run(M=6, G="B", GM=6)
        self.assertEqual((r["nextRev"], r["DEADLINE"]), ("M12", "no"))

    def test_deadline_is_three_months_or_less(self):
        self.assertEqual(run(M=9, G="B", GM=6)["DEADLINE"], "yes")
        self.assertEqual(run(M=9, G="B", GM=5)["DEADLINE"], "yes")
        self.assertEqual(run(M=6, G="B", GM=5)["DEADLINE"], "no")

    def test_overdue_review_counts_as_deadline(self):
        self.assertEqual(run(M=15, G="B", GM=6)["DEADLINE"], "yes")


class Mode(unittest.TestCase):
    def test_grade_never_triggers_rec(self):
        for g in "CD":
            self.assertFalse(run(M=9, G=g, GM=6)["MODE"].startswith("REC"), g)
            self.assertFalse(run(M=12, G=g, GM=12)["MODE"].startswith("REC"), g)

    def test_perf_money_rel_warnings_never_trigger_rec(self):
        self.assertEqual(run(M=12, G="B", GM=12, warn="perf,money,rel")["MODE"], "BAL")

    def test_low_health_and_dignity(self):
        self.assertEqual(run(H=4)["MODE"], "REC(H4)")
        self.assertEqual(run(D=3)["MODE"], "REC(D3)")

    def test_falling_two_quarter_ends_in_a_row(self):
        self.assertEqual(run(H=7, q1="H8,D8", q2="H9,D8")["MODE"], "REC(H-)")
        self.assertEqual(run(D=6, q1="H8,D7", q2="H8,D8")["MODE"], "REC(D-)")
        self.assertNotEqual(run(H=7, q1="H8,D8", q2="H8,D8")["MODE"], "REC(H-)")

    def test_risk_rec(self):
        self.assertEqual(run(sig="high")["MODE"], "REC(risk)")
        self.assertEqual(run(sig="crit")["MODE"], "REC(risk)")
        self.assertEqual(run(sig="low")["MODE"], "PUSH")  # deadline quarter, all clear
        self.assertEqual(run(warn="risk")["MODE"], "REC(warn-risk)")
        self.assertEqual(run(warn="health")["MODE"], "REC(warn-health)")

    def test_caution_window_two_quarter_ends(self):
        self.assertEqual(run(M=15, inc=14, B=1, G="B", GM=12)["MODE"], "REC(risk)")
        self.assertEqual(run(M=18, inc=14, B=1, G="B", GM=18)["MODE"], "REC(risk)")
        self.assertEqual(run(M=21, inc=14, B=1, G="B", GM=18)["MODE"], "BAL")
        self.assertEqual(run(M=21, inc=15, B=1, G="B", GM=18)["MODE"], "BAL")
        self.assertEqual(run(M=18, inc=15, B=1, G="B", GM=18)["MODE"], "REC(risk)")

    def test_push_needs_deadline_wellbeing_and_no_incident(self):
        self.assertEqual(run(H=7, D=7)["MODE"], "PUSH")
        self.assertEqual(run(H=6)["MODE"], "BAL")
        self.assertEqual(run(B=1, inc=3)["MODE"], "BAL")
        self.assertEqual(run(M=12, G="B", GM=12)["MODE"], "BAL")
        self.assertEqual(run(H=8, q1="H9,D8")["MODE"], "BAL")

    def test_mode_slot_is_only_rec_bal_push(self):
        for kw in ({}, {"G": "C", "GM": 6}, {"G": "D", "GM": 6}, {"H": 3}, {"sig": "crit"}):
            self.assertRegex(run(**kw)["MODE"], r"^(REC\(.+\)|BAL|PUSH)$")


class Energy(unittest.TestCase):
    def test_always_spends_the_budget(self):
        cases = [{}, {"H": 3}, {"sig": "high", "L": 2}, {"M": 12, "G": "B", "GM": 12},
                 {"lim": "S5,N3,O3"}, {"H": 10, "D": 10, "lim": "S5,N3,O3", "M": 12, "G": "B", "GM": 12},
                 {"M": 48, "G": "B", "GM": 48, "R": 2}, {"E": 2}, {"E": 1, "sig": "high"}]
        for kw in cases:
            r = run(**kw)
            self.assertEqual(cost(r["E"]), int(kw.get("E", 3)), kw)

    def test_deadline_tops_up_both_below_limit(self):
        r = run(M=9, G="B", GM=6, q1="H8,D8,S5,N2,O2,L1")
        self.assertEqual(r["E"][:2], ["NM", "PR"])
        self.assertEqual(r["TOPUP"], "Network,Output")

    def test_deadline_skips_stat_at_its_limit(self):
        r = run(M=9, G="B", GM=6, lim="N3")
        self.assertEqual(r["TOPUP"], "Output")
        self.assertEqual(r["E"][0], "PR")
        self.assertNotIn("NM", r["E"][:1])

    def test_deadline_stat_below_limit_after_a_loss_is_topped_up(self):
        r = run(M=9, G="B", GM=6, N=2, lim="N3,O3")
        self.assertEqual(r["TOPUP"], "Network")

    def test_deadline_both_capped_goes_to_wellbeing(self):
        r = run(M=9, G="B", GM=6, H=7, D=9, lim="N3,O3")
        self.assertEqual(r["TOPUP"], "")
        self.assertEqual(r["E"][0], "HR")
        self.assertTrue(all(c in ("HR", "MR") for c in r["E"]))

    def test_limits_from_another_level_are_ignored(self):
        r = run(M=27, L=2, G="B", GM=24, lim="N3,O3", limL=1)
        self.assertEqual(r["TOPUP"], "Network,Output")

    def test_after_c_leftover_goes_to_output(self):
        r = run(M=9, G="C", GM=6)
        self.assertEqual(r["E"], ["NM", "PR", "PR"])

    def test_after_d_build_quarter_is_survival_critical(self):
        r = run(M=12, G="D", GM=12)
        self.assertEqual(r["DEADLINE"], "no")
        self.assertEqual(r["TOPUP"], "Network,Output")
        self.assertNotIn("SL", r["E"])
        self.assertIn("after D", r["WHY"])

    def test_deadline_with_risk_defuses_only_with_two_points_left(self):
        r = run(M=9, G="B", GM=6, R=2, L=2, lim="N3")
        self.assertEqual(r["E"], ["PR", "DF"])
        r = run(M=9, G="B", GM=6, R=2, L=2)
        self.assertNotIn("DF", r["E"])

    def test_health_rec_recovers_first(self):
        r = run(H=3, D=8, M=12, G="B", GM=12)
        self.assertEqual(r["E"][:2], ["HR", "HR"])
        r = run(H=3, D=8, M=12, G="B", GM=12, hg=2)
        self.assertEqual(r["E"][0], "HR")
        self.assertEqual(r["E"].count("HR"), 2)

    def test_dignity_falling_buys_mental_recovery(self):
        r = run(D=6, q1="H8,D7", q2="H8,D8", M=12, G="B", GM=12)
        self.assertEqual(r["E"][0], "MR")

    def test_risk_defuse(self):
        r = run(M=12, G="B", GM=12, sig="high", L=2, H=9)
        self.assertEqual(r["E"], ["DF", "NM"])
        r = run(M=12, G="B", GM=12, sig="high", L=2, H=6)
        self.assertEqual(r["E"], ["DF", "HR"])

    def test_risk_total_alone_defuses_but_never_lays_low(self):
        r = run(M=12, G="B", GM=12, R=2, L=2, H=9, N=8)
        self.assertEqual(r["MODE"], "BAL")
        self.assertIn("DF", r["E"])
        self.assertEqual(r["MAIN"], "KeyProject")

    def test_just_promoted_rebuilds(self):
        r = run(M=12, L=2, G="A", GM=12, H=7, q1="H8,D8,S5,N3,O3,L1")
        self.assertEqual(r["E"], ["PR", "NM", "HR"])

    def test_growth_default_in_build_quarter(self):
        r = run(M=12, G="B", GM=12, H=8, q1="H8,D8")
        self.assertEqual(r["E"], ["SL", "HR"])

    def test_no_skill_learning_in_opening_quarters(self):
        r = run(M=6, G="B", GM=6, H=9, q1="H8,D8")
        self.assertNotIn("SL", r["E"])

    def test_growth_default_blocked(self):
        for kw in ({"H": 5}, {"q1": "H9,D8"}, {"warn": "perf"}, {"lim": "S5"}):
            r = run(M=12, G="B", GM=12, **kw)
            self.assertNotIn("SL", r["E"], kw)

    def test_capped_growth_spends_on_wellbeing(self):
        r = run(M=12, G="B", GM=12, H=7, D=8, lim="S5,N3,O3", lastE="NM")
        self.assertTrue(all(c in ("HR", "MR") for c in r["E"]), r)
        self.assertIn("capped", r["WHY"])

    def test_capped_and_full_wellbeing_falls_back_to_network(self):
        r = run(M=12, G="B", GM=12, H=10, D=10, lim="S5,N3,O3")
        self.assertEqual(r["E"], ["NM", "NM", "NM"])

    def test_steady_default_order(self):
        r = run(M=12, G="B", GM=12, H=7, D=7, q1="H8,D7")  # H fell: growth gate fails
        self.assertEqual(r["E"][:2], ["HR", "MR"])

    def test_network_rule_two_quarters(self):
        r = run(M=12, G="B", GM=12, H=8, q1="H8,D8", lastE="SL,HR")
        self.assertIn("NM", r["E"])
        r = run(M=12, G="B", GM=12, H=8, q1="H8,D8", lastE="NM,PR,HR")
        self.assertEqual(r["E"], ["SL", "HR"])

    def test_final_quarter(self):
        r = run(M=48, L=3, G="B", GM=48, R=1)
        self.assertEqual(r["E"][0], "DF")
        self.assertEqual(r["MAIN"], "LayLow")
        r = run(M=48, L=3, G="B", GM=48, R=0)
        self.assertNotIn("DF", r["E"])
        self.assertEqual(r["MAIN"], "Repair")

    def test_smaller_budget(self):
        r = run(M=9, G="B", GM=6, E=2)
        self.assertEqual(r["E"], ["NM", "PR"])


class Main(unittest.TestCase):
    def test_low_health_lays_low(self):
        """Health as observed before the Energy phase (a variant judged after recovery lost in exp_s5b)."""
        self.assertEqual(run(H=4)["MAIN"], "LayLow")
        self.assertEqual(run(H=3, hg=2, M=3, q1="")["MAIN"], "LayLow")

    def test_key_project_before_first_promotion_even_at_risk(self):
        self.assertEqual(run(sig="crit", L=1)["MAIN"], "KeyProject")

    def test_risk_lays_low_after_promotion(self):
        self.assertEqual(run(sig="high", L=2)["MAIN"], "LayLow")
        self.assertEqual(run(M=18, inc=14, B=1, L=2, G="B", GM=18)["MAIN"], "LayLow")

    def test_repair_on_low_network_or_dignity(self):
        self.assertEqual(run(M=12, G="B", GM=12, L=2, N=4)["MAIN"], "Repair")
        self.assertEqual(run(M=12, G="B", GM=12, L=2, D=4)["MAIN"], "Repair")

    def test_weak_grade_deadline_keeps_key_project(self):
        self.assertEqual(run(M=9, G="C", GM=6, L=2, N=4)["MAIN"], "KeyProject")

    def test_default_key_project(self):
        self.assertEqual(run(M=12, G="B", GM=12, L=2, N=8)["MAIN"], "KeyProject")


class Interface(unittest.TestCase):
    def cli(self, *args):
        p = subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, timeout=10)
        return p.returncode, p.stdout.strip()

    def test_cli_ok_one_line(self):
        code, out = self.cli("M=3", "H=8", "D=9", "S=5", "N=3", "O=2")
        self.assertEqual(code, 0)
        self.assertEqual(len(out.splitlines()), 1)
        self.assertTrue(out.startswith("MODE="))
        self.assertLess(len(out.split()), 25)

    def test_cli_errors(self):
        for args in ((), ("M=3",), ("M=x", "H=1", "D=1", "S=1", "N=1", "O=1"), ("M3",),
                     ("M=3", "H=8", "D=9", "S=5", "N=3", "O=2", "sig=angry"), ("M=3", "H=x", "D=9", "S=5", "N=3",
                                                                            "O=2")):
            code, out = self.cli(*args)
            self.assertEqual(code, 2, args)
            self.assertTrue(out.startswith("ERROR="), args)

    def test_absent_and_unreadable_optional_values(self):
        """lim=none ended planner use in a Haiku game; optional keys never cause an error."""
        for v in ("none", "-", "n/a", ""):
            self.assertEqual(run(lim=v, GM=v, inc=v, q1=v, lastE=v, warn=v)["E"], run()["E"], v)
        line = pq.plan(pq.parse("M=9 H=8 D=8 S=5 N=3 O=3 GM=six lim=Nx,O3 G=Z".split()))
        self.assertIn("IGNORED=G,GM", line)
        self.assertIn("TOPUP=Network", line)
        self.assertEqual(pq.stats("Nx,O3"), {"O": 3})

    def test_safe_code(self):
        """Standard library sys only; no file, network, subprocess, environment or dynamic code."""
        tree = ast.parse(SCRIPT.read_text())
        imports = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        imports |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        self.assertEqual(imports, {"sys"})
        banned = {"open", "eval", "exec", "compile", "__import__", "input", "globals", "getattr", "setattr"}
        names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
        self.assertFalse(names & banned)
        attrs = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
                 and n.value.id == "sys"}
        self.assertLessEqual(attrs, {"argv", "exit"})


if __name__ == "__main__":
    unittest.main(verbosity=1)
