# Frontier Research Documentation

**Repository:** `lostlight530/epistemic-pipeline`  
**Research layer:** longitudinal frontier research / non-normative to runtime  
**First-batch specification:** 2026-09-19  
**Default stage horizon:** one three-month research stage  
**Primary specification:** [FIRST_BATCH_SPECIFICATION.md](FIRST_BATCH_SPECIFICATION.md)

## Research, not a maintenance log

This directory contains research artifacts. Its purpose is to formulate questions, collect and discriminate evidence, preserve counterevidence, analyse change, synthesize findings, and support longitudinal interpretation.

The directory lives under `maintenance/` because frontier research must remain governable, dated, reviewable, and recoverable alongside repository maintenance. That location does **not** turn the contents into activity logs.

```text
research artifact != activity log
search record != research conclusion
source register != source-count metric
stage index != stage synthesis
stage close != final truth
```

No template has a target word count. Do not simplify a research structure merely to reduce tokens, file size, or review effort. Omit a section only when it is genuinely not applicable and state why.

## Repository research lens

This repository studies external research-engineering developments through: **claims, evidence, state transitions, provenance, uncertainty, verification, conflicts, transfer, evidence envelopes, and research-execution traceability.**

## First-batch document family

- [STAGE_BRIEF_TEMPLATE.md](STAGE_BRIEF_TEMPLATE.md) — research protocol / study design for a three-month stage
- [RESEARCH_PART_TEMPLATE.md](RESEARCH_PART_TEMPLATE.md) — one independently inspectable research question or bounded sub-study
- [SOURCE_OBJECT_REGISTER_TEMPLATE.md](SOURCE_OBJECT_REGISTER_TEMPLATE.md) — distinguishes research objects/events from the sources that report them
- [EVIDENCE_CHART_TEMPLATE.md](EVIDENCE_CHART_TEMPLATE.md) — structured extraction/charting across selected evidence
- [STAGE_SYNTHESIS_TEMPLATE.md](STAGE_SYNTHESIS_TEMPLATE.md) — whole-stage interpretation built from completed research parts
- [LONGITUDINAL_INDEX_TEMPLATE.md](LONGITUDINAL_INDEX_TEMPLATE.md) — chronology and routing across stages; not a research conclusion
- [LONGITUDINAL_SYNTHESIS_TEMPLATE.md](LONGITUDINAL_SYNTHESIS_TEMPLATE.md) — research across multiple stages
- [CORRECTION_RECONCILIATION_TEMPLATE.md](CORRECTION_RECONCILIATION_TEMPLATE.md) — forward correction without silent history rewrite
- [STAGE_HANDOFF_TEMPLATE.md](STAGE_HANDOFF_TEMPLATE.md) — bounded export to cross-repository/L3 synthesis without authority transfer
- [CONTRIBUTOR_STATEMENT_TEMPLATE.md](CONTRIBUTOR_STATEMENT_TEMPLATE.md) — research responsibility and contribution attribution separated from tool provenance
- [RESEARCH_REVIEW_TEMPLATE.md](RESEARCH_REVIEW_TEMPLATE.md) — method/evidence/synthesis review, including reviewer-independence status

## External method calibration

The first-batch specification was calibrated on 2026-09-19 against current public research-method guidance. These are informative precedents, not compliance claims:

- OSF Projects / Components — modular research organization and separately configurable components: https://help.osf.io/article/353-welcome-to-projects
- OSF preregistration/update guidance — timestamped plans and transparent later updates: https://help.osf.io/article/626-simplifying-the-preregistration-process and https://help.osf.io/article/330-welcome-to-registrations
- Cochrane Handbook Chapter 4 — planned searching, documented searches, source selection, and distinction between a study and multiple reports: https://training.cochrane.org/handbook/current/chapter-04
- PRISMA-Search (PRISMA-S) — reporting guidance for literature searches, including information sources, search strategies, limits, dates, and record-management transparency: https://www.prisma-statement.org/prisma-search
- PRISMA-ScR — explicit objectives, eligibility, sources, charting methods, results, limitations, and conclusions for scoping reviews: https://www.prisma-statement.org/scoping
- JBI Manual for Evidence Synthesis, Scoping Reviews — protocol, aligned questions/eligibility, searching, selection, extraction/charting, analysis, presentation, and summary: https://jbi-global-wiki.refined.site/space/MANUAL/355862497/10.%2BScoping%2Breviews%C2%A0
- W3C PROV — provenance as relations among entities, activities, and responsible agents: https://www.w3.org/TR/prov-overview/ and https://www.w3.org/TR/prov-primer/
- RO-Crate 1.3 — research-object metadata and provenance for creation/update actions: https://www.researchobject.org/ro-crate/specification/1.3/
- CRediT — contributor-role transparency; roles are contribution descriptors, not authorship rules: https://credit.niso.org/
- The Turing Way Research Compendia — keeping digital research parts together while separating methods/data/output and preserving a clear research structure: https://book.the-turing-way.org/reproducible-research/compendia/
- Cochrane living-review guidance — update frequency, update triggers, and method-review decisions should be explicit when a research product is maintained over time: https://www.cochrane.org/learn/courses-and-resources/interactive-learning/module-14-conducting-living-systematic-reviews

