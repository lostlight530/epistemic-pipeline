"""Negative lexical examples remain evidence; active profile violations remain errors."""
import json
import tempfile
import unittest
from pathlib import Path
from datetime import date
from core.maintenance_cadence import PROFILE, build_report

class NegativeControlEvidence(unittest.TestCase):
    def test_negative_control_scope_and_active_violation(self):
        prefix = PROFILE.split("/", 1)[0] + "/"
        marker = "Actual separate lexical control\n| Constructed input | Observed match |\n"
        cases = [
            ("maintenance/2026-12-05-document-code-reconciliation.md", marker + prefix+"fixture@1", 0, 1),
            ("maintenance/2026-12-05-document-code-reconciliation.md", prefix+"fixture@1", 1, 0),
            ("core/active.py", marker + prefix+"fixture@1", 1, 0),
            ("maintenance/2026-12-05-document-code-reconciliation.md", marker+prefix+"fixture@1 "+prefix+"active@9", 1, 1),
        ]
        for pathname, text, errors, evidence in cases:
            with self.subTest(pathname=pathname, text=text), tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp); target=root/pathname
                target.parent.mkdir(parents=True,exist_ok=True);target.write_text(text,encoding="utf-8")
                config={"project_profile_prefix":prefix,"canonical_paths":[],"scan_paths":[pathname],"forbidden_governance_paths":[],"history_patterns":[],"cadences":{"daily":{"calibration_max_age_days":0}}}
                cfg=root/"scan.json";cfg.write_text(json.dumps(config),encoding="utf-8")
                report=build_report(root=root,config_path=cfg,cadence="daily",as_of=date(2026,12,8))
                self.assertEqual(sum(f["kind"]=="decorative-project-version" for f in report["findings"]),errors)
                self.assertEqual(sum(f["kind"]=="negative-control-profile-reference" for f in report["findings"]),evidence)

if __name__=="__main__":
    unittest.main()
