#!/usr/bin/env python3
"""Repository-local scan regression: symbolic links must not escape the root."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.maintenance_cadence import PROFILE, build_report


class TestMaintenanceScanScope(unittest.TestCase):
    def test_configuration_receipt_hashes_the_single_parsed_byte_snapshot(self):
        root = Path(__file__).resolve().parents[1]
        config_path = root / "maintenance" / "cadence.yaml"
        raw = (
            b'{\r\n  "cadences": {"daily": {"purpose": "exact byte fixture"}}\r\n}\r\n'
        )
        with patch.object(Path, "read_bytes", autospec=True, return_value=raw) as read:
            report = build_report(
                root=root, config_path=config_path, cadence="daily", as_of=date(2026, 12, 7)
            )
        read.assert_called_once_with(config_path.resolve())
        self.assertEqual(report["purpose"], "exact byte fixture")
        self.assertEqual(report["configuration"], "maintenance/cadence.yaml")
        self.assertEqual(
            report["configuration_file_sha256"], "sha256:" + hashlib.sha256(raw).hexdigest()
        )

    def _setup(self, home: Path) -> tuple[Path, Path, str]:
        root = home / "repo"
        (root / "maintenance").mkdir(parents=True)
        prefix = PROFILE.split("/", 1)[0] + "/"
        config = {
            "project_profile_prefix": prefix,
            "canonical_paths": [],
            "scan_paths": ["maintenance"],
            "forbidden_governance_paths": [],
            "history_patterns": [],
            "cadences": {"daily": {"calibration_max_age_days": 0}},
        }
        config_path = root / "scan.json"
        config_path.write_text(json.dumps(config), encoding="utf-8")
        return root, config_path, prefix

    def _link(self, path: Path, target: Path) -> None:
        try:
            path.symlink_to(target)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"symbolic links unavailable: {exc}")

    def test_external_symlink_is_reported_without_scanning_target(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            root, config, prefix = self._setup(home)
            outside = home / "external.md"
            outside.write_text(prefix + "test-profile@2", encoding="utf-8")
            self._link(root / "maintenance" / "outside-link.md", outside)

            report = build_report(
                root=root, config_path=config, cadence="daily", as_of=date(2026, 10, 10)
            )
            kinds = [item["kind"] for item in report["findings"]]
            self.assertIn("maintenance-scan-file-outside-repository", kinds)
            self.assertNotIn("decorative-project-version", kinds)
            self.assertEqual(report["checks"]["decorative_project_versions"], [])

    def test_internal_symlink_is_still_scanned(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            root, config, prefix = self._setup(home)
            inside = root / "inside.md"
            inside.write_text(prefix + "test-profile@2", encoding="utf-8")
            self._link(root / "maintenance" / "inside-link.md", inside)

            report = build_report(
                root=root, config_path=config, cadence="daily", as_of=date(2026, 10, 10)
            )
            kinds = [item["kind"] for item in report["findings"]]
            self.assertNotIn("maintenance-scan-file-outside-repository", kinds)
            self.assertIn("decorative-project-version", kinds)


    def _enable_weekly_history_inventory(self, config_path: Path) -> None:
        config = json.loads(config_path.read_text(encoding="utf-8"))
        config["history_patterns"] = ["maintenance/*_DAY_CONSOLIDATION.md"]
        config["cadences"]["weekly"] = {
            "calibration_max_age_days": 0,
            "baseline_hashes": False,
            "history_inventory": True,
        }
        config_path.write_text(json.dumps(config), encoding="utf-8")

    def test_external_history_link_finding_is_repository_relative(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            root, config, _ = self._setup(home)
            self._enable_weekly_history_inventory(config)
            outside = home / "outside.md"
            outside.write_text("historical evidence", encoding="utf-8")
            relative = "maintenance/FOUR_DAY_CONSOLIDATION.md"
            self._link(root / relative, outside)

            report = build_report(
                root=root, config_path=config, cadence="weekly", as_of=date(2026, 10, 11)
            )
            matched = [
                f for f in report["findings"]
                if f["kind"] == "maintenance-history-match-outside-repository"
            ]
            self.assertEqual(len(matched), 1)
            self.assertEqual(matched[0]["path"], relative)
            self.assertEqual(report["history_snapshots"], [])
            self.assertNotIn(str(root), json.dumps(report))

    def test_internal_history_file_remains_in_inventory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            root, config, _ = self._setup(home)
            self._enable_weekly_history_inventory(config)
            relative = "maintenance/FOUR_DAY_CONSOLIDATION.md"
            (root / relative).write_text("historical evidence", encoding="utf-8")

            report = build_report(
                root=root, config_path=config, cadence="weekly", as_of=date(2026, 10, 11)
            )
            self.assertEqual(report["history_snapshots"], [relative])
            self.assertNotIn(
                "maintenance-history-match-outside-repository",
                [f["kind"] for f in report["findings"]],
            )



    def _configure_optional_smoke_workflow(self, config_path: Path) -> None:
        config = json.loads(config_path.read_text(encoding="utf-8"))
        config["forbidden_governance_paths"] = [".github/workflows"]
        config["allowed_governance_paths"] = [".github/workflows/tool-cli-agent-smoke.yml"]
        config_path.write_text(json.dumps(config), encoding="utf-8")

    def test_optional_smoke_workflow_is_allowlisted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root, config, _ = self._setup(Path(tmp))
            self._configure_optional_smoke_workflow(config)
            folder = root / ".github" / "workflows"
            folder.mkdir(parents=True)
            (folder / "tool-cli-agent-smoke.yml").write_text("name: optional smoke", encoding="utf-8")
            report = build_report(root=root, config_path=config, cadence="daily", as_of=date(2026, 10, 21))
            self.assertEqual(report["checks"]["forbidden_governance_paths_present"], [])
            self.assertNotIn(
                "forbidden-governance-path-present",
                [finding["kind"] for finding in report["findings"]],
            )

    def test_unapproved_workflow_is_still_forbidden(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root, config, _ = self._setup(Path(tmp))
            self._configure_optional_smoke_workflow(config)
            folder = root / ".github" / "workflows"
            folder.mkdir(parents=True)
            (folder / "tool-cli-agent-smoke.yml").write_text("name: optional smoke", encoding="utf-8")
            (folder / "unexpected.yml").write_text("name: unapproved", encoding="utf-8")
            report = build_report(root=root, config_path=config, cadence="daily", as_of=date(2026, 10, 21))
            self.assertEqual(
                report["checks"]["forbidden_governance_paths_present"],
                [".github/workflows/unexpected.yml"],
            )

    def test_allowlisted_symlink_cannot_escape_repository(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            root, config, _ = self._setup(home)
            self._configure_optional_smoke_workflow(config)
            folder = root / ".github" / "workflows"
            folder.mkdir(parents=True)
            outside = home / "foreign.yml"
            outside.write_text("name: foreign", encoding="utf-8")
            self._link(folder / "tool-cli-agent-smoke.yml", outside)
            report = build_report(root=root, config_path=config, cadence="daily", as_of=date(2026, 10, 21))
            self.assertIn(
                ".github/workflows/tool-cli-agent-smoke.yml",
                report["checks"]["forbidden_governance_paths_present"],
            )


class TestOptionalSmokeTriggerScope(unittest.TestCase):
    """Check representative paths against this workflow's literal / recursive filters.

    This is a routing regression, not a GitHub Actions matcher implementation,
    a file inventory limit, or a claim that a future extension is scientifically valid.
    """

    def _matches(self, path: str) -> bool:
        from fnmatch import fnmatchcase
        import yaml

        workflow_path = Path(__file__).resolve().parents[1] / ".github/workflows/tool-cli-agent-smoke.yml"
        workflow = yaml.load(workflow_path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        matched = False
        for pattern in workflow["on"]["pull_request"]["paths"]:
            # Ordered include/exclude handling for the simple filters used here.
            exclude = pattern.startswith("!")
            if fnmatchcase(path, pattern[1:] if exclude else pattern):
                matched = not exclude
        return matched

    def test_existing_execution_paths_and_legitimate_extensions_trigger_smoke(self):
        for path in (
            "core/gatekeeper.py",
            "graphs/parallel.yaml",
            "roles/analyst.md",
            "states/verify.yaml",
            "validators/epistemic.rules.yaml",
            "examples/claim_transfer.md",
            "tests/test_provenance.py",
            "core/extensions/next_handler.py",
            "graphs/extensions/next.json",
            "tests/fixtures/next.fixture",
            "CITATION.cff",
            "MANIFEST.yaml",
            "maintenance/cadence.yaml",
            "agent_tools.py",
            ".github/workflows/tool-cli-agent-smoke.yml",
        ):
            with self.subTest(path=path):
                self.assertTrue(self._matches(path))

    def test_research_history_alone_does_not_trigger_smoke(self):
        for path in (
            "maintenance/frontier-research/annotations/2027-01-02_A1_SOURCE_CONTENT_REVIEW.md",
            "maintenance/frontier-research/annotations/2027-01-02_A2_MONTH_RELATIONS.md",
            "maintenance/2027-01-02-operational-note.md",
            "historical-audits/INDEX.md",
            "docs/03-maintenance-and-audit/history/README.md",
        ):
            with self.subTest(path=path):
                self.assertFalse(self._matches(path))


if __name__ == "__main__":
    unittest.main()