### Explicit non-claims

```text
three-month stage != external standard
this research family != PRISMA compliance
this research family != JBI scoping-review compliance
this research family != Cochrane systematic review
web search != exhaustive literature search
structured documentation != scientific validity
source count != evidence quality
```

## Repository-specific hard boundaries

- `claim indexed != claim true`
- `evidence linked != evidence sufficient`
- `heuristic score != probability`
- `runtime-policy pass != truth`
- `claim verification != scientific adjudication`
- `claim transfer != acceptance`
- `provider identity != output validity`
- `provenance != truth`

These remain in force in every retrospective, live, longitudinal, correction, handoff, and review artifact.

## Versioning rule

Every instantiated stage records the specification/template version it used. Later template improvements do not retroactively change the method used by an earlier stage. Substantive historical corrections are additive and use correction/reconciliation records.

See [FIRST_BATCH_SPECIFICATION.md](FIRST_BATCH_SPECIFICATION.md) for the complete artifact relationships, completion rules, and authority boundaries.

<a id="stage-research-history"></a>
## A–L research history / A–L 阶段研究脉络

Read this as a guide to the recorded research, not a list of repository releases or independent reproductions. A–K link to their archived syntheses; L links to the open brief. The 35 historical monthly reconstructions through November and the open December month-to-date record, source registers, reviews, and cross-year syntheses remain separately dated in the [longitudinal index](LONGITUDINAL_INDEX.md)

这是研究脉络导读，不是本仓发布日志，也不代表独立复现实验。A–K 指向已归档的综合，L 指向开放阶段简报；截至 11 月的 35 份月度重建、选源、评审和跨年综合在[纵向索引](LONGITUDINAL_INDEX.md)保留各自日期

| Stage / 阶段 | What it records / 记录重点 | Status / 状态 |
| --- | --- | --- |
| [A · 2024-Q1](stage-a-2024-q1/STAGE_SYNTHESIS.md) | Versioned evidence envelopes, conditional behavior and revision comparability / 可版本化证据封套、条件行为与改版可比性 | Archived synthesis / 已归档综合 |
| [B · 2024-Q2](stage-b-2024-q2/STAGE_SYNTHESIS.md) | Conditional capability, contamination and live refresh / 条件能力、数据污染与动态题库 | Archived synthesis / 已归档综合 |
| [C · 2024-Q3](stage-c-2024-q3/STAGE_SYNTHESIS.md) | Benchmark vintage, evaluator authority and configuration identity / 题库批次、评估权威与配置身份 | Archived synthesis / 已归档综合 |
| [D · 2024-Q4](stage-d-2024-q4/STAGE_SYNTHESIS.md) | Measurement scope, freshness, grounded answers and judge ensembles / 测量范围、时效、依据与多裁判 | Archived synthesis / 已归档综合 |
| [E · 2025-Q1](stage-e-2025-q1/STAGE_SYNTHESIS.md) | HLE, SWE-Lancer and QuestBench: task and grading identity / HLE、SWE-Lancer 与 QuestBench：任务及评分身份 | Archived synthesis / 已归档综合 |
| [F · 2025-Q2](stage-f-2025-q2/STAGE_SYNTHESIS.md) | PaperBench, Terminal-Bench and τ²-Bench execution evidence / PaperBench、Terminal-Bench 与 τ²-Bench 执行证据 | Archived synthesis / 已归档综合 |
| [G · 2025-Q3](stage-g-2025-q3/STAGE_SYNTHESIS.md) | Policy, tool orchestration and long-horizon trajectories / 策略、工具编排与长程轨迹 | Archived synthesis / 已归档综合 |
| [H · 2025-Q4](stage-h-2025-q4/STAGE_SYNTHESIS.md) | Trajectory correctness, dynamic cost and MCP evaluation environments / 轨迹正确性、动态成本与 MCP 评估环境 | Archived synthesis / 已归档综合 |
| [I · 2026-Q1](stage-i-2026-q1/STAGE_SYNTHESIS.md) | Agents SDK handoffs, approval, resume and rejection records / Agents SDK 交接、审批、恢复与拒绝记录 | Archived synthesis / 已归档综合 |
| [J · 2026-Q2](stage-j-2026-q2/STAGE_SYNTHESIS.md) | Sandbox snapshots, policy validation and input guardrails / 沙箱快照、策略核验与输入约束 | Archived synthesis / 已归档综合 |
| [K · 2026-Q3](stage-k-2026-q3/STAGE_SYNTHESIS.md) | MCP revision, tool orchestration and replay/approval boundaries / MCP 修订、工具编排及重放与审批边界 | Archived synthesis / 已归档综合 |
| [L · 2026-Q4](stage-l-2026-q4/STAGE_BRIEF.md) | Approval compaction, invocation identity and effect receipts / 审批压缩、调用身份与效果回执 | OPEN / 未到期 |

