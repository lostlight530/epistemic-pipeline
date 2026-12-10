# Open Research / 开放科研

Status: durable open-research production guide
Scope: repository-level research positioning, independent research-production method, scholarly-metadata boundaries, and semantic-drift governance

## Language policy / 语言政策

English is the canonical and default language for this open-research contract. Chinese text is provided as an accessibility and interpretation aid. If wording diverges, the English normative text governs; repository evidence and current owning contracts remain authoritative over both.

英文是本开放科研契约的默认与规范语言；中文用于辅助理解与可访问性；若中英文表述有差异，以英文规范文本为准；仓库事实与当前 owning contract 的权威仍高于任何翻译；


## Authority

This guide complements implementation, `MANIFEST.yaml`, architecture, runtime-policy, claim/evidence/transfer contracts, maintenance contracts, release policy, and historical evidence. It does not replace them.

```text
current repository truth
→ implementation / MANIFEST / claim-evidence contracts
→ OPEN_RESEARCH.md
→ RESEARCH_TEMPLATE.md
→ prospective research records
→ scholarly metadata / downstream indexes
```

A stricter repository-native contract wins.

## Canonical positioning

**Canonical Type:** Evidence-aware research-workflow and claim-provenance software

**One-line positioning:** Evidence-aware state-machine research workflow software for explicit state transitions, runtime policies, bounded heuristic propagation, provenance, claim audit, checkpointing, and portable evidence handoff

**Primary domains:** research workflows; state machines; evidence provenance; knowledge representation; agent systems

**Non-goals:** truth oracle; calibrated probability system; autonomous scientist; generic ETL pipeline; scientific-verdict engine

```text
External Classification != Repository Identity
Inferred Topic != Canonical Research Domain
Keyword Match != Project Purpose
Scholarly Graph Representation != Repository Self-Definition
```

## Research scope and workflows / 科研范围与工作流

Repository positioning follows its declared purpose, implemented or studied research objects, and applicable public contracts. Existing canonical positioning remains unchanged.

Repository-owned workflows may implement research methods and produce bounded observations. Their substantive research role remains intact; the execution mechanism alone does not establish a research domain or scientific validity.

仓库现有定位保持不变；自有工作流的科研作用保留，执行机制本身不构成研究领域或科学有效性的证明

## Independent research-production layer

Maintenance evidence, state-machine completion, and claim-audit output do not automatically constitute an independent research result. New research units should explicitly preserve question, falsifiability, evidence/source identity, graph/run/revision identity, executed procedure, raw observation, counterexample, bounded conclusion, research increment, and retest condition.

## Repository-specific method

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

A claim can be indexed, structurally checked, transferred, or scored without becoming scientifically true. Conflicts and identity ambiguity remain first-class evidence.

Existing frontier-research Stage and Part records continue to use [their native specification](maintenance/frontier-research/FIRST_BATCH_SPECIFICATION.md), [Stage Brief template](maintenance/frontier-research/STAGE_BRIEF_TEMPLATE.md), and [Research Part template](maintenance/frontier-research/RESEARCH_PART_TEMPLATE.md). The root research template is supplementary for bounded studies without a more specific native template. It does not replace these contracts or require rewriting existing records.
## Evidence and execution discipline

```text
claim indexed != claim true
evidence linked != evidence sufficient
structured verification != scientific verification
heuristic score != calibrated probability
claim transfer != acceptance
run completion != scientific validity
```

Unknown/unexecuted states stay explicit. Provider metadata and assertion basis remain source-bounded.

## Open-science file responsibilities

- `README.md` — public orientation.
- `OPEN_RESEARCH.md` — durable open-research method and positioning.
- `RESEARCH_TEMPLATE.md` — prospective bounded research-record template.
- `AUTHORS`, `LICENSE`, `CITATION.cff`, `codemeta.json` — authorship, reuse, citation/software metadata.
- `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md` — contribution/community/security governance.
- `RELEASE_POLICY.md` — release/archive semantics.
- `.github/ISSUE_TEMPLATE/**` and pull-request template — reviewable intake.

These support open research; they do not establish scientific validity.

### 研究数据、阶段展示与软件归档 / Research data, stage displays and software archives

**中文**：长期判断与阶段聚合必须能回溯到准确的 claim／source／run／checkpoint 身份、观测截止时间、图或状态机版本、覆盖区间和未决冲突；前端摘要或研究报告中的派生分数不应冒充原始观察，也不应凭 GitHub Release 或 DOI 推断某次 claim transfer 已独立验证；历史纠错保留原结论及其当时证据边界

