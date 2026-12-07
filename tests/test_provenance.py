#!/usr/bin/env python3
"""Optional local contract checks for provenance and evidence handoff.

These checks describe repository artifact semantics. They are not GitHub merge
policy and do not establish scientific validity or independent reproduction.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from core.evidence_envelope import (
    PROFILE as EVIDENCE_PROFILE,
    build_evidence_envelope,
    write_evidence_envelope,
)
from core.provenance import (
    PROFILE as PROV_PROFILE,
    PROV_NAMESPACE,
    build_run_provenance,
    canonical_sha256,
    write_provenance,
)
from core.run_bundle import run_bundle
from core.engine import StateMachineEngine
from core.run_tracer import RunTracer, validate_run_id
from core.claim_audit import write_claim_verification


class TestProvenanceProfile(unittest.TestCase):
    def test_builds_bounded_lineage_without_payload_copy(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            graph_path = root / "g.yaml"
            graph_path.write_text(
                "id: g\nnodes:\n"
                "  - id: discover\n    stage: discover\n    dependencies: []\n"
                "  - id: analyze\n    stage: analyze\n    dependencies: [discover]\n",
                encoding="utf-8",
            )
            graph = {
                "id": "g",
                "nodes": [
                    {"id": "discover", "stage": "discover", "dependencies": []},
                    {"id": "analyze", "stage": "analyze", "dependencies": ["discover"]},
                ],
            }
            result = {
                "status": "success",
                "run_id": "abc123",
                "results": {
                    "discover": {
                        "status": "success",
                        "stage": "discover",
                        "outputs": {"secret": "payload-a"},
                    },
                    "analyze": {
                        "status": "success",
                        "stage": "analyze",
                        "outputs": {"claim": "payload-b"},
                    },
                },
            }

            record = build_run_provenance(str(graph_path), graph, result)

            self.assertEqual(record["profile"], PROV_PROFILE)
            self.assertEqual(PROV_PROFILE, "epistemic-pipeline/prov")
            self.assertEqual(record["prov_namespace"], PROV_NAMESPACE)
            self.assertFalse(record["scientific_validity_claim"])
            self.assertFalse(record["privacy"]["payloads_embedded"])
            self.assertTrue(record["relations"]["used"])
            self.assertTrue(record["relations"]["wasGeneratedBy"])
            self.assertTrue(record["relations"]["wasDerivedFrom"])
            self.assertTrue(record["relations"]["wasAssociatedWith"])

            graph_entities = [
                entity
                for entity in record["entities"].values()
                if entity.get("kind") == "dependency-graph"
            ]
            self.assertEqual(len(graph_entities), 1)
            self.assertTrue(graph_entities[0]["canonical_sha256"].startswith("sha256:"))
            self.assertTrue(graph_entities[0]["file_sha256"].startswith("sha256:"))

            rendered = json.dumps(record, ensure_ascii=False)
            self.assertNotIn("payload-a", rendered)
            self.assertNotIn("payload-b", rendered)
            self.assertIn("sha256:", rendered)

    def test_atomic_provenance_writer_creates_sidecar(self):
        with tempfile.TemporaryDirectory() as tmp:
            record = {"run_id": "r1", "profile": PROV_PROFILE}
            path = write_provenance(record, tmp)
            parsed = json.loads(Path(path).read_text(encoding="utf-8"))
            self.assertEqual(parsed["run_id"], "r1")
            self.assertEqual(parsed["profile"], PROV_PROFILE)


class TestEvidenceEnvelope(unittest.TestCase):
    def test_envelope_distinguishes_graph_structure_and_file_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            graph = root / "graph.yaml"
            provenance = root / "run.prov.json"
            graph.write_text("id: g\n", encoding="utf-8")
            provenance.write_text(
                json.dumps({"profile": PROV_PROFILE}) + "\n",
                encoding="utf-8",
            )

            envelope = build_evidence_envelope(
                run_id="r1",
                graph_id="g",
                status="success",
                graph_path=str(graph),
                graph_canonical_sha256="sha256:canonical-graph-placeholder",
                graph_file_sha256="sha256:file-graph-placeholder",
                trace_path=None,
                checkpoint_path=None,
                provenance_path=str(provenance),
                trace_chain_internal_valid=None,
            )

            self.assertEqual(envelope["profile"], EVIDENCE_PROFILE)
            self.assertEqual(EVIDENCE_PROFILE, "epistemic-pipeline/evidence-envelope")
            self.assertEqual(
                envelope["graph"]["canonical_sha256"],
                "sha256:canonical-graph-placeholder",
            )
            self.assertEqual(
                envelope["graph"]["file_sha256"],
                "sha256:file-graph-placeholder",
            )
            self.assertEqual(envelope["reproducibility"]["level"], "R1")
            self.assertFalse(envelope["scientific_validity_claim"])
            self.assertFalse(envelope["payloads_embedded"])
            self.assertIn("not calibrated probability", envelope["confidence_semantics"])
            kinds = {artifact["kind"] for artifact in envelope["artifacts"]}
            self.assertIn("graph", kinds)
            self.assertIn("provenance", kinds)
            self.assertTrue(
                all("file_sha256" in artifact for artifact in envelope["artifacts"])
            )

            path = write_evidence_envelope(envelope, str(root / "evidence"))
            parsed = json.loads(Path(path).read_text(encoding="utf-8"))
            self.assertEqual(parsed["profile"], EVIDENCE_PROFILE)

    def test_preexisting_legacy_staging_file_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_dir = Path(tmp) / "evidence"
            output_dir.mkdir()
            # Older writer's fixed temporary path, including its doubled suffix.
            legacy_staging = (output_dir / "r1.evidence.json").with_suffix(
                ".evidence.json.tmp"
            )
            legacy_staging.write_bytes(b"unrelated preexisting bytes")

            result = Path(write_evidence_envelope({"run_id": "r1"}, str(output_dir)))

            self.assertEqual(legacy_staging.read_bytes(), b"unrelated preexisting bytes")
            self.assertEqual(json.loads(result.read_text(encoding="utf-8")), {"run_id": "r1"})


class TestRunBundle(unittest.TestCase):
    def test_bundle_executes_and_attests_one_graph_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            graph_path = root / "graph.yaml"
            original_bytes = Path("graphs/linear.yaml").read_bytes()
            original_graph = yaml.safe_load(original_bytes)
            graph_path.write_bytes(original_bytes)
            digest = "sha256:" + hashlib.sha256(original_bytes).hexdigest()
            changed_graph = dict(original_graph, id="later-editor-save")
            replacement = yaml.safe_dump(changed_graph).encode("utf-8")
            original_load = yaml.safe_load

            def load_then_save(stream):
                data = original_load(stream)
                graph_path.write_bytes(replacement)
                return data

            with patch("core.run_bundle.yaml.safe_load", side_effect=load_then_save):
                result = run_bundle(
                    str(graph_path),
                    trace_dir=str(root / "traces"),
                    checkpoint_dir=str(root / "checkpoints"),
                    provenance_dir=str(root / "provenance"),
                    claim_audit_dir=str(root / "claim-audits"),
                    evidence_dir=str(root / "evidence"),
                )

            provenance = json.loads(Path(result["provenance_path"]).read_text())
            envelope = json.loads(Path(result["evidence_envelope_path"]).read_text())
            graph_entity = next(
                row for row in provenance["entities"].values()
                if row["kind"] == "dependency-graph"
            )
            self.assertEqual(graph_path.read_bytes(), replacement)
            self.assertEqual(result["status"], "success")
            self.assertEqual(result["graph_id"], original_graph["id"])
            self.assertEqual(set(result["results"]), {row["id"] for row in original_graph["nodes"]})
            structural_digest = canonical_sha256(original_graph)
            self.assertEqual(result["graph_sha256"], structural_digest)
            self.assertEqual(graph_entity["canonical_sha256"], structural_digest)
            self.assertEqual(envelope["graph"]["canonical_sha256"], structural_digest)
            self.assertEqual(result["graph_file_sha256"], digest)
            self.assertEqual(graph_entity["file_sha256"], digest)
            self.assertEqual(envelope["graph"]["file_sha256"], digest)

    def test_linear_mock_run_emits_provenance_and_evidence_sidecars(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = run_bundle(
                "graphs/linear.yaml",
                trace_dir=str(root / "traces"),
                checkpoint_dir=str(root / "checkpoints"),
                provenance_dir=str(root / "provenance"),
                evidence_dir=str(root / "evidence"),
            )

            self.assertEqual(result["status"], "success")
            self.assertTrue(result["graph_sha256"].startswith("sha256:"))
            self.assertTrue(result["graph_file_sha256"].startswith("sha256:"))

            provenance_path = Path(result["provenance_path"])
            evidence_path = Path(result["evidence_envelope_path"])
            self.assertTrue(provenance_path.exists())
            self.assertTrue(evidence_path.exists())

            provenance = json.loads(provenance_path.read_text(encoding="utf-8"))
            evidence = json.loads(evidence_path.read_text(encoding="utf-8"))

            self.assertEqual(provenance["profile"], PROV_PROFILE)
            self.assertEqual(provenance["run_id"], result["run_id"])
            self.assertEqual(
                provenance.get("integrity", {}).get("trace_chain_internal_valid"),
                True,
            )
            self.assertIn(
                "internal hash/link consistency",
                provenance.get("integrity", {}).get("semantics", ""),
            )

            self.assertEqual(evidence["profile"], EVIDENCE_PROFILE)
            self.assertEqual(evidence["run_id"], result["run_id"])
            self.assertEqual(
                evidence["graph"]["canonical_sha256"], result["graph_sha256"]
            )
            self.assertEqual(
                evidence["graph"]["file_sha256"], result["graph_file_sha256"]
            )
            self.assertEqual(evidence["reproducibility"]["level"], "R1")
            self.assertFalse(evidence["scientific_validity_claim"])
            kinds = {artifact["kind"] for artifact in evidence["artifacts"]}
            self.assertTrue({"graph", "trace", "checkpoint", "provenance"}.issubset(kinds))


class TestRunIdPathBoundary(unittest.TestCase):
    def test_run_ids_are_single_path_components(self):
        for run_id in ("run-2026_10.30", "abc123"):
            self.assertEqual(validate_run_id(run_id), run_id)
        for bad in ("", ".", "..", "../outside", "nested/id", r"..\outside",
                    "/tmp/absolute", "nul\x00inside"):
            with self.subTest(run_id=bad), self.assertRaisesRegex(ValueError, "path-safe"):
                validate_run_id(bad)

    def test_resume_rejects_path_traversal_before_trace_or_checkpoint_io(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sentinel = root / "outside.jsonl"
            sentinel.write_text("original", encoding="utf-8")
            engine = StateMachineEngine(
                "graphs/linear.yaml",
                trace_dir=str(root / "traces"),
                checkpoint_dir=str(root / "checkpoints"),
            )
            for run_id in ("../outside", "/tmp/absolute", r"..\outside"):
                with self.subTest(run_id=run_id), self.assertRaisesRegex(ValueError, "path-safe"):
                    engine.run(resume_from=run_id)
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "original")
            self.assertFalse((root / "traces").exists())
            self.assertFalse((root / "checkpoints").exists())

    def test_direct_artifact_writers_reject_unsafe_run_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for run_id in ("../outside", "nested/id", r"..\outside"):
                with self.subTest(run_id=run_id):
                    with self.assertRaisesRegex(ValueError, "path-safe"):
                        RunTracer(run_id, str(root / "traces"))
                    with self.assertRaisesRegex(ValueError, "path-safe"):
                        write_provenance({"run_id": run_id}, str(root / "prov"))
                    with self.assertRaisesRegex(ValueError, "path-safe"):
                        write_claim_verification({"run_id": run_id}, str(root / "audit"))
                    with self.assertRaisesRegex(ValueError, "path-safe"):
                        write_evidence_envelope({"run_id": run_id}, str(root / "evidence"))
            for subdir in ("traces", "prov", "audit", "evidence"):
                self.assertFalse((root / subdir).exists())



class TestExclusiveArtifactStaging(unittest.TestCase):
    def _symlink(self, path: Path, target: Path) -> None:
        try:
            path.symlink_to(target)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"symbolic links unavailable: {exc}")

    def test_provenance_writer_preserves_legacy_staging_symlink_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "provenance"
            folder.mkdir()
            protected = root / "protected.txt"
            protected.write_text("PRESERVE", encoding="utf-8")
            old_stage = (folder / "r1.prov.json").with_suffix(".prov.json.tmp")
            self._symlink(old_stage, protected)

            output = Path(write_provenance({"run_id": "r1"}, str(folder)))
            self.assertEqual(protected.read_text(encoding="utf-8"), "PRESERVE")
            self.assertTrue(old_stage.is_symlink())
            self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["run_id"], "r1")

    def test_claim_audit_writer_preserves_legacy_staging_symlink_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "audits"
            folder.mkdir()
            protected = root / "protected.txt"
            protected.write_text("PRESERVE", encoding="utf-8")
            old_stage = (folder / "r1.claim-audit.json").with_suffix(
                ".claim-audit.json.tmp"
            )
            self._symlink(old_stage, protected)

            output = Path(write_claim_verification({"run_id": "r1"}, str(folder)))
            self.assertEqual(protected.read_text(encoding="utf-8"), "PRESERVE")
            self.assertTrue(old_stage.is_symlink())
            self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["run_id"], "r1")


if __name__ == "__main__":
    unittest.main()

