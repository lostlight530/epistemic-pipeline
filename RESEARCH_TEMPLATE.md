# Research Template / 科研记录模板

Status: prospective research-record template
Scope: new research records only; durable open-research method is owned by `OPEN_RESEARCH.md`

## Language policy / 语言政策

English is the canonical/default language of this template. Chinese labels and guidance are provided for accessibility. If bilingual wording diverges, the English instruction governs; repository-native contracts remain authoritative over this template.

英文为本模板的默认与规范语言；中文标签与说明用于辅助理解；若双语表述出现差异，以英文说明为准；仓库原生 contract 对本模板始终具有更高权威；

Historical records are not rewritten by this template

## Repository positioning boundary / 仓库定位边界

Canonical repository positioning:
> Evidence-aware state-machine research workflow software for explicit state transitions, runtime policies, bounded heuristic propagation, provenance, claim audit, checkpointing, and portable evidence handoff

Primary research domains:
research workflows; state machines; evidence provenance; knowledge representation; agent systems

Explicit non-goals / disallowed interpretations:
truth oracle; calibrated probability system; autonomous scientist; generic ETL pipeline; scientific-verdict engine

This repository defines its own research identity through current repository contracts, implementation, methodology, and maintained metadata

```text
External Classification != Repository Identity
Inferred Topic != Canonical Research Domain
Keyword Match != Project Purpose
Indexing Ontology != Repository Architecture
Scholarly Graph Representation != Repository Self-Definition
```

External systems such as Zenodo, DataCite, OpenAlex, OpenAIRE, search engines, citation indexes, or automated classifiers are downstream representations
They may be recorded as observations but never silently redefine this repository

Public research scope and workflow roles are described in [OPEN_RESEARCH.md](OPEN_RESEARCH.md). Existing canonical positioning and repository-native research workflows remain intact.

### External classification check

Optional: complete this check only when the study concerns repository positioning or publication metadata. For other studies, omit this section or record NOT_APPLICABLE; do not run a downstream classifier merely to fill the template.

- Channel / platform:
- Observed classification:
- Observation time:
- Compared against canonical positioning:
- Check status: RUN / NOT_RUN
- Alignment (only when RUN): ALIGNED / PARTIALLY_ALIGNED / MISCLASSIFIED / CLASSIFIER_NOISE
- Required repository change: NONE unless a verified defect exists in repository-owned positioning or metadata
- External classification alone does not justify changing repository identity
- Downstream correction candidate:

A downstream misclassification is evidence about the classifier or metadata projection, not evidence that the repository should change research identity

## Research identity / 研究身份

- Research record ID:
- Record type: Daily / Weekly-derived / Monthly-derived / Special / Experiment / Other
- Logical date or period:
- Actual execution date:
- Execution window:
- Record provenance:
- Base revision:
- Observed branch/ref snapshot:
- Research object identity:
- Evidence/source identity:
- Runtime/environment identity:
- Current-state cutoff:
- Prior related record:

Use `UNKNOWN`, `NOT_APPLICABLE`, `NOT_EXECUTED`, or `NOT_OBSERVED` instead of inference from neighboring fields

## Research question / 研究问题

State one question that can be contradicted by evidence

## Falsifiable hypothesis or judgment under test / 可证伪假设

- Proposed explanation:
- Support condition:
- Falsifier:

### 来源与阶段可复核字段 / Source and stage provenance fields

- 中文：标明输入数据版本、Git revision、claim ID、provider／policy、执行时点、checkpoint、证据独立性、状态机失败、未执行步骤和阶段周期，原始观察不得替换成派生判断；归档引文区分软件 concept DOI 与具体 version DOI
- English: Record input version, Git revision, claim ID, provider/policy, execution time, checkpoint, evidence independence, transition failure, unexecuted steps and reporting period. Do not replace raw observations with derived judgment; distinguish software concept DOI from the specific version DOI when citing an archive

### Longitudinal observation identity / 长期观测身份

- **中文**：填写 canonical 研究／维护周期、源 Git SHA、claim/evidence ID、trace/checkpoint、数据取得时点、执行条件、原始和派生统计分母、未执行／失败／冲突状态，区分软件 concept DOI、归档 version DOI 与本次验证的原始证据
- **English**: Record canonical research/maintenance period, source Git SHA, claim/evidence ID, trace/checkpoint, retrieval time, execution conditions, raw/derived denominator, and NOT_EXECUTED/FAILED/CONFLICT state. Keep software concept DOI, archival version DOI and actual verification evidence separate

