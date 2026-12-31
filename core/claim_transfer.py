#!/usr/bin/env python3
"""Portable claim-transfer handoff for epistemic-pipeline.

This module selects claim records from an existing claim-verification sidecar
and emits a smaller downstream transfer object. It preserves source/evidence
references, conflicts, audit state, heuristic-score observations, process
context, and any source-record identity/origin ambiguity without copying claim
prose or upgrading audit state into a scientific verdict.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

PROFILE = "epistemic-pipeline/claim-transfer"
SOURCE_PROFILE = "epistemic-pipeline/claim-verification"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _reject_nonfinite_constant(token: str) -> Any:
    raise ValueError(f"claim audit JSON contains non-finite constant {token}")


def _finite_json_float(token: str) -> float:
    value = float(token)
    if not math.isfinite(value):
        raise ValueError(f"claim audit JSON number exceeds finite float range: {token}")
    return value


def _load_json(path: str | Path) -> tuple[dict, str]:
    raw = Path(path).read_bytes()
    data = json.loads(
        raw.decode("utf-8"),
        parse_constant=_reject_nonfinite_constant,
        parse_float=_finite_json_float,
    )
    if not isinstance(data, dict):
        raise ValueError("claim audit must be a JSON object")
    source_profile = data.get("profile")
    if source_profile != SOURCE_PROFILE:
        raise ValueError(
            f"claim transfer requires source profile {SOURCE_PROFILE!r}, got {source_profile!r}"
        )
    # A sidecar that declares claims must preserve them or fail explicitly:
    # malformed collections/context may not become an empty successful handoff.
    claims = data.get("claims")
    if claims is not None:
        if not isinstance(claims, list):
            raise ValueError("claim audit field 'claims' must be an array when supplied")
        for index, claim in enumerate(claims):
            if not isinstance(claim, dict):
                raise ValueError(f"claim audit field 'claims[{index}]' must be an object")
            claim_id = claim.get("claim_id")
            if not isinstance(claim_id, str) or not claim_id.strip():
                raise ValueError(f"claim audit field 'claims[{index}].claim_id' must be a nonempty string")
            for field in ("origin_state_ids", "claim_record_sha256s", "source_refs",
                          "evidence_refs", "evidence_relations"):
                value = claim.get(field)
                if value is not None and (
                    not isinstance(value, list)
                    or any(not isinstance(item, str) or not item.strip() for item in value)
                ):
                    raise ValueError(
                        f"claim audit field 'claims[{index}].{field}' must be an array of nonempty strings when supplied"
                    )
            for field in ("claim_origin_ambiguous", "claim_identity_ambiguous"):
                if field in claim and not isinstance(claim[field], bool):
                    raise ValueError(
                        f"claim audit field 'claims[{index}].{field}' must be a boolean when supplied"
                    )
            for field in ("observations", "heuristic_scores"):
                value = claim.get(field)
                if value is not None and not isinstance(value, dict):
                    raise ValueError(
                        f"claim audit field 'claims[{index}].{field}' must be an object when supplied"
                    )
            conflicts = claim.get("conflicts")
            if conflicts is not None and (
                not isinstance(conflicts, list)
                or any(not isinstance(item, dict) for item in conflicts)
            ):
                raise ValueError(
                    f"claim audit field 'claims[{index}].conflicts' must be an array of objects when supplied"
                )
    return data, "sha256:" + hashlib.sha256(raw).hexdigest()


def _string_list(value: Any) -> list[str]:
    if not isinstance(value, (list, tuple, set)):
        return []
    result: list[str] = []
    seen: set[str] = set()
    for item in value:
        text = str(item).strip()
        if text and text not in seen:
            result.append(text)
            seen.add(text)
    return result


def _select_claims(audit: dict, claim_ids: Optional[Iterable[str]]) -> list[dict]:
    requested: Optional[set[str]]
    if claim_ids is None:
        requested = None
    else:
        if isinstance(claim_ids, (str, bytes)):
            raise ValueError("claim_ids must be an iterable of nonempty strings, not a string")
        try:
            supplied = list(claim_ids)
        except TypeError as exc:
            raise ValueError("claim_ids must be an iterable of nonempty strings") from exc
        if not supplied or any(not isinstance(item, str) or not item.strip() for item in supplied):
            raise ValueError("claim_ids must be omitted or contain at least one nonempty string")
        requested = {item.strip() for item in supplied}

    claims = audit.get("claims") or []
    if not isinstance(claims, list):
        claims = []

    selected: list[dict] = []
    found: set[str] = set()
    for record in claims:
        if not isinstance(record, dict):
            continue
        claim_id = str(record.get("claim_id") or "").strip()
        if not claim_id:
            continue
        if requested is not None and claim_id not in requested:
            continue
        found.add(claim_id)
        selected.append(
            {
                "claim_id": claim_id,
                "origin_state_id": record.get("origin_state_id"),
                "origin_state_ids": _string_list(record.get("origin_state_ids")),
                "claim_origin_ambiguous": bool(record.get("claim_origin_ambiguous", False)),
                "claim_record_sha256": record.get("claim_record_sha256"),
                "claim_record_sha256s": _string_list(record.get("claim_record_sha256s")),
                "claim_identity_ambiguous": bool(record.get("claim_identity_ambiguous", False)),
                "source_refs": _string_list(record.get("source_refs")),
                "evidence_refs": _string_list(record.get("evidence_refs")),
                "evidence_relations": _string_list(record.get("evidence_relations")),
                "observations": dict(record.get("observations") or {}),
                "conflicts": [dict(item) for item in (record.get("conflicts") or []) if isinstance(item, dict)],
                "heuristic_scores": dict(record.get("heuristic_scores") or {}),
                "audit_state": record.get("audit_state"),
                "transfer_constraints": {
                    "scientific_validity_inherited": False,
                    "evidence_sufficiency_inherited": False,
                    "peer_review_inherited": False,
                    "conflicts_must_remain_visible": True,
                    "claim_origin_ambiguity_must_remain_visible": True,
                    "claim_identity_ambiguity_must_remain_visible": True,
                    "heuristic_scores_must_retain_non_probability_semantics": True,
                },
            }
        )

    missing = sorted(requested - found) if requested is not None else []
    if missing:
        raise ValueError(f"requested claim IDs not present in claim audit: {missing}")
    return selected


def _has_structural_observation(item: dict) -> bool:
    observations = item.get("observations") or {}
    if not isinstance(observations, dict):
        return False
    return (
        observations.get("internal_consistency") is not None
        or observations.get("cross_source") is not None
    )


def _coverage(claims: list[dict]) -> dict:
    total = len(claims)
    with_evidence = sum(1 for item in claims if item.get("evidence_refs"))
    with_conflicts = sum(1 for item in claims if item.get("conflicts"))
    with_observations = sum(1 for item in claims if _has_structural_observation(item))
    with_final_scores = sum(
        1 for item in claims if (item.get("heuristic_scores") or {}).get("final") is not None
    )
    with_origin_ambiguity = sum(1 for item in claims if item.get("claim_origin_ambiguous"))
    with_identity_ambiguity = sum(1 for item in claims if item.get("claim_identity_ambiguous"))
    return {
        "selected_claim_count": total,
        "claims_with_evidence_refs": with_evidence,
        "claims_with_conflicts": with_conflicts,
        "claims_with_structural_observations": with_observations,
        "claims_with_final_heuristic_score": with_final_scores,
        "claims_with_origin_ambiguity": with_origin_ambiguity,
        "claims_with_identity_ambiguity": with_identity_ambiguity,
        "evidence_reference_ratio": (with_evidence / total) if total else None,
        "origin_ambiguity_ratio": (with_origin_ambiguity / total) if total else None,
        "identity_ambiguity_ratio": (with_identity_ambiguity / total) if total else None,
        "aggregate_score": None,
        "semantics": (
            "descriptive transfer coverage only; ambiguity ratios describe source-record/origin multiplicity, "
            "not contradiction, provenance soundness, evidence sufficiency, scientific validity, review "
            "acceptance, or probability of correctness"
        ),
    }


def build_claim_transfer(
    claim_audit_path: str | Path,
    *,
    claim_ids: Optional[Iterable[str]] = None,
    purpose: Optional[str] = None,
) -> dict:
    audit_path = Path(claim_audit_path)
    audit, source_sha256 = _load_json(audit_path)
    selected = _select_claims(audit, claim_ids)

    return {
        "profile": PROFILE,
        "generated_at": _now(),
        "source_claim_audit": {
            "path": str(audit_path),
            "file_sha256": source_sha256,
            "source_profile": audit.get("profile"),
            "run_id": audit.get("run_id"),
            "basis": "runtime-observed-local-bytes",
        },
        "purpose": purpose,
        "purpose_basis": "caller-declared" if purpose else "not_declared",
        "claims": selected,
        "transfer_coverage": _coverage(selected),
        "assertion_basis": {
            "claim_records": "copied-from-local-claim-verification-sidecar",
            "claim_identity_ambiguity": "copied-without-adjudication",
            "purpose": "caller-declared" if purpose else "not_declared",
            "basis_inferred": False,
        },
        "payload_text_embedded": False,
        "scientific_validity_claim": False,
        "evidence_sufficiency_claim": False,
        "peer_review_claim": False,
        "acceptance_claim": False,
    }


def write_claim_transfer(record: dict, output: str | Path) -> Path:
    path = Path(output)
    source_path = (record.get("source_claim_audit") or {}).get("path")
    if source_path and path.resolve() == Path(source_path).resolve():
        raise ValueError("claim transfer output must not overwrite the source claim-verification sidecar")

    path.parent.mkdir(parents=True, exist_ok=True)
    staged = None
    try:
        # Use an exclusive, same-directory temporary file: a fixed .tmp name
        # could itself be an existing source sidecar.
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            staged = Path(handle.name)
            json.dump(record, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write("\n")
        os.replace(staged, path)
    finally:
        if staged is not None:
            staged.unlink(missing_ok=True)
    return path


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Create a bounded claim-transfer handoff")
    parser.add_argument("claim_audit", help="existing <run>.claim-audit.json")
    parser.add_argument("--claim-id", action="append", default=[], help="claim ID to transfer; repeatable")
    parser.add_argument("--purpose", help="caller-declared downstream purpose")
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        record = build_claim_transfer(
            args.claim_audit,
            claim_ids=args.claim_id or None,
            purpose=args.purpose,
        )
        write_claim_transfer(record, args.output)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"claim-transfer: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
