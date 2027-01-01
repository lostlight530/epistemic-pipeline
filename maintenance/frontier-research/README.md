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

Read this as a guide to the recorded research, not a list of repository releases or independent reproductions. A–K link to their archived syntheses; L now links to the post-calendar partial synthesis, with its original brief retained. The 35 historical monthly reconstructions through November and the open December month-to-date record, source registers, reviews, and cross-year syntheses remain separately dated in the [longitudinal index](LONGITUDINAL_INDEX.md)

这是研究脉络导读，不是本仓发布日志，也不代表独立复现实验。A–K 指向已归档的综合，L 指向跨年后有边界的综合，原简报保留；截至 11 月的 35 份月度重建、选源、评审和跨年综合在[纵向索引](LONGITUDINAL_INDEX.md)保留各自日期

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
| [L · 2026-Q4](stage-l-2026-q4/STAGE_SYNTHESIS.md) | Approval compaction, invocation identity and effect receipts / 审批压缩、调用身份与效果回执 | Calendar closed; bounded documentary partial / 日历关闭，研究仍有边界 |

## How the evidence question evolved / 证据问题如何演进

### Before the repository: research objects and method, not personal execution

The earliest period in the A–L corpus is January 2024. Its background is older: the [W3C PROV-DM Recommendation of 2013](https://www.w3.org/TR/2013/REC-prov-dm-20130430/) distinguishes the entities, activities and agents involved in producing an object. That supplies a language for tracing derivation, not a scientific verdict about the derived object. [RAGTruth v1](https://arxiv.org/abs/2401.00396v1) was submitted on 2023-12-31 UTC and studied in the January 2024 evidence window: even when an answer has retrieved context, individual statements can be unsupported or contradictory relative to it. These are external research objects, not earlier runs of Epistemic Pipeline.

本仓最早可核定的代码起点是 [2026-06-19 初始提交](https://github.com/lostlight530/epistemic-pipeline/commit/f49b5a3e49f58f16d20a031c2effe05532f540e9)，2024、2025 及 2026 年建仓前的时间是外部文献与版本对象的发生期，不是维护者当时已运行本仓的证据。阶段 A–D 的简报实际始建于 2026-09-21 至 23，E–H 始建于 09-24 至 27，I–L 体系于 10-19 写入；[2025 年度综合纳入 H](https://github.com/lostlight530/epistemic-pipeline/commit/d52cd2cccee778073f60339a2368f1903bba915e) 和 [I–L、2026 迄今研究](https://github.com/lostlight530/epistemic-pipeline/commit/cdc0df181bd98976b3af0218c5fdd56ca10776eb) 都有自己的实际提交日期。季度组织研究问题，不是定时维护的执行频率

### 2024 · From a measurement to its conditions

Stage A asks what an evaluation actually supports. TrustLLM's separate dimensions, RAGTruth's annotation evidence, and Chatbot Arena's preference comparisons describe different objects; their results cannot be pooled as one measure of truth. Stage B makes the measurement instrument itself variable: RULER varies effective long-context capability, WMDP's revised data changes the benchmark object, and ConStat estimates contamination using performance differences rather than showing the actual training history. MMLU-Pro and LiveBench address different reasons why a previous measurement may be insufficient: difficulty and changing question vintages. Stage C then separates the evaluator from the evaluated model. The LiveBench refresh sequence, CodeJudge-Eval's revised study and the MMLU-Redux issue show that data, evaluator and configuration identity matter even if a familiar benchmark name survives. Stage D combines these distinctions in a bounded measurement contract: SimpleQA addresses a specific factuality task, FrontierMath difficult mathematical problems, and FACTS Grounding a source-context and judge protocol. Together they motivate retaining the measurement's object, version, conditions, evaluator and reference uncertainty when a result is reused.

从 A 的证据封套，到 B 的能力条件与改版，C 的评估者权限和数据批次，再到 D 对事实性、难度、时效及裁判的分辨，研究对象从「一个输出是否正确」扩大为「哪一个测量在什么条件下支持哪个结论」。[2024 年综合](longitudinal/LONGITUDINAL_SYNTHESIS_2024.md) 保留各基准的不同量尺与来源，证据封套应随评价对象改变，而不是为跨任务比较抽取无条件的单一分数

### 2025 · From the final answer to the process that produced it

The next four Stages move the unit of observation beyond a scored answer. E compares Humanity’s Last Exam, SWE-Lancer and QuestBench: task difficulty, repository/environment identity and information acquisition are not interchangeable. In particular, an underspecified task may require clarification before an outcome has meaning. F studies PaperBench, Terminal-Bench and τ²-Bench, where reproduction rubrics, executable tests and a second actor's changes to a shared environment affect what an execution receipt establishes. G adds adversarial policies, multi-tool plans and long-horizon partial observability in Agent Red Teaming, LiveMCP-101 and UltraHorizon. H's TRAJECT-Bench, CostBench and MCPAgentBench expose trajectory correctness, changing action costs and the specific available toolset. A final outcome can mask a wrong intermediate action, and an observed tool action does not by itself establish why it was selected.

E–H 的递进将证据从静态题目扩展到任务所需信息、行动轨迹、环境及参与者。一个工具可用并不说明它已经执行，一段执行轨迹也不自动赋予接收方接受结果的依据。[2025 年度综合](longitudinal/LONGITUDINAL_SYNTHESIS_2025.md) 和 [2024–2025 跨年研究](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q4.md) 因此保留任务、测试、评估者和环境的身份。这些研究解释为何本仓后来的证据交付不能只保留一个 score 或最终回答；它们不是关于本仓在 2025 年已实现某功能的陈述

### 2026 · From the execution state to a receiving claim

Stages I and J compare selected official Agents SDK releases rather than benchmark scores. I records approval, resume and rejection events; J studies sandbox handles, schema and input guardrails. In K, the [MCP 2026-07-28 specification version](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28) and Agents SDK release identities distinguish the tool contract from its implementation. L examines a narrower question through December: the identity of a request does not settle the state of an external effect, and a later retained-history read may be shorter than the earlier response. Its [L2 predicate/observation analysis](stage-l-2026-q4/L2_DECEMBER_AUTHORITY_EFFECT_AND_RETAINED_STATE.md) maintains those distinctions against the four selected December release objects and their source examples. On December 30, [2026 YTD](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-12-30.md) and [2024→2026 YTD](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-12-30.md) joined the documented questions without combining their performance metrics. The last selected L source cut is December 27; December 30 is an analytical readback, and this December 31 navigation leaves L and the natural month open.

I–L 改变了取证对象：从基准与任务轨迹转为可定位的官方发布、协议版本、代码与测试案例。审批记录、调用关联、终止状态和目标方效果各自提供不同证据，版本说明不等于实际状态转移。L 的开放研究继续到已选源边界，不与日度独立 A1/A2 的来源保管或 D 系列周期审计混为同一科研项目

### The repository's own development: from state machine to portable evidence

The independent engineering chronology starts in June 2026, in parallel with the later literature reconstruction and before the selected A–L research method was instantiated.

| Actual implementation period | Development problem and retained evidence |
| --- | --- |
| June 19–27 | [Founding tree](https://github.com/lostlight530/epistemic-pipeline/tree/f49b5a3e49f58f16d20a031c2effe05532f540e9) describes a state-machine alternative to a fixed pipeline: states, declarative roles and dynamically ordered dependencies. [PR #1](https://github.com/lostlight530/epistemic-pipeline/pull/1), [#2](https://github.com/lostlight530/epistemic-pipeline/pull/2), [#3](https://github.com/lostlight530/epistemic-pipeline/pull/3) belong to the original engineering period; their narratives are calibrated in the [Jules correction record](../../docs/03-maintenance-and-audit/history/JULES_CORRECTION_RECORD.md). |
| August 2–20 | Experimental concepts expanded the original framing; [August 5 calibration](https://github.com/lostlight530/epistemic-pipeline/commit/516f496fe29907034e83326b11ec84fa87231c4f) explicitly distinguished implemented engine behavior from experimental roles, validators and gatekeeper; [PR #10](https://github.com/lostlight530/epistemic-pipeline/pull/10) and [#11](https://github.com/lostlight530/epistemic-pipeline/pull/11) record the subsequent engineering changes. |
| August 23–September 1 | [PR #14](https://github.com/lostlight530/epistemic-pipeline/pull/14) added the PROV-aligned run-bundle route; [#18](https://github.com/lostlight530/epistemic-pipeline/pull/18) added claim-audit disclosure; the [six-day consolidation](../../docs/03-maintenance-and-audit/history/SIX_DAY_CONSOLIDATION.md) and [post-stage repair](../POST_STAGE_REPAIR_2026_09_01.md) preserve the progression from traceable execution toward separate claim-level evidence and disclosure. |
| September–October | The first-batch research family organizes external evidence separately from the runtime's authority. [PR #165](https://github.com/lostlight530/epistemic-pipeline/pull/165) addressed transfer-output source clobber, and [#190](https://github.com/lostlight530/epistemic-pipeline/pull/190) records the later integrity repair. |
| November | [#219](https://github.com/lostlight530/epistemic-pipeline/pull/219) clarified omitted versus empty claim selection; [#256](https://github.com/lostlight530/epistemic-pipeline/pull/256) retained source-record identity ambiguity in the evidence envelope; [#261](https://github.com/lostlight530/epistemic-pipeline/pull/261) and [#279](https://github.com/lostlight530/epistemic-pipeline/pull/279) enforced source shapes rather than silently losing declared evidence. |
| December | [#376](https://github.com/lostlight530/epistemic-pipeline/pull/376) bound the transfer's parsed input and SHA-256 to the same captured bytes. The current [claim-transfer contract](../../docs/02-examples-and-contracts/CLAIM_TRANSFER_CONTRACT.md) and [claim-identity negative cases](../../docs/02-examples-and-contracts/CLAIM_IDENTITY_NEGATIVE_CASES.md) preserve the difference between claim identity, conflict, observation and acceptance. |

This chronology makes the relationship between the studies and the software concrete. Epistemic Pipeline can organize a dependency graph, record the executed state and evidence relations, and carry selected claim records with their actual source identity and ambiguity. The study of benchmark and agent evidence supplies questions that such records must make inspectable; it is not a lineage of external software integrated into the repository. The [current engine and evidence architecture](../../docs/01-source-and-explanation/ARCHITECTURE.md) and [cross-repository claim-transfer example](../../examples/claim_transfer.md) provide the practical reading path.

这条本仓原生工程史与 A–L 外部研究史的交集在于证据的表达：从 DAG 执行关系、来源活动和输出，扩展到 claim 身份、观测冲突、交付语义以及实际采集字节的绑定。它不是从一个模型分数推导科学真理的系统，也不是将历史论文中的所有机制集成到运行时；对接的价值在于保留接收方复核所需的对象关系，让后续使用者可以重新判断证据的适用范围

## Dated annual and cross-year synthesis route (2026-10-19)

Monthly reconstruction is a time-bounded evidence input. A quarterly Stage is a three-month research project containing issue-driven Research Parts, register/chart, synthesis, review and handoff; annual/cross-year synthesis integrates Stage findings rather than creating another Stage.

- [2025 annual longitudinal synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2025.md) — Stages E–H and twelve month reconstructions, `SOURCE_BOUNDED`.
- [2024 to 2025-Q4 longitudinal synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q4.md) — additive Stage H extension; preserve earlier 2024→2025-Q3 record.
- Neither artifact independently replays benchmarks, certifies a score nor closes 2026's native Stages. `Stage I NOT_EVIDENCED` was the inherited boundary at that earlier observation; the later native continuation below establishes the actual documentary presence.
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

## 2027 directory handoff / 2027 年目录承接

**Archive boundary / 历史归档边界:** [2026 year-end evidence snapshot](https://github.com/lostlight530/epistemic-pipeline/releases/tag/v2026.12-31-evidence-snapshot) is the fixed prior-year publication. Retain the A–L stage paths, source IDs, exact cutoff and evidence dispositions in the original records, including the [Stage L brief](stage-l-2026-q4/STAGE_BRIEF.md), [December reconstruction](stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md) and [2026 YTD synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-12-30.md). A new calendar year does not turn these records into FINAL research or establish a new Stage. The next native Stage owner and scope require the actual [native specification](FIRST_BATCH_SPECIFICATION.md) and eligible evidence, not an invented quarter folder

**Current routing / 新记录路径:** The established directories are already year-independent; retain them and use the actual logical date in new file identities

| Surface / 对象 | Existing canonical location / 现有规范路径 | 2027 rule / 承接规则 |
| --- | --- | --- |
| Independent A1/A2 | `maintenance/frontier-research/annotations/` | Use the existing `YYYY-MM-DD_A1_SOURCE_CONTENT_REVIEW.md`, month-start `YYYY-MM-DD_A1_MONTH_START_SOURCE_CONTENT.md`, and `YYYY-MM-DD_A2_MONTH_RELATIONS.md` forms only after corresponding work; reset the month-to-date evidence window without rewriting prior dates |
| D7/D10/D14/D30 | `maintenance/frontier-research/annotations/` | Keep distinct original audit identities, actual cutoffs and existing naming; no pre-created audit receipts |
| Native Stage/Part and longitudinal work | `maintenance/frontier-research/` and `longitudinal/` | Follow the native owner and eligible trigger; preserve A–L history and do not use a calendar handoff as a Stage synthesis |
| Historical corrections and audits | [historical-audits index](../../historical-audits/INDEX.md) | Preserve its numbered subject categories and add only actual dated corrections to their appropriate owner; no annual copy or move |

The December [A1](annotations/2026-12-31_A1_SOURCE_CONTENT_REVIEW.md), [A2](annotations/2026-12-31_A2_MONTH_RELATIONS.md) and [D30 AS_OF](annotations/2026-12-30_D30_PERIODIC_AS_OF.md) remain separate retained evidence. ISO W53 of 2026 spans the new-year boundary through 2027-01-03; this handoff neither splits that identity nor declares a weekly close

The January 1 [A1 month-start source carryover](annotations/2027-01-01_A1_MONTH_START_SOURCE_CONTENT.md) and [A2 relationship review](annotations/2027-01-01_A2_MONTH_RELATIONS.md) are now retained at their existing paths. They distinguish the empty January A1 primary window from the readback of December evidence; the A2 review follows the accepted A1. These records do not establish a new January native execution or a Stage synthesis

Read the [maintenance cadence](../../docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md), [independent operating bridge](../../docs/03-maintenance-and-audit/independent-gpt/README.md), [machine configuration](../cadence.yaml), and [date-aware scanner](../../core/maintenance_cadence.py) before actual maintenance. The scanner already determines calendar-month status using the supplied year and month; no year-specific code change or new schedule is necessary. This handoff records no execution or new claim/source identity, runtime authority and evidence handoff

中文：保留 2026 归档与既有 A–L 阶段、来源身份、时间截点；2027 使用原有日期化目录与研究归属，实际任务发生且满足合同后才形成新文件。保留 2026-W53 跨年窗口；不提前生成 2027 日度、周度、月度或阶段产物，不将目录承接、软件发布或后续修正视为 主张与来源身份、运行权限及证据交接 的新验证

## 2027-01-01 current closing routes

[Stage L partial documentary synthesis](stage-l-2026-q4/STAGE_SYNTHESIS.md) · [post-window register](stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md#2027-01-01-end-window-source-reconciliation) · [annual documentary assessment](longitudinal/LONGITUDINAL_SYNTHESIS_2026_2027-01-01.md). The former OPEN remarks above refer to their historical cutoffs. Calendar 2026 has closed; evidence remains bounded.

### Evidence expansions and corrections

The expansion files are source candidates, parallel-proposal reconciliation and dated reviewer ledger supplements, triggered by actual additional evidence, not a periodic task or automatic native admission. Preserve their original producer, event date and source coverage.

- [2026-10-19_AGENT_SDK_RETRYABILITY_SOURCE_CANDIDATE.md](annotations/expansion/2026-10-19_AGENT_SDK_RETRYABILITY_SOURCE_CANDIDATE.md)
- [2026-10-19_SECOND_PASS_RELEASE_EVIDENCE_CANDIDATES.md](annotations/expansion/2026-10-19_SECOND_PASS_RELEASE_EVIDENCE_CANDIDATES.md)
- [2026-10-19_STAGE_J_MCP_APPROVAL_SCHEMA_SOURCE_DELTA.md](annotations/expansion/2026-10-19_STAGE_J_MCP_APPROVAL_SCHEMA_SOURCE_DELTA.md)
- [stage-a-2024-q1_LEDGER.md](annotations/expansion/stage-a-2024-q1_LEDGER.md)
- [stage-b-2024-q2_LEDGER.md](annotations/expansion/stage-b-2024-q2_LEDGER.md)
- [stage-c-2024-q3_LEDGER.md](annotations/expansion/stage-c-2024-q3_LEDGER.md)
- [stage-g-2025-q3_LEDGER.md](annotations/expansion/stage-g-2025-q3_LEDGER.md)

Corrections record an actual factual, method or object-identity reconciliation; they are not routine daily research or historical overwrite.

- [2026-10-28_A1_A2_GIT_TREE_OBJECT_ID_ERRATUM.md](corrections/2026-10-28_A1_A2_GIT_TREE_OBJECT_ID_ERRATUM.md)
- [RECONCILIATION_2026-10-19_STAGE_I_TO_L.md](corrections/RECONCILIATION_2026-10-19_STAGE_I_TO_L.md)

## Directory entry points

[Independent annotations](annotations/README.md) · [additional source candidates](annotations/expansion/README.md) · [corrections](corrections/README.md) · [longitudinal synthesis](longitudinal/README.md). Each Stage directory has its own landing page explaining its subject, Parts and original review state. [Operational maintenance](../README.md) remains separate.