## Evidence or source basis / 证据基础

For each material source or input record identity, authority, time, supported proposition, limitation, and independence where relevant

Repository publication, DOI presence, index inclusion, or classifier labels do not create scientific validity by themselves

## Identity boundary / 身份边界

List identities that must not collapse in this study, such as object, source, dataset, configuration, run, Git ref, store, target, evaluator, timestamp, or version

## Controls / 控制条件

- Held constant:
- Changed:
- Baseline:
- Known confounders:

## Trial or bounded evidence procedure / 实验或有界证据过程

Describe exactly what was executed or inspected

If no execution occurred, say so explicitly

## Raw observations / 原始观测

Record direct observations only

```text
raw observation != interpretation
source existence != source truth
checker present != checker executed
checker pass != scientific truth
```

## Counterexample / 反例检查

Attempt at least one condition that would break the preferred interpretation
If not executable, record why

## Interpretation / 解释

Separate verified facts, evidence-based inference, and unknowns

## Provisional conclusion / 暂时结论

Allowed states include
- OBSERVATION
- CANDIDATE
- FINDING where repository-specific thresholds are satisfied
- NO_CONCLUSION
- UNKNOWN
- PARTIAL
- DEGRADED
- REFUTED
- INVALIDATED

Do not manufacture a positive conclusion for cadence completeness

## Research increment / 研究增量

Record only what this study actually added
- new evidence
- new counterexample
- narrower boundary
- reusable case
- corrected interpretation
- invalidated claim
- new uncertainty
- NONE

Research activity itself does not imply implementation, validation, reproduction, adoption, or impact

## Retest condition / 复验条件

State what must change, what must remain fixed, and what stronger evidence would alter the conclusion

Existing frontier-research Stage and Part records continue to use [their native specification](maintenance/frontier-research/FIRST_BATCH_SPECIFICATION.md), [Stage Brief template](maintenance/frontier-research/STAGE_BRIEF_TEMPLATE.md), and [Research Part template](maintenance/frontier-research/RESEARCH_PART_TEMPLATE.md). The root research template is supplementary for bounded studies without a more specific native template. It does not replace these contracts or require rewriting existing records.
## Repository-specific research surfaces
Record when relevant
- claim under test and claim identity
- evidence set and source identity
- graph/state-machine identity
- state transition and runtime policy
- provider or fixture assertion basis
- trace and checkpoint identity
- provenance record
- claim-audit observation
- conflict and identity ambiguity
- claim-transfer or evidence-envelope boundary

`claim indexed != claim true`
`evidence linked != evidence sufficient`
`heuristic score != probability`
`claim transfer != acceptance`

## Permanent separation rules

```text
research record != capability claim
repository self-definition != external ontology assignment
current truth != historical truth
publication != validation
usage != adoption
citation != reproduction
metadata consistency != scientific correctness
```

This template complements repository-native METHOD, METHODOLOGY, SOP, evidence contracts, and executable checks
When a repository-specific contract is stricter, the stricter repository-specific rule wins

## Reproduction and artifact handoff / 复验与产物交接

Complete when this record produces a reusable artifact or reports a rerun; otherwise use `NOT_APPLICABLE`. Keep the comparison criterion explicit before interpreting a rerun.

- Object and resolved revision:
- Archival anchor, when available: software-family concept DOI and exact version DOI recorded separately
- Input and environment references:
- Procedure or command actually executed:
- Comparison criterion and expected observable:
- Produced artifact references and byte hashes, where applicable:
- Observed comparison result and unresolved differences:
- Verification scope and role / 核验范围与角色: producer readback, separate review or independent replay; name the exact revision and assessed claim or evidence envelope, trace/checkpoint and effect receipt where applicable / 声明或证据封套、轨迹或检查点及适用的效果回执
- Untested assumptions and independent acceptance status / 未测前提与独立验收状态: identify the public receipt when available; otherwise report `NOT_EXECUTED` or `UNKNOWN` as applicable

Run artifacts: identify graph/input configuration, runtime policy, run/checkpoint identity and the evidence envelope when produced.

Link the supporting record or artifact for any reported rerun. A prepared command or matching metadata alone is not an executed reproduction. Preserve earlier observations when recording a later comparison.
