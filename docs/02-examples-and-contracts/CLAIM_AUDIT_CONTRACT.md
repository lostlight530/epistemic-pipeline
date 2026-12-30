> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `CONTRACT`
> - **Role:** Current claim-verification contract for identity, evidence links, observations, conflicts, ambiguity, and heuristic-score semantics
> - **Authority:** Current repository-native authority for the epistemic semantics explicitly owned by this file; current implementation and machine contracts remain the executable-behavior boundary
> - **Current meaning:** Read this subject inside the `claim identity → evidence/observation → audit → bounded transfer → evidence envelope` chain. The repository records structure, provenance and descriptive audit state rather than universal scientific verdicts
> - **Evidence / implementation boundary:** Indexed does not mean true; evidence linked does not mean sufficient; structured verification does not mean scientific verification; conflict absence does not mean corroboration; heuristic score does not mean calibrated probability; transfer does not mean acceptance; provider metadata does not mean vendor certification
> - **Cross-document relation:** Architecture integrates runtime/evidence planes; specialized contracts own claim-audit and transfer semantics; current code/machine contracts bound implementation; `DOCUMENT_STATUS.md` separates current contracts from historical snapshots
> - **Update trigger:** Update when owned claim/evidence semantics or implemented mechanics materially change, or when a confirmed cross-document/current-authority conflict appears
> - **Preservation rule:** Existing technical content and dated calibration remain intact. Closed-stage statements remain stage evidence and are not promoted into current runtime or scientific-validation claims

# Claim Audit Contract — Epistemic Pipeline

## 中文技术对应 / Chinese subject counterpart

**具体责任 / Owning subject:** claim_id、来源、冲突、结构观察和审核状态是不同类型信息，审计不是事实知识图的真值断言

**English owner:** Claim Audit Contract — Epistemic Pipeline

**可重复检查 / Reproducibility:** 应先固定 Graph/profile、state、checkpoint 及上下游 sidecar 的精确版本和 bytes，再按原文命令判断返回结果，不能把测试定义、Provider 说明或高分视为已经独立复现 / Freeze actual source and sidecar identity, execution inputs, real receipts and unknown outcomes, a declared audit cannot certify truth

| English chapter / 原章节 | 中文对应定位 / Chinese meaning |
| --- | --- |
| Why a separate claim audit exists | 独立 Claim 审计的动机 |
| It is not a truth graph | 并非真值图 |
| Claim record fields | Claim 记录字段 |
| Claim identity / origin ambiguity | 该合同的实际规则、证据和失败范围 |
| Audit states | 审核状态 |
| Assertion / observation basis | 该合同的实际规则、证据和失败范围 |
| Structural observations and conflicts | 该合同的实际规则、证据和失败范围 |
| Heuristic scores | 该合同的实际规则、证据和失败范围 |
| Dimensional audit coverage | 该合同的实际规则、证据和失败范围 |
| Process context | 该合同的实际规则、证据和失败范围 |
| Relationship to Claim Transfer and Evidence Envelope | 该合同的实际规则、证据和失败范围 |
| Privacy and payload minimization | 该合同的实际规则、证据和失败范围 |
| Research calibration | 该合同的实际规则、证据和失败范围 |
| Maintenance / document status | 该合同的实际规则、证据和失败范围 |

**保存不确定性 / Preserve unknowns:** 原始冲突、缺失来源、非概率 score 与失败注入观察保持各自身份，本节不新增科学或外部效果验证 / Historical and local evidence states are not silently promoted


**Calibration:** 2026-09-01  
**Implemented profile:** `epistemic-pipeline/claim-verification`  
**Scope:** claim identity, evidence bindings, structural observations, conflicts, heuristic scores, assertion basis, identity/origin ambiguity, dimensional audit coverage, and process context

## Why a separate claim audit exists

Run telemetry answers when operations happened. Provenance answers lineage questions. Neither alone answers which claim had which evidence refs, observations, conflicts, scores, identity ambiguity, and audit coverage.

`core/claim_audit.py` therefore writes a separate `<run_id>.claim-audit.json` sidecar.

## It is not a truth graph

There is no universal `verified` boolean.

```text
structurally checked != scientifically correct
evidence linked != evidence sufficient
no conflict recorded != independent corroboration
identity ambiguity != scientific contradiction
```

## Claim record fields

A normalized claim audit can contain:

```text
claim_id
origin_state_id
origin_state_ids[]
claim_origin_ambiguous
claim_record_sha256
claim_record_sha256s[]
claim_identity_ambiguous
source_refs[]
evidence_refs[]
evidence_relations[]
observations.internal_consistency
observations.cross_source
conflicts[]
heuristic_scores.initial
heuristic_scores.final
audit_state
observation_basis
```

Full claim prose is not duplicated by default.

## Claim identity / origin ambiguity

Before the 2026-09-01 repair, repeated `claim_id` values were merged while the first observed `origin_state_id` and `claim_record_sha256` remained in the singular fields. That could hide an important provenance ambiguity.

The current rule is explicit:

- every structured occurrence contributes its `state_id` to `origin_state_ids[]`;
- every structured claim record contributes its canonical SHA-256 to `claim_record_sha256s[]`;
- if exactly one origin exists, `origin_state_id` remains populated; otherwise it becomes `null` and `claim_origin_ambiguous: true`;
- if exactly one record hash exists, `claim_record_sha256` remains populated; otherwise it becomes `null` and `claim_identity_ambiguous: true`.

