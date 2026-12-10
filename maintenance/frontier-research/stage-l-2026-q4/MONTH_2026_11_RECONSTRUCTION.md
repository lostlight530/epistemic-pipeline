# 2026 年 11 月｜全球研究证据如何追溯、关联与交接 / Global research evidence and provenance

## 时间与方法身份 / Time and method identity

- Repository / 仓库: `lostlight530/epistemic-pipeline`, Stage L / 2026-Q4
- Retrospective date / 实际重建日期: 2026-12-07, Asia/Shanghai. Historical window / 历史窗口: 2026-11-01 00:00 to 2026-12-01 00:00, Asia/Shanghai, end exclusive
- Scope / 范围: `SOURCE_BOUNDED / RETROSPECTIVE`. Selected first-parent merges, retained document blobs and original upstream release records; not an exhaustive scientific survey or prospective Stage execution. 选取第一父链合并、保留文档及上游原始发布记录，不是全面科学综述或当期 Stage 执行
- Local historical cut / 本仓截面: [`32a6b0847ac4e2d91cccf805ffdcdc6051e88781`](https://github.com/lostlight530/epistemic-pipeline/commit/32a6b0847ac4e2d91cccf805ffdcdc6051e88781), 2026-11-30 19:34:17 +08:00. Last visible first-parent position in the selected calendar window, not an all-day runner receipt. 此时间窗第一父链最后可见位置，不是全天执行回执
- Stage status / 阶段状态: `IN_PROGRESS / QUARTER_OPEN`. This narrative does not replace the [October reconstruction](MONTH_2026_10_RECONSTRUCTION.md), [Stage brief](STAGE_BRIEF.md) or the [original source register](SOURCE_OBJECT_REGISTER.md), and does not alter their source cutoffs. 本文与十月原稿、阶段说明及原始来源登记并列，不更改它们原有的来源截止线
- Editorial revision / 本次修订: `2026-12-10` (Asia/Shanghai); selected international original sources lead the narrative; repository history is comparison only / 国际公开一手来源为主，本仓历史仅作对照；不改变 11 月事件窗、10 月阶段登记或历史执行状态

## 全球证据与溯源 / Global evidence and provenance

### 11 月 11 日｜ELIXIR：工作流版本与一次执行是两个对象

[ELIXIR 数据管理手册](https://elixir-europe.github.io/ds-handbook/g-fair-computational-workflows)用 Nextflow 说明，登记或引用一个工作流版本，只标识可执行定义；要追溯某次产出，还须保存输入、参数、工具版本与输出。指南区分了 Workflow Run RO-Crate 等执行记录与工作流本身，并指出示例中的记录机制要显式启用。它是公开方法指南，不是本月发布的 RO-Crate 规范，也不证明指南所述机制在任意工作流上已开启

The [ELIXIR Data Stewardship Handbook](https://elixir-europe.github.io/ds-handbook/g-fair-computational-workflows) distinguishes a citable workflow version from an execution record tied to particular inputs, parameters, versions and outputs. Its Nextflow example needs explicit provenance capture. The guidance establishes what to collect, not evidence that a particular workflow collected it or that the resulting conclusion is true

### 11-24｜上游参照：发现时默认与实际调用要分开 / Upstream comparator: discovery defaults are not the call

- [OpenAI Agents Python v0.26.0](https://github.com/openai/openai-agents-python/releases/tag/v0.26.0)（2026-11-24 03:15:47 UTC）发布记录将 [MCP 单次调用元数据优先于发现阶段默认值](https://github.com/openai/openai-agents-python/commit/7f6f5ea075646ad13651fad96ac30b6e37da230b) 与 [会话历史保留脱敏边界](https://github.com/openai/openai-agents-python/commit/6f45b21d42bceb68dd5db397b95d4df575689d77) 列为修正；与十月 O11/S11 关注工具注解、未决审批与压缩相比，十一月可见的推进是：记录不仅要保留元数据，还要能区分默认值、覆盖值和最后进入哪个边界的数据
- [OpenAI Agents Python v0.26.0](https://github.com/openai/openai-agents-python/releases/tag/v0.26.0) reports that [per-call MCP metadata overrides discovery defaults](https://github.com/openai/openai-agents-python/commit/7f6f5ea075646ad13651fad96ac30b6e37da230b) and that [handoff redaction is preserved in session history](https://github.com/openai/openai-agents-python/commit/6f45b21d42bceb68dd5db397b95d4df575689d77). October O11/S11 concerned tool annotations and unresolved approval during compaction; the November comparison asks which values and data actually reach the relevant boundary
- Evidence status / 证据状态: `PUBLISHER_RELEASE_AND_LINKED_SOURCE`, one vendor family, no SDK tests run here. Different targets: MCP call metadata is not this repository's graph input, and neither determines claim truth. 同一发布者来源，不是独立复验，亦未引入 SDK 依赖；MCP 调用元数据不是本仓图输入，两者均不裁定命题真值
- Calendar control / 日期对照: upstream [v0.26.1](https://github.com/openai/openai-agents-python/releases/tag/v0.26.1) published 2026-11-30 18:53:08 UTC, i.e. 2026-12-01 02:53:08 in Shanghai, outside this narrative's November cut even though the UTC release label says November 30 / 上游 0.26.1 的 UTC 日期为 11 月 30 日，但在上海对应 12 月 1 日，不计入本月

### 11 月 25–26 日｜OpenAlex：将原始引文与图谱匹配分开

十月的 OpenAI Agents Python v0.24.0 已让工具注解和等待审批的状态成为研究对象。十一月 v0.26.0 继续追问：工具发现时的默认元数据与实际调用不一致，溯源到底该保存哪一个？答案是分开保存，下文保留确切版本与差分。另一条外部线来自 [OpenAlex 引用方法文档](https://help.openalex.org/data/works/citations/) 和[原始参考文献接口说明](https://help.openalex.org/data/works/references/)：有编号的引用与无编号的文本匹配走不同路径，低置信匹配可以留空；11 月 26 日起每日快照开始包含参考文献明细。一个匹配的边、原文引用行、来源给出的 DOI，是三种记录，不能以边覆盖原文，也不能把无匹配读成没引用

October's SDK case concerned tool annotations and pending approval. The November v0.26.0 case asks which metadata actually reached the call rather than which defaults discovery returned. [OpenAlex's citations methodology](https://help.openalex.org/data/works/citations/) and [reference-list documentation](https://help.openalex.org/data/works/references/) expose a parallel distinction: printed references, source identifiers, and graph matches are separate records. Low-confidence matches can stay unresolved, and the line-level data became available in daily snapshots on November 26. A matched citation is a graph claim, not proof that the cited work supports a proposition

这三件事没有共同运行，也不是相互复现。它们形成一条可对照的证据链：保存当时实际发生的输入与调用，保留可移交的来源对象，再单独记录后来生成的关系及未确认项。本仓封套保留多个来源状态与正文摘要，是对这个问题的本地例子，不是对外部系统的复跑验收

These are different systems and not independent replications of one another. Their common lesson is to retain original evidence, actual execution choices, and derived relationships separately. The repository envelope below is a local comparison, not a replay of any external system

## Longitudinal continuity

**2024 年至 2026 年 11 月 / 2024 to November 2026** · Added / 增补 `2026-12-10` Asia/Shanghai. This is a forward comparison against the [October 19 cross-year baseline](../longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md), not a change to its cutoff or a Stage L close / 接续十月十九日跨年截面，不改变原档截止点，不结算 L 阶段

**研究问题 / Question:** 一条结论经过工具、工作流或索引转手以后，哪些细节必须留下来，别人才能重新检查它？ / Which parts of a claim must survive transfer for someone else to challenge it?

**2024 · 检索到来源，不等于有证据支撑 / Retrieval is not support.** [RAGTruth](https://arxiv.org/abs/2401.00396)保留回答与引用上下文的细粒度人工标注，使读者可以定位具体不受支持或与材料矛盾的内容；[2024 年综述](../longitudinal/LONGITUDINAL_SYNTHESIS_2024.md)把此类评估的样本、标注与结论分成不同对象。检测到一处冲突和对整篇回答作真伪裁决不是同一件事

[RAGTruth](https://arxiv.org/abs/2401.00396) shows why a retrieved passage and support for an individual claim need separate records. Its annotations apply to the sampled answers and evaluation setting, not to every claim in a deployment

**2025 · 最终得分之外，还要看运行条件 / A score cannot reconstruct a trajectory.** [CostBench v1](https://arxiv.org/abs/2511.02734v1)让成本和环境变化进入重规划评估；[2025 年综述](../longitudinal/LONGITUDINAL_SYNTHESIS_2025.md)沿这条线区分终态、可选工具、过程约束和评价者。两次任务都完成，不能由此断定它们面对相同阻塞或作出相同决策

[CostBench v1](https://arxiv.org/abs/2511.02734v1) adds changing costs and replanning to the comparison. Equal completion status does not establish equal choices, available actions or costs. The benchmark's cost model does not measure real organizational spending

**2026 年 10→11 月 · 区分原记录与后来推导的关系 / Separate original records and derived relationships.** 十月保留工具注解与待审批状态；十一月 SDK 的单次调用参数、ELIXIR 的运行级记录和 OpenAlex 的引文匹配，把问题具体化：当时有哪些选择、哪次执行产生了什么，后来是谁按什么方法建立了关系。可用的反例是原文印有引用、图谱却无匹配；可以核对原文和索引状态，不能直接作出处不存在或论点失实的判断

October's annotations and pending approvals ask what state was available. November's SDK, workflow and indexing cases let us separately ask what was used, what was emitted and what a later transformation inferred. A printed but unmatched reference is a concrete counterexample to treating a missing graph edge as missing evidence in the source. No source here establishes independent acceptance of a claim or a replicated runtime result

跨期叙事追踪的是证据问题，不暗示这些外部项目彼此导致变化，也不代表全域普及 / This follows an evidence question across periods, not a causal chain between projects or a claim of field-wide adoption

## 本仓对照：证据移交与边界 / Repository comparison: evidence handoff and limits

### 11-05 → 11-12｜先给交接与失败可核验的边界 / Give handoff and failure observable boundaries

- 本仓 [#205](https://github.com/lostlight530/epistemic-pipeline/pull/205)（合并 `983d8dc60049a2931c3d6ee8b28ce7c258f4f621`）加入跨仓合约测试、运行失败注入测试、Python 3.13 环境版本核查与专业文档；结构交接覆盖引用与歧义保留；超时、瞬态重试、未知失败、检查点摘要不一致与旧检查点是分开的测试情形；这个设计没有把调用方超时解释为外部动作已终止，也没有把依赖版本快照等同于可独立重建的完整环境
- Repository [#205](https://github.com/lostlight530/epistemic-pipeline/pull/205) added cross-repo contract fixtures, runtime failure injection, a Python 3.13 version check and verification documentation. Reference and ambiguity can travel with a claim; timeout, transient retry, unknown failure and checkpoint rejection remain separate cases. A caller timeout does not establish that an external effect stopped, and a version inventory does not establish that another environment can be rebuilt byte for byte
- [#236](https://github.com/lostlight530/epistemic-pipeline/pull/236)（`fdfe837e027d0ee8e2ae8a1d2d2a796c150095ec`）之后给出独立发布规则及编辑约定，属仓库维护，不是 Runtime 功能上线或新的研究结果
- [#236](https://github.com/lostlight530/epistemic-pipeline/pull/236) subsequently added release policy and editing conventions; governance text establishes neither a new runtime capability nor a research result

### 11-15｜把同名、同源与冲突当作正经反例 / Treat duplicate names, shared origins and conflicts as counterexamples

- [#247](https://github.com/lostlight530/epistemic-pipeline/pull/247)（`cb981c884549ebf91d38185f544ab5e9d959900f`）把身份、证据与可移交信息拆开；多个状态可以使用同一个 `claim_id`，不同正文要保留各自摘要和起源；链接存在不代表证据充分；多条引用可以来自同一个原始来源；结构检查与冲突可以同时成立；移交不得把冲突或歧义裁定掉，字段覆盖率也不是科学质量分数
- [#247](https://github.com/lostlight530/epistemic-pipeline/pull/247) separated identity from evidence and transfer: the same `claim_id` can refer to different record bodies; multiple references may share one source; a structurally checked record can still contain conflict. Transfer preserves ambiguity and conflict, and field-presence coverage is not scientific quality
- [原始负例文件 / Original negative-case record](https://github.com/lostlight530/epistemic-pipeline/blob/cb981c884549ebf91d38185f544ab5e9d959900f/docs/02-examples-and-contracts/CLAIM_IDENTITY_NEGATIVE_CASES.md) 把当次范围限定为读源码，新增测试 `NOT_EXECUTED`、外部命题检验 `NOT_PERFORMED` / The negative-case record explicitly reports code reading, not new test executions or external proposition verification

### 11-19 → 11-20｜不要在封套或移交时把歧义抹平 / Preserve ambiguity through the envelope and handoff

- [#256](https://github.com/lostlight530/epistemic-pipeline/pull/256) 把 15 日的同名反例落实到证据封套：同一个 `claim_id` 可以来自多个状态、对应多份正文；保留来源状态和正文摘要集合，并且只在各自身份唯一时填写相应单值；[原始回归源码](https://github.com/lostlight530/epistemic-pipeline/blob/e3dc26ae5fb4eb4c5917059729239645c976d52b/tests/test_cross_repo_contract.py) 刻意使用两份不同正文复用同一 ID；保留歧义不是消解冲突
- [#256](https://github.com/lostlight530/epistemic-pipeline/pull/256) carried the Nov 15 counterexample into the evidence envelope: one `claim_id` can originate in several states and identify different bodies. Collections survive and singular fields are populated only when their corresponding identity is unique. The retained fixture uses two bodies with the same ID; preserving ambiguity is not adjudication
- [#261](https://github.com/lostlight530/epistemic-pipeline/pull/261) 又把边界放到接收方入口：错误的声明集合、空白 ID、非对象观测或非对象数组冲突显式报错，不将坏输入静默变成空传输或无冲突记录；这项防止信息丢失，不判断证据是否充分
- [#261](https://github.com/lostlight530/epistemic-pipeline/pull/261) then required the receiver to reject malformed claim collections, blank IDs and invalid observation or conflict shapes rather than silently report an empty or conflict-free transfer. The guarantee concerns preservation, not evidentiary sufficiency

### 11-26｜拒绝看起来成功的有损移交 / Reject apparently successful, lossy transfer

- [#279](https://github.com/lostlight530/epistemic-pipeline/pull/279) 延伸 20 日的检查：声明来源、正文摘要及证据引用等集合必须是非空字符串组成的数组（允许集合本身为空、缺省或为 null），已提供的歧义标记必须是布尔值；例如字符串 `"false"` 不能当作布尔值接受；[原始回归源码](https://github.com/lostlight530/epistemic-pipeline/blob/c1999a3fb9566745727680262cf519b84617d60f/tests/test_cross_repo_contract.py) 同时保留合法输入和畸形输入用例
- [#279](https://github.com/lostlight530/epistemic-pipeline/pull/279) extended that validation to origins, digests, references and ambiguity flags. Reference collections may be absent, null or arrays of nonempty strings; supplied flags must be Boolean, not strings like `"false"`. The November code and regression sources establish the contract and its designed test cases, not a new execution in this reconstruction or an external claim verification

### 11-30｜日历到点、审计交付与执行可分别核对 / Calendar metadata, audit delivery and execution are separately checkable

- [#289](https://github.com/lostlight530/epistemic-pipeline/pull/289) 早间维护对账核对配置的 27 个周度路径、筛读 10 篇有日期的一级维护文档；`calendar-month-close` 是日期分类，不等于月末已经执行完毕；原记录保留 `PARTIAL_VERIFIED`；原生检查器/CLI/完整套件的状态不因后续成功而回填
- Morning maintenance reconciliation [#289](https://github.com/lostlight530/epistemic-pipeline/pull/289) found 27 configured weekly paths and screened 10 dated first-level maintenance records. `calendar-month-close` is a date label, not an execution receipt. Its original `PARTIAL_VERIFIED` and unexecuted native checks remain unchanged
- [A1 #290](https://github.com/lostlight530/epistemic-pipeline/pull/290) 最终 +121；其合并后有 [A2 #291](https://github.com/lostlight530/epistemic-pipeline/pull/291) 最终 +117；A2 的 [11 月 30 日关系账本](https://github.com/lostlight530/epistemic-pipeline/blob/32a6b0847ac4e2d91cccf805ffdcdc6051e88781/maintenance/frontier-research/annotations/2026-11-30_A2_MONTH_RELATION.md) 的原始身份仍是 `OPEN / NOT_FINAL`，blob `4eebe43d03f7182188e6f36fe39f25c5f9dc774b`；[#294](https://github.com/lostlight530/epistemic-pipeline/pull/294) 和 [#296](https://github.com/lostlight530/epistemic-pipeline/pull/296) 之后为周期回执与有界验收补了导航，不能算作原 A1/A2 工作量或整月 D30 回执
- [A1 #290](https://github.com/lostlight530/epistemic-pipeline/pull/290) was delivered at +121 and followed by [A2 #291](https://github.com/lostlight530/epistemic-pipeline/pull/291) at +117. The original A2 retained its `OPEN / NOT_FINAL` identity. Later audit changes [#294](https://github.com/lostlight530/epistemic-pipeline/pull/294) and [#296](https://github.com/lostlight530/epistemic-pipeline/pull/296) add routing for delivery and scoped acceptance; they are not original A additions or a full-month D30 receipt
- [#295](https://github.com/lostlight530/epistemic-pipeline/pull/295)（`daf2fe6899cbf1101b6f5f1066d9a25d97bb58c6`）在工具封套中把 `ImportError` 与其他运行失败分开，补上“依赖不具备”这一可观察类别；能报告失败原因不代表成功执行，更不代表已形成科学证据
- [#295](https://github.com/lostlight530/epistemic-pipeline/pull/295) distinguished an unavailable dependency from other execution failures in its tool envelope. Being able to report why an action could not run is not evidence of a successful action or a scientific result

## 季度关系与复验条件 / Quarter relation and recheck conditions

- What strengthened / 真正增强: the examples of what to preserve (claim origin, conflicts, downstream limits and failure categories) became more concrete. November supplies an additional comparison for Stage L but is not an amendment to October's O11/S11 or an independent vendor source. 声明起源、冲突、移交边界与失败类别更具体，但不改写十月 O11/S11，也不增加独立发布者数量
- What stayed open / 仍然开放: no full-month native execution receipt, D30 completion, scientific claim validation or independently reproduced SDK behavior is established by this readback. 原生整月执行、D30 完成、命题科学验证和上游实际行为独立复现均未据此证实
- Retest / 复验: a verified handoff needs exact run revision, input snapshot identity, producing state and independent checks of contradictions and source support. A provenance hash can bind bytes to an observed run but cannot decide whether its propositions are true. 复验需要运行版本、输入快照身份、产出状态，以及对反证与来源支撑的独立核查；字节身份不是命题真值判据
- December engineering follow-up / 12 月工程后续: the [graph-input verification contract](../../../docs/02-examples-and-contracts/INTEROPERABILITY_VERIFICATION.md#图输入身份--graph-input-identity) records the current single-snapshot safeguard separately. Its regression is December execution, not a November observation or additional upstream evidence / 当下图输入单快照保护及其回归测试属于 12 月工程验证，不记作 11 月执行或补充上游独立数据