**English**: Longitudinal judgments and stage aggregates must trace to exact claim/source/run/checkpoint identities, observation cutoff, graph or state-machine revision, coverage period and unresolved conflict. Derived scores in reports and displays are not raw observations; a GitHub release or DOI does not prove independent claim-transfer verification. Corrections preserve the source record's historical evidentiary limits

### Research-stage evidence versus publication / 科研阶段证据与软件出版

**中文**：原始执行／验证收据、聚合研究观察、历史维护快照、当前代码和软件归档是相互独立的层；每次阶段性统计需要保留数据来源、计算口径、时间窗口、Git 修订、未知／未执行状态和证据独立性；公开门户、CodeMeta、CFF 或 DOI 只提供定位与引用信息，不能替代原始科研过程，也不表示外部第三方复现

**English**: Raw execution/verification receipts, aggregated research observations, historical maintenance snapshots, current code and software archives are distinct layers. Stage metrics need source paths, denominators, observation windows, Git revision, unknown/unexecuted states and independence checks. Pages, CodeMeta, CFF and DOI describe publication or discovery identity; they do not replace experiments or independently reproduce results

## Scholarly metadata discipline

Preserve Canonical Type, One-line Positioning, Primary Domains, Non-goals, accurate structured subjects where supported, and 5–7 defining keywords before future metadata publication. Avoid classifier-facing marketing copy and keyword stuffing.

## Shadow classification

Candidate title + abstract/description may be checked against downstream topic/keyword inference.

```text
ALIGNED
PARTIALLY_ALIGNED
MISCLASSIFIED
CLASSIFIER_NOISE
```

Execution state is separately `RUN` or `NOT_RUN`. Repair owning metadata only for genuine upstream ambiguity; otherwise record classifier noise.

## Semantic drift audit

Compare canonical positioning with `CITATION.cff`, CodeMeta, archive/DOI metadata, OpenAIRE, and OpenAlex.

- **CANONICAL_DRIFT**
- **TRANSPORT_DRIFT**
- **DERIVATION_DRIFT**
- **VERSION_SKEW**

`DERIVATION_DRIFT != REPOSITORY_DEFECT`.

## History and correction

```text
CURRENT_STATE != TASK_TIME_STATE
LATER_SUCCESS != EARLIER_SUCCESS
PUBLICATION_IDENTITY != CURRENT_MAIN
RESEARCH_PRODUCTION != MAINTENANCE != PERIODIC_AUDIT
```

Preserve historical stage/maintenance records and correction chronology. Later availability does not rewrite earlier missing inputs or execution state.

## Contribution and review

Use `OPEN_RESEARCH.md` for research-method/positioning changes and `RESEARCH_TEMPLATE.md` for new research records. State claim identity, evidence set, run/graph/checkpoint identity, procedure actually executed, conflicts, unresolved ambiguity, and historical impact.

A reviewer may confirm a claim–source or trace–checkpoint link without rerunning the workflow or adjudicating evidence sufficiency. An independent acceptance statement must name the assessed claim or effect and any unresolved conflict; transfer and merge establish neither

审阅者可只核对声明与来源、轨迹与检查点的关联，不等于重跑工作流或判定证据充分。声称独立验收时须写明核验的声明或效果及未决冲突，移交和合并都不证明这些结果

## Permanent boundary

```text
research record != capability claim
publication != validation
usage != adoption
citation != reproduction
metadata consistency != scientific correctness
external indexing != repository self-definition
```


## 中文摘要

本文件定义仓库长期开放科研方法，并与 runtime policy、claim/evidence/provenance/transfer contract、maintenance 与历史记录分层；共同科研骨架要求研究问题、可证伪假设、证据/来源身份、固定 run/graph/revision 身份、实际执行程序、原始观测、反例检查、有界结论、研究增量与复验条件；

claim indexed、structured verification、heuristic score、claim transfer、run completion 都不能自动升级为科学真值、充分证据、概率、接受或科研有效性；

未来 scholarly metadata 保持 canonical type、one-line positioning、primary domains、non-goals、少量准确 subjects 与 5–7 个定义性 keywords；外部分类漂移只有在 upstream metadata 确有歧义时才修 owning layer，否则记录 classifier noise；