This is intentionally additive and conservative.

```text
same claim_id + multiple origins != automatically wrong claim
same claim_id + multiple record hashes != automatically scientific conflict
ambiguity recorded != ambiguity adjudicated
```

The audit state vocabulary is not changed by identity ambiguity. Scientific conflict remains a separate structured observation surface.

## Audit states

```text
indexed_only
evidence_bound
structurally_checked
conflict_recorded
structurally_checked_with_conflict
```

These are descriptive process states, not `accepted`, `rejected`, `validated`, `confirmed`, `proven`, or other scientific-review verdicts.

## Assertion / observation basis

| Surface | Basis |
|---|---|
| claim identity / source refs | `structured-analyze-output` |
| evidence refs / relations | `structured-analyze-output` |
| internal/cross-source observations | `structured-verify-output` |
| conflicts | `structured-verify-output` |
| heuristic scores | `structured-state-output` |
| provider metadata | provider-adapter / fixture runtime |
| human review | caller-declared when supplied |

```text
assertion basis != correctness
structured-verify-output != external scientific verification
provider-adapter-reported != vendor authentication
```

## Structural observations and conflicts

`internal_consistency_report` and `cross_source_matrix` are retained as provider/runtime observations. Conflict records retain relation/severity/other-ref plus structure hash.

A conflict hash identifies recorded structure; it does not adjudicate which side is correct.

## Heuristic scores

When available:

```text
initial -> verify-stage observation
final   -> synthesize-stage observation
```

```text
score != calibrated probability
score change != probability update
final score != truth score
```

## Dimensional audit coverage

Coverage now includes the previous dimensions plus:

```text
claims_with_origin_ambiguity
claims_with_identity_ambiguity
origin_ambiguity_ratio
identity_ambiguity_ratio
```

These ratios mean only that multiple structured origins or identities were observed for a claim ID.

```json
{"aggregate_score": null}
```

Coverage dimensions are not combined into an unsupported research-quality score.

## Process context

Unknown model/version stays `null`. MockProvider remains a synthetic fixture; no fake release version is invented. Human review is caller-declared when supplied.

```json
{"automatic_ai_detection_used": false}
```

```text
provider metadata != AI-text detection
human review != peer review
```

## Relationship to Claim Transfer and Evidence Envelope

```text
claim-verification
        ├─ selected bounded copy -> claim-transfer
        └─ reference/hash       -> evidence-envelope
```

Claim Transfer must preserve claim identity/origin ambiguity rather than collapsing it downstream.

Evidence Envelope remains compact and does not duplicate full claim audit content.

## Privacy and payload minimization

The audit stores IDs, hashes, and references rather than full claim/source prose by default. This limits payload duplication but is not a confidentiality guarantee.

## Research calibration

Current research signals continue to support process-level inspection rather than terminal-score-only evaluation. The 2026-09-01 repair is especially aligned with the narrow lesson that a final run state can hide intermediate structural ambiguity.

This repository implements explicit audit dimensions. It does not claim provenance soundness, citation correctness, domain scientific-review authority, or external verification.

## Maintenance / document status

This is a current authoritative specialized contract under `DOCUMENT_STATUS.md`.

The August evidence-infrastructure stage closed on 2026-08-31. This 2026-09-01 repair hardens the closed-stage implementation; it does not rewrite or reopen the stage.

## Forbidden interpretations

```text
indexed_only -> false
structurally_checked -> true
no conflict -> corroborated
identity ambiguity -> contradiction
coverage ratio -> probability
coverage -> provenance soundness
human_review=reviewed -> peer reviewed
provider declared -> provider authenticated
claim_record_sha256 -> semantic truth
maintenance clean -> claim true
```

## Audit-state transition is not a truth transition

The decision implemented in `core/claim_audit.py::_audit_state` is ordered:
`conflicts+structural_observation -> structurally_checked_with_conflict`; `conflicts -> conflict_recorded`; `structural_observation -> structurally_checked`; `evidence_refs -> evidence_bound`; otherwise `indexed_only`. The audit emits descriptive observations and does not test whether a source proposition is true.

**Counterexample:** a claim with a locally present evidence URL and a real contradiction can be `conflict_recorded`, not `verified`; attaching an additional structural result can change the label to `structurally_checked_with_conflict` while the contradiction remains. In neither case has a theorem, evaluation benchmark, source authority, independent reproduction or implementation correctness been established.

Claim identity needs more than a shared string: when `claim_id` repeats with different structured records or different origin state IDs, `claim_record_sha256s`, `origin_state_ids`, `claim_identity_ambiguous` and `claim_origin_ambiguous` retain that multiplicity. Do not silently choose one record as canonical from the first occurrence.

The producer groups registry records by `claim_id`; `origin_state_id` and `claim_record_sha256` are populated only when their respective sets contain exactly one item. Multiple states with one record digest indicate origin ambiguity without necessarily indicating identity ambiguity. `test_envelope_claim_index_preserves_duplicate_record_identity` checks the retained two-state/two-digest fixture across `build_claim_verification`, `_build_claim_index` and the evidence envelope: the plural fields survive, the ambiguous singular fields are null, and the unique registry entry retains its original state and digest

该测试对照的是实际声明记录的结构身份保留，而不是判断哪一个声明为真；状态集合与摘要集合分别决定对应歧义字段