## Dated annual and cross-year synthesis route (2026-10-19)

Monthly reconstruction is a time-bounded evidence input. A quarterly Stage is a three-month research project containing issue-driven Research Parts, register/chart, synthesis, review and handoff; annual/cross-year synthesis integrates Stage findings rather than creating another Stage.

- [2025 annual longitudinal synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2025.md) — Stages E–H and twelve month reconstructions, `SOURCE_BOUNDED`.
- [2024 to 2025-Q4 longitudinal synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q4.md) — additive Stage H extension; preserve earlier 2024→2025-Q3 record.
- Neither artifact independently replays benchmarks, certifies a score nor closes 2026's native Stages. `Stage I NOT_EVIDENCED` remains the inherited boundary.
- The large `LONGITUDINAL_INDEX.md` is a separate A2-owned router/current-relation surface; it has not been rewritten as an annual research conclusion.

## Native 2026 research continuation (dated 2026-10-19)

Subject-specific Research Parts **within** each quarter remain distinct from monthly chronology and the annual/cross-year synthesis layers. Stage I/J/K are retrospective, `SOURCE_BOUNDED` native documentary research, not independent experiments; Stage L remains open for Q4; October 19 is the original selected-source cutoff, while later dated continuations retain their own cutoffs.

- [Stage I / 2026-Q1](stage-i-2026-q1/STAGE_SYNTHESIS.md) · [Stage J / 2026-Q2](stage-j-2026-q2/STAGE_SYNTHESIS.md) · [Stage K / 2026-Q3](stage-k-2026-q3/STAGE_SYNTHESIS.md)
- [Stage L / Q4 OPEN brief](stage-l-2026-q4/STAGE_BRIEF.md) · [October reconstruction](stage-l-2026-q4/MONTH_2026_10_RECONSTRUCTION.md) · [November retrospective / 11 月回顾](stage-l-2026-q4/MONTH_2026_11_RECONSTRUCTION.md) · [2024–2026 continuity / 跨年承接](stage-l-2026-q4/MONTH_2026_11_RECONSTRUCTION.md#longitudinal-continuity)
- [2026 year-to-date longitudinal synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-10-19.md)
- [2024 to 2026 year-to-date cross-year synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md)
- [2026-10-19 stage-registry/index reconciliation](corrections/RECONCILIATION_2026-10-19_STAGE_I_TO_L.md)

Earlier index assertions `Stage I NOT_EVIDENCED` are **historical observations at their own as-of time**; this dated research adds new native artifacts but does not retroactively claim previously executed Stage I runs. `Source release announcement != repository execution`, `same-producer review != independent validation`, `Q4 month != completed quarter`.

## December 10 frontier research update / 12 月 10 日前沿研究增量

Stage L is still `IN_PROGRESS / QUARTER_OPEN`. The [December 10 evidence extension](stage-l-2026-q4/EVIDENCE_CHART.md#december-10-evidence-extension--december-as-of) studies tool-call correlation versus effect acceptance using one additional versioned release and a historical provenance comparator. [Brief and method](stage-l-2026-q4/STAGE_BRIEF.md#december-10-successor-scope--december-as-of) · [Source identities](stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md#december-10-source-register-addendum--december-as-of) · [Documentary review](stage-l-2026-q4/RESEARCH_REVIEW.md#december-10-addendum-review--december-as-of)

12 月 10 日按实质证据补充，不另建月度文件或定时任务。10 月 19 日的原始选源和跨年综合、11 月回顾均保留各自时间窗；12 月尚未到期的时段不填写。当前仅支持“哪些记录可关联”，不支持“外部效果已发生”

## 2026 MCP tool-policy supplementary source record (2026-10-19)

- [Stage J additional official SDK release evidence](annotations/expansion/2026-10-19_STAGE_J_MCP_APPROVAL_SCHEMA_SOURCE_DELTA.md) — April callable approval and May tool-schema preservation as dated evidence candidates; original Stage J study and source IDs are not rewritten.

## 2026 documentary release and route audit (2026-10-19)

- [Stage I–L selected release/date and hierarchy audit](annotations/2026-10-19_STAGE_I_L_PRIMARY_RELEASE_AND_STRUCTURE_AUDIT.md) — 11/11 publisher-tag dates verified, 39/39 key research routes present, Stage L/YTD open, no changes to Stage A–H since the 2025 annual merge. Same-producer review; no benchmark rerun, independent proof or runtime PASS.

## 2026-10-26 current independent maintenance routing

The dated 2026-10-19 research and source-selection sections above remain historical as-of records; **they are not an assertion that Stage L ended on October 19**. For the latest merged October evidence custody, start with these existing owner files, not a newly invented Stage or a parallel research series:

- [2026-10-26 A1 — Stage A–L exact source custody](annotations/2026-10-26_A1_STAGE_SOURCE_CUSTODY.md) (merged [PR #171](https://github.com/lostlight530/epistemic-pipeline/pull/171)): **October 1–25** source/object inventory and inherited evidence boundaries.
- [2026-10-26 A2 — Stage month/source/runtime relation](annotations/2026-10-26_A2_STAGE_MONTH_RELATION.md) (merged [PR #172](https://github.com/lostlight530/epistemic-pipeline/pull/172)): **October 1–26**, after the ten-repository A1 merge barrier, including current source changes and explicit non-execution.

- The October calendar window and **Stage L / 2026-Q4 remain OPEN** on October 26. Stage transitions are trigger-/quarter-governed; do not create a daily Stage M or falsely seal the month.
- Original Stage research is attributed to its actual producer (Web GPT); Independent GPT A1/A2 are subsequent custody/relation layers, not native Stage reruns or independent scientific reproduction.
- `Git path exists` / `blob SHA matches` / `PR merged` / `checks ran` / `research claim validated` are different evidence predicates. The two linked maintenance records explicitly do **not** claim tests or scientific benchmark replay.
- Before a same-date maintenance write, inspect fresh `main`, open PRs and the exact owner path. If another agent has already merged the owner, verify it and report `NO_CHANGE_REQUIRED` instead of creating duplicate PRs; if a draft overlaps, coordinate before writing.
- Preserve October 19 source/review claims and older Stage artifacts as dated history. Any newly proven contradiction requires a forward correction with a source and a logical timestamp, never a retroactive author or quarter rewrite.

**Scope of this README update:** current navigation and collision-safe recovery only; no code, template, source register, stage synthesis, or underlying research result is changed.

## December 27 MTD navigation / 十二月迄今研究导航

[December 2026 month-to-date research](stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md) · [source register](stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md#december-27-successor-source-register) · [evidence chart](stage-l-2026-q4/EVIDENCE_CHART.md#december-27-comparison) · [review](stage-l-2026-q4/RESEARCH_REVIEW.md#december-27-documentary-self-review). 3 stable successor versions, actual date and cutoff retained separately; Stage L and December remain OPEN. The existing November retrospective and October cross-year synthesis retain their exact historical evidence scopes.


## 2026-12-30 YTD continuation route / 年度迄今研究准备

[2026 YTD through the retained December 27 source cutoff](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-12-30.md) is a new, source-bounded longitudinal interpretation using completed I–K and partial L context, not a quarter/year final. The October 19 YTD preserves its original cutoff. This current reading route does not declare Stage L synthesis, handoff, independent research acceptance or a new native execution.
