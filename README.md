# Epistemic Pipeline

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22791463.svg)](https://doi.org/10.5281/zenodo.22791463) · [Open Research](OPEN_RESEARCH.md) · [Research Template](RESEARCH_TEMPLATE.md)

> Evidence-aware state-machine execution for research workflows, with explicit claim/evidence/conflict structure, runtime policy, recovery identity, provenance, claim verification, claim transfer, assertion basis, dimensional audit coverage, compact evidence handoff, and phase-aware maintenance

## Reading routes / 阅读入口

- **Architecture and implementation:** [Architecture](docs/01-source-and-explanation/ARCHITECTURE.md) · [Source and explanation](docs/01-source-and-explanation/README.md)
- **Contracts and use:** [Research Contract](docs/02-examples-and-contracts/RESEARCH_CONTRACT.md) · [Claim Audit Contract](docs/02-examples-and-contracts/CLAIM_AUDIT_CONTRACT.md) · [Claim Transfer Contract](docs/02-examples-and-contracts/CLAIM_TRANSFER_CONTRACT.md) · [Assertion Basis & Audit Coverage](docs/02-examples-and-contracts/ASSERTION_BASIS_AND_AUDIT_COVERAGE.md) · [Customization](docs/02-examples-and-contracts/CUSTOMIZATION_GUIDE.md)
- **Frontier research:** [A–L research history](maintenance/frontier-research/README.md#stage-research-history) · [Longitudinal research index](maintenance/frontier-research/LONGITUDINAL_INDEX.md)
- **Maintenance and history:** [Maintenance](docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md) · [Document Status](docs/03-maintenance-and-audit/DOCUMENT_STATUS.md) · [Historical audit index](historical-audits/INDEX.md) · [August Stage Close](docs/03-maintenance-and-audit/history/STAGE_2026_08_MAINTENANCE.md) · [Frontier Alignment](docs/03-maintenance-and-audit/history/FRONTIER_ALIGNMENT.md)

## Positioning

Epistemic Pipeline treats research execution as an inspectable state-transition and evidence-contract system rather than an opaque agent trajectory

```text
discover -> analyze -> verify -> synthesize -> archive
```

**Example graph / 实际配置图**

![Declared diamond DAG: discover → analyze → verify_group_1, verify_group_2, verify_group_3 → synthesize → archive; configured parallelism three](docs/01-source-and-explanation/diamond-dependencies.svg)

[Diamond graph source](graphs/diamond.yaml) · [Dependency validation](core/dependency_graph.py) · [Execution engine](core/engine.py) · [Claim transfer example](examples/claim_transfer.md)

The graph declares three verification nodes at the same dependency level before synthesis and archive. A group failure stops downstream execution while retaining completed sibling results and checkpoint evidence. This is the configured example, not a receipt or scientific verdict

本图直接对应真实 [diamond graph 配置](graphs/diamond.yaml)：discover → analyze → 三个 verify 节点按依赖层并发 → synthesize → archive，配置最大并行度 3；组内失败停止下游执行，保留已完成兄弟节点结果与 checkpoint 证据，不代表本图执行过或科学主张成立

Canonical evidence path

```text
validated graph
    ↓
provider-neutral structured outputs
    ↓
runtime policy predicates
    ↓
claim / evidence / conflict structures
    ↓
bounded heuristic score propagation
    ↓
trace + checkpoint
    ↓
PROV-aligned lineage
    ↓
claim-verification
  ├─ assertion / observation basis
  └─ dimensional claim audit coverage
    ↓
optional claim-transfer
  ├─ selected portable claim context
  ├─ conflicts preserved
  └─ non-inheritance constraints
    ↓
evidence-envelope
  ├─ upstream-reference coverage
  └─ compact cross-tool handoff
```

A completed run is not automatically evidence. Structural checks are not scientific verification. Transfer is not acceptance. Coverage is not correctness. Scores are not probabilities. Provenance is not truth

## Stable internal identifiers

```text
epistemic-pipeline/engine
epistemic-pipeline/runtime-policy
epistemic-pipeline/trace
epistemic-pipeline/checkpoint
epistemic-pipeline/prov
epistemic-pipeline/confidence-heuristic
epistemic-pipeline/network-input
epistemic-pipeline/claim-index
epistemic-pipeline/claim-verification
epistemic-pipeline/claim-transfer
epistemic-pipeline/process-disclosure
epistemic-pipeline/upstream-reference
epistemic-pipeline/evidence-envelope
epistemic-pipeline/reference-rules
epistemic-pipeline/maintenance-cadence
epistemic-pipeline/maintenance-report
```

Project-owned identifiers are intentionally unversioned. Real external standards/runtime versions remain explicit where genuinely applicable. Alignment language is not standards conformance

## Tool / CLI / Agent integration (2026-10-19)

`agent_tools.py` provides allowlisted `graph_inspect` and `claim_transfer` function-call tools, and `tool_cli.py` exposes the same results as machine JSON, styled terminal text or static offline HTML.

```bash
python3 tool_cli.py list
python3 tool_cli.py invoke graph_inspect --args '{"graph":"graphs/diamond.yaml"}' --format text
python3 tool_cli.py list --format html --output output/tool-catalog.html
python3 -m unittest tests.test_tool_cli -v
```

[Complete Tool/CLI/Agent and UI contract](docs/02-examples-and-contracts/TOOL_CLI_AGENT.md). This adapter does not run any LLM or claim MCP compatibility, independent verification or scientific correctness.

## Core modules

| Module | Role | Boundary |
|---|---|---|
| `core/dependency_graph.py` | DAG validation/topology | iterative cycle detection for deep DAGs; structural semantics only |
| `core/engine.py` | state execution, runtime policy, retry/timeout, checkpoint | run success != scientific validity |
| `core/llm_harness.py` | provider-neutral structured output + provider disclosure | real providers injected; unknown metadata stays unknown |
| `core/gatekeeper.py` | explicit machine runtime predicates | not a scientific reviewer |
| `core/confidence_net.py` | bounded weighted heuristic propagation | `[0,1]` != calibrated probability |
| `core/calibration.py` | monotone score transform | transform != empirical calibration |
| `core/run_tracer.py` | project JSONL trace + internal hash chain | not OTel exporter / tamper-proof ledger |
| `core/provenance.py` | PROV-aligned project lineage | not PROV-O RDF conformance |
| `core/claim_audit.py` | per-claim observations + assertion basis + audit coverage | never truth verdict |
| `core/claim_transfer.py` | portable selected claim context + constraints | transfer != acceptance |
| `core/evidence_envelope.py` | compact handoff + upstream reference coverage | not proof object/database |
| `core/run_bundle.py` | evidence-bearing composition | coordinates artifacts without redefining validity |
| `core/maintenance_cadence.py` | read-only daily/weekly/monthly structural maintenance evidence | clean maintenance != scientific validity |

Experimental modules remain outside this canonical path unless deliberately integrated

### Deep dependency-graph validation (2026-10-19)

`DependencyGraph.detect_cycles()` now uses an explicit DFS frame stack and active-path index, avoiding Python recursion-limit failures for long but valid dependency chains. This changes the cycle *inspection implementation*, not graph identity, dependency semantics, cycle diagnostic shape, topological ordering, or scientific/evidence claims. The routine still reports back-edge cycles and never claims independent research validation.

The regression in `tests/test_all.py` constructs a chain longer than `sys.getrecursionlimit()`, asserts it is a valid DAG, and separately checks a real two-node cycle.

`find_parallel_groups()` now groups nodes by computed depth in one pass, instead of rescanning every node for each depth. This avoids depth-by-node quadratic grouping on long chains while preserving deterministic sorted output. The extra 4,000-node and diamond fixtures test grouping shape; they do not benchmark whole-engine throughput. The local repository entrypoint is `make test`; test source or a Draft PR is not evidence that the command was executed on the proposed revision.

## Runtime policy

State definitions use explicit machine checks such as

```text
min_items
non_empty
every_item_fields
claim_evidence_ratio
numeric_min
numeric_max_exclusive
conflicts_have_fields
mapping_required_keys
```

Human-readable prose is not parsed into executable policy. Unknown checks fail explicitly

```text
runtime-policy pass != scientific validity
runtime-policy pass != peer review
runtime-policy pass != evidence credibility
```

## Claim verification

`core/claim_audit.py` emits

```text
claim-audits/<run>.claim-audit.json
epistemic-pipeline/claim-verification
```

Each claim may retain

```text
claim identity
source refs
evidence refs / relations
internal-consistency observation
cross-source observation
conflicts
initial heuristic score
final heuristic score
audit state
assertion / observation basis
```

Descriptive states remain deliberately weak

```text
indexed_only
evidence_bound
structurally_checked
conflict_recorded
structurally_checked_with_conflict
```

They are not accepted/rejected scientific-review decisions

## Assertion / observation basis

Audit fields record how they entered the record

```text
structured-analyze-output
structured-verify-output
structured-state-output
provider-adapter-reported
synthetic-fixture-runtime
runtime-harness-state
caller-declared
runtime-observed-local-filesystem
```

Examples

```text
claim/source/evidence refs -> structured analyze output
consistency/conflicts      -> structured verify output
heuristic scores           -> structured state output
provider metadata          -> provider adapter report
human review               -> caller declaration when supplied
```

```text
assertion basis != correctness
structured-verify-output != external scientific verification
provider-adapter-reported != vendor certification
```

The process-disclosure path records `automatic_ai_detection_used: false`. The repository does not infer AI authorship/use from output prose

## Dimensional claim audit coverage

`claim-verification` reports separate counts/ratios for indexed claims carrying

```text
source refs
evidence refs
internal-consistency observations
cross-source observations
conflicts
initial heuristic scores
final heuristic scores
```

Example

```text
evidence_refs_ratio = 0.80
```

means 80% of indexed claims carry at least one evidence reference in structured run output

It does not mean 80% correctness, evidence sufficiency, provenance soundness, or probability of truth

```json
{"aggregate_score": null}
```

The repository measures only the coverage dimensions it can actually compute. It does not claim provenance soundness

## Claim transfer

`core/claim_transfer.py` emits

```text
epistemic-pipeline/claim-transfer
```

It selects existing claim records from a valid `epistemic-pipeline/claim-verification` sidecar and preserves bounded downstream context

```text
source refs
evidence refs / relations
internal / cross-source observations
conflicts
initial / final heuristic scores
audit state
```

Requested missing claim IDs fail explicitly rather than being fabricated

Transfer constraints preserve

```text
scientific_validity_inherited: false
evidence_sufficiency_inherited: false
peer_review_inherited: false
conflicts_must_remain_visible: true
heuristic_scores_must_retain_non_probability_semantics: true
```

```text
claim transfer != acceptance
inheritance != validation
evidence ref != evidence sufficiency
conflict visibility != conflict adjudication
```

## Heuristic score semantics

```text
score in [0,1] != calibrated probability
numerical convergence != certainty
score increase != probability increase
```

Initial and final scores remain observations with stage/basis metadata. An unfitted transform remains a transform, not probability calibration

## Trace, checkpoint, and PROV-aligned lineage

Trace fields may borrow selected OpenTelemetry GenAI naming, but the repository is not an OTel exporter and does not claim span compliance

The internal SHA-256 chain establishes linkage among currently present records only; it is not an externally anchored tamper-proof ledger

Checkpoint graph identity supports bounded resume/replay addressing. It does not prove external providers/tools will reproduce identical outputs

`core/provenance.py` uses W3C PROV concepts in project JSON

```text
PROV-aligned != PROV-O RDF conformance
lineage != truth
hash identity != semantic equivalence
```

## Evidence Envelope

`core/evidence_envelope.py` emits `epistemic-pipeline/evidence-envelope`

It references graph, trace, checkpoint, provenance, claim verification, claim index, process disclosure, optional upstream artifact/evidence refs, and the independent claim-transfer surface when supplied by downstream workflows

Upstream reference coverage remains dimensional

```text
reference_count
by_resolution
local_file_ratio
aggregate_score: null
```

```text
local resolution != source credibility
opaque URI != invalid evidence
reference coverage != evidence quality
```

The envelope stays compact and references separate audit artifacts rather than duplicating them into one proof object

## Provider disclosure

Base provider metadata is `provider-adapter-reported`; the synthetic fixture declares `synthetic-fixture-runtime`; no-provider state declares `runtime-harness-state`

Built-in MockProvider remains

```text
provider: epistemic-pipeline
model: null
version: null
mode: synthetic_fixture
external_model_call: false
```

No fake model/version is invented

```text
provider identity != output validity
provider metadata != AI-text detection
```

## Evidence-bearing CLI

The run-bundle CLI sends execution progress to stderr and emits one JSON receipt on stdout; redirect stdout to capture it without discarding progress. The receipt records the run status and evidence paths. The Python API keeps its existing behavior.

```bash
python3 core/run_bundle.py graphs/linear.yaml \
  --human-review partial \
  --upstream-artifact-ref ../auto-doc-engine/output/report.artifact.json \
  --upstream-evidence-ref ./inputs/source-evidence.json
```

Typical artifacts

```text
traces/<run>.jsonl
checkpoints/<run>/checkpoint.json
provenance/<run>.prov.json
claim-audits/<run>.claim-audit.json
evidence/<run>.evidence.json
```

A bounded claim transfer can be generated separately from an existing claim audit

```bash
python3 core/claim_transfer.py claim-audits/<run>.claim-audit.json \
  --claim-id claim-001 \
  --purpose downstream-figure \
  --output handoff/claim-transfer.json
```

## Daily / weekly / monthly maintenance

Maintenance is defined in [MAINTENANCE_CADENCE.md](docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md)

Current document authority is defined in [DOCUMENT_STATUS.md](docs/03-maintenance-and-audit/DOCUMENT_STATUS.md)

The closed August baseline is [STAGE_2026_08_MAINTENANCE.md](docs/03-maintenance-and-audit/history/STAGE_2026_08_MAINTENANCE.md)

```bash
python3 core/maintenance_cadence.py daily
python3 core/maintenance_cadence.py weekly
python3 core/maintenance_cadence.py monthly --as-of 2026-08-31
```

The scanner reports local structural maintenance evidence plus date-derived calendar/stage status

```text
window: 2026-08-24 -> 2026-08-31
calendar_month: calendar-month-close
stage: closed
```

Historical `docs/03-maintenance-and-audit/history/FOUR_DAY_CONSOLIDATION.md`, `FIVE_DAY_CONSOLIDATION.md`, and `SIX_DAY_CONSOLIDATION.md` remain historical snapshots rather than current contracts

## Stage-close research calibration

The 2026-08-24 → 2026-08-31 stage was calibrated against work on

- autonomous-science provenance and re-openable records
- transparent AI use / human oversight in scientific publishing
- artifact-centered claim-aware observability
- trajectory-to-evidence qualification
- evidence-bounded claim review
- end-to-end scientific-agent consistency
- claim-level auditability separating provenance coverage, soundness, contradiction transparency, and audit effort
- Praxist-style solution/evidence lineage
- ReproAgent-style persistent contracts
- long-horizon research phase behavior and regime-aware re-validation
- ScienceFlow-style persistent research segments and recovery
- process-level long-horizon evaluation beyond final scores
- durable project-state / reviewed-route patterns in persistent agent runtimes

Borrowed: explicit audit objects, dimensional coverage, contradiction visibility, persistent constraints, process segmentation, and evidence-bounded qualification

Not claimed: provenance soundness, universal scientific-review verdicts, citation correctness, calibrated truth probability, peer review, or independent reproduction

See [FRONTIER_ALIGNMENT.md](docs/03-maintenance-and-audit/history/FRONTIER_ALIGNMENT.md)

## Cross-repository handoff

```text
auto-doc-engine/artifact-record
auto-doc-engine/artifact-lineage
        ↓
epistemic-pipeline/claim-verification
epistemic-pipeline/claim-transfer
epistemic-pipeline/evidence-envelope
        ↓
sci-render-kit/figure-claim-audit
sci-render-kit/figure-evidence
sci-render-kit/communication-transfer
```

Repositories remain loosely coupled through files/references and no scientific validity is inherited through transfer

### 长期数据与出版身份 / Longitudinal data and publication identity

**中文**：本仓核心是有证据边界的研究状态机，而不是事实判定器；研究执行应从 `MANIFEST.yaml` 和具体运行模块追溯输入、状态变化、claim／evidence 关系、checkpoint、异常与实际测试；Daily／Weekly／Monthly 是阶段研究层，首页只能引用其已存在的 canonical 记录；当前 `main` 是持续演进状态，冻结 GitHub Release 和 Zenodo 版本 DOI 对应各自发行快照；concept DOI `10.5281/zenodo.22791463` 代表软件家族，不代表当前所有源文件已归档，也不保证研究结论正确

**English**: This repository implements evidence-aware research state machines, not a truth oracle. Trace actual inputs, transitions, claim/evidence relationships, checkpoints, failures and tests through `MANIFEST.yaml` and the owning runtime. Daily/Weekly/Monthly records form a separate research-stage layer; this README points to canonical evidence rather than creating it. Live `main` evolves, whereas GitHub releases and Zenodo version DOIs identify frozen releases. Concept DOI `10.5281/zenodo.22791463` identifies the software family, not current source bytes or validated research conclusions

### Longitudinal evidence contract / 长期研究数据与阶段展示

**中文**：本仓的 state-machine trace、checkpoint、claim/evidence 关系、verification report 和维护阶段数据是不同身份，不能只凭某个状态名或成功退出码断言科研结论有效；长期展示必须回溯到 source／claim ID、输入 revision、运行配置、trace/checkpoint 身份、实际验证状态、失败与未知项；历史 Stage 记录、Daily/Weekly/Monthly 的覆盖区间和本次 GitHub `main` 不能混作同一快照

**English**: State-machine traces, checkpoints, claim/evidence relations, verification reports, and maintenance stages have separate identities. A success code or state label cannot certify scientific validity. Longitudinal views should link source/claim IDs, input revision, runtime policy, trace/checkpoint identity, actual verification result, failures and unknowns. Historical stage records, Daily/Weekly/Monthly coverage, and current `main` are not the same snapshot

## Reproducibility semantics

- **R0 Traceable** — source/artifact identity locatable
- **R1 Replay-addressable** — intended inputs/config/run identity locatable
- **R2 Environment-bounded** — relevant environment/dependency assumptions recorded
- **R3 Reproduced** — genuinely separate rerun + declared comparison

No trace/checkpoint/provenance/claim audit/claim transfer/envelope/maintenance baseline self-awards R3

## Scientific-integrity boundaries

```text
Provenance != Truth
Assertion basis != correctness
Audit coverage != scientific validity
Coverage ratio != probability
Claim indexing != truth adjudication
Claim verification record != scientific verdict
Claim transfer != acceptance
Evidence ref != evidence sufficiency
Conflict absent != corroboration
Provider identity != output validity
Human review != peer review
Runtime-policy success != scientific validation
Convergence != certainty
Maintenance clean != scientific validity
Calendar-month close != reproduction
```

## Governance boundary

GitHub Actions, CI, CodeQL, dependency bots, branch-protection assumptions, and merge gates remain outside this research architecture. Local/manual checks are optional maintenance aids; test execution is not the completion criterion for this stage-close reconciliation

## Archived checkpoint — 2026-10-14

[v2026.10-fourteen-day-evidence-checkpoint](https://github.com/lostlight530/epistemic-pipeline/releases/tag/v2026.10-fourteen-day-evidence-checkpoint) is archived as [10.5281/zenodo.23365517](https://doi.org/10.5281/zenodo.23365517). For the software-family concept DOI, earlier versions and exact-checkpoint citation, see [Release and Archival Policy](RELEASE_POLICY.md).

## Global interoperability verification

The optional Python 3.13 distribution snapshot is recorded in `requirements-python313.txt`; run `python scripts/check_python_environment.py` for a revision-specific JSON version check, and `make test` for current local test contracts. Neither the version snapshot nor test source is a result from an unobserved execution

See [Interoperability Verification](docs/02-examples-and-contracts/INTEROPERABILITY_VERIFICATION.md) for current producer/consumer fixture semantics, CodeMeta 4 migration, external standards and explicit scientific/reproducibility boundaries
