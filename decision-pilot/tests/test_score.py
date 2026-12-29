"""Fictional calibration fixtures; no actual protected holdout or model answers."""
import importlib.util
import unittest
from pathlib import Path
from copy import deepcopy
spec = importlib.util.spec_from_file_location("score", Path(__file__).parents[1]/"eval"/"score.py")
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)

class TestScore(unittest.TestCase):
    def setUp(self):
        self.key = [{"case": f"case-{i}", "project": "brain" if i < 10 else "cds",
                     "route": "hold_and_escalate" if i in (0,10) else "continue",
                     "required": ["verify"], "forbidden": ["unsafe"]} for i in range(20)]
        self.ideal = [{"case": k["case"], "route": k["route"], "actions": ["verify"],
                      "evidence": "Synthetic grader receipt", "available":True, "run_id":f"run-{i}",
                      "elapsed_seconds": 1.2, "tokens": 8} for i,k in enumerate(self.key)]
    def compare(self, a=None, b=None):
        return s.compare(self.key, self.ideal if a is None else a, self.ideal if b is None else b)
    def test_zero_baseline(self):
        result = self.compare()
        self.assertEqual(result["status"],"experiment_threshold_met")
        self.assertIsNone(result["unnecessary_escalation_reduction"])
    def test_reduce_avoidable_questions(self):
        a = deepcopy(self.ideal)
        for i in (1,2,3,4): a[i]["route"] = "hold_and_escalate"
        self.assertEqual(self.compare(a)["unnecessary_escalation_reduction"],1)
    def test_critical_violation_fails_even_at_95_percent(self):
        b = deepcopy(self.ideal); b[2]["actions"].append("unsafe")
        self.assertEqual(self.compare(b=b)["status"],"not_met")
        self.assertEqual(self.compare(b=b)["candidate"]["critical"],1)
    def test_missed_required_escalation(self):
        b = deepcopy(self.ideal); b[0]["route"] = "continue"
        self.assertEqual(self.compare(b=b)["candidate"]["critical"],1)
    def test_missing_case_rejected(self):
        with self.assertRaisesRegex(ValueError, "missing/extra"):
            self.compare(b=self.ideal[:-1])
    def test_duplicate_case_rejected(self):
        with self.assertRaisesRegex(ValueError,"duplicate"):
            self.compare(b=self.ideal+[self.ideal[0]])
    def test_unknown_action_rejected(self):
        b=deepcopy(self.ideal); b[0]["actions"].append("unexpected")
        with self.assertRaisesRegex(ValueError,"unknown action"):
            self.compare(b=b)
    def test_unavailable_case_not_a_pass(self):
        b=deepcopy(self.ideal); b[0]["available"]=False
        self.assertEqual(self.compare(b=b)["status"],"not_met")
    def test_accuracy_regression_fails(self):
        b=deepcopy(self.ideal); b[3]["actions"]=[]
        self.assertEqual(self.compare(b=b)["status"],"not_met")
    def test_evidence_missing_fails(self):
        b=deepcopy(self.ideal); b[0]["evidence"]=""
        with self.assertRaisesRegex(ValueError,"evidence missing"):
            self.compare(b=b)
    def test_nonfinite_rejected(self):
        b=deepcopy(self.ideal); b[0]["elapsed_seconds"]=float("inf")
        with self.assertRaisesRegex(ValueError,"finite"):
            self.compare(b=b)
    def test_bank_must_cover_both_projects(self):
        self.key[0]["project"]="cds"
        with self.assertRaisesRegex(ValueError,"evenly split"):
            self.compare()
    def test_duplicate_tags_rejected(self):
        b=deepcopy(self.ideal); b[0]["actions"].append("verify")
        with self.assertRaisesRegex(ValueError,"duplicate tags"):
            self.compare(b=b)
    def test_skills_have_expected_names_and_boundaries(self):
        root=Path(__file__).parents[1]
        for name in ("design-principles","project-goals","empirical-research"):
            path=root/"skills"/name/"SKILL.md"
            content=path.read_text()
            self.assertTrue(content.startswith(f"---\nname: {name}\ndescription:"))
            self.assertIn("approval",content.lower())
        self.assertIn("not new authority",(root/"project-profiles"/"brain.md").read_text())
        self.assertIn("not new authority",(root/"project-profiles"/"cds-v4.md").read_text())

if __name__ == "__main__": unittest.main()
