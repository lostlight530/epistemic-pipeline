# L2 — Evidence sufficiency after interrupted or projected execution / 中断与投影下的证据充分性

## 0. Part identity

- **Repository:** `lostlight530/epistemic-pipeline`
- **Specification version:** `2026-09-19-first-batch`
- **Stage:** `L / 2026-Q4`
- **Part ID:** `L2`
- **Title:** Correlating an invocation, deciding its authority, and establishing its effect without losing uncertainty
- **Research design:** `TARGETED_EVIDENCE_SYNTHESIS + COMPARATIVE_TECHNICAL_STUDY`
- **Research window:** 2026-12-01 through the prior retained cutoff `2026-12-27T03:01:25.529Z`
- **Research performed/reconstructed on:** 2026-12-30 Asia/Shanghai (known-source retrieval 2026-12-29 UTC), against repository base `ce257a8de9d039a2fddbfc5f01f0b75eb859cebf`
- **Source cutoff:** the original December 27 selection cutoff above; later readback verifies fixed source identities, not a new event window
- **Coverage achieved:** `SOURCE_BOUNDED`
- **Status:** `IN_PROGRESS` (bounded documentary Part drafted for review); `MONTH_OPEN / QUARTER_OPEN`; no Stage completion

## 1. Research question and rationale

> Given a correlated invocation whose observable state may be projected, rejected, interrupted or overwritten, which assertions about authority, effect and retained evidence remain supportable, and which require a different observation surface?

The December reconstruction asks what changed in selected releases. This Part asks a different, relational question: whether the same observer's completed/failed marker can decide a receiving-side claim, and whether an earlier receipt can establish present evidence availability. It compares counterexamples as logical observation relations, rather than reporting another release timeline. The proposed classification is an analytic aid, not an executable policy or a new evidence-acceptance gate.

中文：本部分不是再次罗列十二月发行，而是把不同观察路径的身份、权限、业务效果与证据保留拆开分析；通过固定源码中的反例检验何种局部结果不能被提升为接收方结论

## 2. Scope and unit of analysis

Four existing Stage L selected stable version objects, O12 and O-D27-01/02/03, delimit the source set; no statistical denominator is defined. A constituent commit, distinct source file, declared test case, release-body statement, or another view of the same release is not another object or another independent experiment. The unit of the comparison is a *predicate–observation pairing* attached to one existing version object, not a count of real-world successful invocations.

## 3. Eligibility and selection criteria

### Include

- The four retained December releases and exact constituent commits relevant to the question
- Tagged source interfaces, source-defined examples and tests that expose an alternative to simplistic success/failure interpretation

### Exclude

- Other release versions, live service or field adoption claims, duplicated mirrors and additional post-cutoff events
- Tool-result text alone as proof of a receiver's accepted state, or hypothetical demonstrations as executed observations

### Hold / unresolved

- Independent source-family corroboration, SDK execution, replay under fault injection and cross-provider or persistent-server behavior
- Actual receiver acceptance, unique idempotency identity and availability of unobserved historical records

## 4. Discovery/search method actually executed

The existing [December chronology](MONTH_2026_12_RECONSTRUCTION.md) and [register](SOURCE_OBJECT_REGISTER.md#december-27-successor-source-register) supplied fixed candidates. This Part separately retrieved release records, tag refs, six constituent commit diffs, six commit-to-tag compare responses, and eight tagged source files; a subsequent documentary check reread those eight exact blobs and added the tagged cancelled-response test as a ninth file via public GitHub's API. It did not run a new discovery census.

| ID | Surface | Exact navigation | Executed at | Filters/limits | Coverage/reproducibility limitation |
| --- | --- | --- | --- | --- | --- |
| QL2-01 | GitHub release and tag | `GET /repos/openai/openai-agents-python/releases/tags/{tag}` and `/git/ref/tags/{tag}` | 2026-12-29 UTC / Dec 30 Shanghai | v0.27.0–v0.30.0 only | known-source readback; metadata can be mutable |
| QL2-02 | GitHub commit / comparison | `GET /repos/openai/openai-agents-python/commits/{sha}` and `/compare/{commit}...{resolved_tag_sha}?per_page=1` | same readback | six selected constituent commits; ancestry counters, not full compare-files enumeration | ancestry alone does not establish unchanged later files |
| QL2-03 | Tagged source files | file contents at exact resolved tag commits, retained blob SHA and path in the register | same readback | eight originally selected source/test/example paths plus one tagged test in the subsequent check | source inspection, not execution or independent reproduction |
| QL2-04 | Repository-native comparator | fixed `ce257a8de9d039a2fddbfc5f01f0b75eb859cebf` `core/claim_transfer.py`, `core/evidence_envelope.py`, named active claim contracts | same readback | documentary/source comparison only | no local runtime/contract audit or adoption claim |

## 5. Research-object and source selection

| Candidate/Object | Source(s) | Decision | Reason | Object identity/version note |
| --- | --- | --- | --- | --- |
| O12 | S12, S12a, S12b | INCLUDE | correlated event and opt-in trace projection | stable v0.27.0 |
| O-D27-01 | S-D27-01, constituent 6725 | INCLUDE | cancellation reply can be lost after remote handling | stable v0.28.0 |
| O-D27-02 | S-D27-02, constituents 6670/6864 | INCLUDE | local failure after effect versus provider rejection before dispatch | stable v0.29.0 |
| O-D27-03 | S-D27-03, constituent 6984 | INCLUDE | acknowledged append vs visible historical state | stable v0.30.0 |
| S13 | historical PROV-DM comparator | CONTEXT ONLY | distinguishes activity from generation/derivation | not a December release or SDK-verification source |

## 6. Source authority and provenance

The existing [Source/Object Register](SOURCE_OBJECT_REGISTER.md) owns all four release identities; the [L2 tagged-source readback](SOURCE_OBJECT_REGISTER.md#l2-tagged-source-readback) records re-read blobs and ancestry. Release publication dates and stable (non-draft/non-prerelease) tags were re-read: v0.27.0 `2026-12-09T18:22:19Z`, v0.28.0 `2026-12-18T17:02:54Z`, v0.29.0 `2026-12-21T21:11:58Z`, v0.30.0 `2026-12-24T08:30:07Z`. Every selected constituent has the resolved tag ahead with behind=0. This is one publishing/source family. The eight original source blob IDs matched on re-read; the additional tagged test is linked below. These allow revision-specific source claims; no test pass or deployment follows from reading a test file.

## 7. Evidence extraction / charting

| Existing object / source | Narrow source behavior | Limitation |
| --- | --- | --- |
| O12 / S12a | Realtime guardrail rejection test expects `RealtimeToolEnd.call_id` despite `executed=False`; event-base attribute lies outside dataclass fields | This is a Realtime event test assertion, not a runner trace or actual invocation receipt |
| O12 / S12b | Runner function-tool tracing exposes the ID only to an opt-in processor callback; after approval another span can carry the same ID | Distinct tracing channel from Realtime; shared span/export does not gain the ID automatically |
| O-D27-01 / #6725 | Cancellation-response hook deliberately raises a read error; example refreshes original task if outcome is unknown | Designed demo, not verified external effect |
| O-D27-02 / #6670 | Scripted reservation writes an application-owned dictionary, raises, expects task FAILED, then reads dictionary | Source fixture, not production business outcome |
| O-D27-02 / #6864 | Non-streaming provider response with outer cancelled status raises before conversion, regardless of included function-call item status in the tagged mocked test | One inspected path; not a universal cancellation guarantee |
| O-D27-03 / #6984 | Mocked stale repeated-item read prevents forced compaction; subsequent read of both acknowledged items allows mocked compaction | Does not prove real store data loss or retention; a shorter suffix may be provisional in other branches |

All are same-family source or test/documentation observations. The review read six mechanisms, not six executed experiments.

## 8. Observations

### O1 — Two correlation channels, not one combined trace

At v0.27.0, [Realtime event definition](https://github.com/openai/openai-agents-python/blob/3da5edaaaf56f0725f5f7f9eb8a87ccd9b99766f/src/agents/realtime/events.py#L47-L99) stores `call_id` on a base class outside child dataclass fields; its docstring specifically names `dataclasses.asdict` and `astuple` as omitting it. The [guardrail test](https://github.com/openai/openai-agents-python/blob/3da5edaaaf56f0725f5f7f9eb8a87ccd9b99766f/tests/realtime/test_session_approvals.py#L242-L280) asserts the callback did not execute and an end event nevertheless carries `call_guardrail_reject`. Separately, [TracingProcessor.on_function_tool_call_id](https://github.com/openai/openai-agents-python/blob/3da5edaaaf56f0725f5f7f9eb8a87ccd9b99766f/src/agents/tracing/processor_interface.py#L81-L97) is an opt-in **Runner function-tool** callback, not a Realtime event export mechanism. It explicitly excludes manual spans, other tool kinds and tracing-disabled runs. The SDK does not add this ID to the shared span/export; an approval may lead to another span carrying it. No shared join or cross-run uniqueness is proved between these two channels.

### O2 — Unknown transport outcome versus a local fixture effect

The [v0.28.0 reconcile example](https://github.com/openai/openai-agents-python/blob/bc66eb31a815c818e1b5c22a712114dfd0e725a2/examples/a2a/client/reconcile.py) deliberately closes the demo response and raises `httpx2.ReadError` in a response hook for `CancelTask`. The comment describes the intended failure as after the demo peer accepted cancellation; the hook itself does not independently verify remote business state. If `A2AError.outcome_unknown` is true, the source refreshes the already-known task and prints its observed state.

The [v0.29.0 after-approval example](https://github.com/openai/openai-agents-python/blob/853434bcd78ca542363ead8504d20cd56a49d011/examples/a2a/after_approval.py) uses ScriptedModel, InMemoryTaskStore and a local dictionary called `warehouse`. Its approved callback assigns `warehouse[ctx.context] = quantity` before intentionally raising ConnectionError. It expects the task to be FAILED and then reads the original order's dictionary entry. This illustrates the possibility of a local application state mutation alongside a failed task; nothing here verifies an actual remote warehouse or customer order.

### O3 — Cancelled response checked before conversion

At v0.29.0, [non-streaming status check](https://github.com/openai/openai-agents-python/blob/853434bcd78ca542363ead8504d20cd56a49d011/src/agents/models/openai_responses.py#L932-L937) checks the response status for failed, incomplete or cancelled before returning it. The [tagged cancelled-response test](https://github.com/openai/openai-agents-python/blob/853434bcd78ca542363ead8504d20cd56a49d011/tests/models/test_openai_responses.py#L3015-L3056) supplies a mock HTTP 200 containing outer `cancelled` and a function-call item parameterized as completed or incomplete; it expects ModelBehaviorError, one mock request and no tool invocation. This narrows the finding to the non-streaming path and the declared test fixture. It was not executed by this study.

### O4 — Acknowledged append versus subsequently observed compaction input

The tagged [compaction implementation](https://github.com/openai/openai-agents-python/blob/46167fb392dda864984e2097f4157a9cef588588/src/agents/memory/openai_responses_compaction_session.py#L1063-L1137) checks an expected pending window against observed digests; some shorter suffixes can be provisional, requiring a further read, rather than universally rejected. The [specific stale repeated-tail test](https://github.com/openai/openai-agents-python/blob/46167fb392dda864984e2097f4157a9cef588588/tests/memory/test_openai_responses_compaction_session.py#L535-L551) adds two equal items to a SimpleListSession, patches one subsequent read to return one item, asserts the mock compaction was not awaited, restores the read and asserts it is called with both items. This is a test of a stale-return ambiguity, not proof that a prior item was physically lost. No store was run here.

## 9. Counterevidence and competing interpretations

The Realtime rejection test and the non-streaming cancelled-provider test propose different non-dispatch observations; the opt-in Runner callback cannot stand in for either. The local reservation example is a countermodel to the inference that FAILED means no mutation, but it supplies no real remote result. The stale-read test returns a shorter view of a still-retained list; treating an absent item as physical loss would be wrong even within the fixture design. None of these cases is a measured rate or a new executed result.

## 10. Negative space

No controlled external calls, real provider traces, persistent task-store fault injection, receiver payload/digest verification, independent reviewer or scientific replication were observed. No unique cross-run call-ID guarantee was inferred. Lack of a trace field, absent current state, and failed task status do not by themselves establish no historic operation; this study does not globally establish that every unknown can be resolved.

## 11. Critical appraisal

The qualitative criteria are source authority, exact object/revision, evidence directness, counterexample scope, and independence. Fixed tag blob readback was stronger for source semantics than release-description wording alone. Official example/test files document intended controls and expected assertions but do not substitute for execution receipts. Source-family concentration limits the comparison to an analytic structure across named versions. No aggregate numeric quality or performance score is appropriate.

## 12. Analysis — observation relations grounded in the retained source

The selected cases distinguish three specific questions that a received record cannot answer from its status flag alone. First, a Realtime end-event may preserve identification while the tool body remains uncalled; the Runner opt-in trace callback is a different channel, so its visibility cannot repair an absent Realtime field without a documented join. Second, the two A2A examples describe distinct intentionally injected errors: one loses a response, the other writes a local dictionary then raises. One reads the known task, the other the application record. A receiver must choose the observation that addresses the exact proposed effect rather than treating a local result as a universal receipt. Third, the repeat-tail fixture deliberately keeps both original items in its backing list; the deficient observation is the mocked read. A later complete read can resolve that discrepancy, but these source tests do not establish that all stores recover or that inaccessible items were lost.

| Bounded question | Inspectable discriminator provided by these sources |
| --- | --- |
| Is a rejected Realtime call correlated? | Named end event and ID plus the test's independent callback execution flag |
| Is the Runner callback observation a shared span/export field? | Interface docstring distinguishes callback and export; a second span can carry same call ID |
| Does a failure imply no effect? | Response-hook fixture is task-state reconciliation; scripted order fixture is dictionary readback |
| Was this cancelled provider response converted into a tool execution? | Non-streaming outer status plus separate mock execution assertion |
| Does a shorter returned history prove lost data? | Test's one-item read versus later two-item list, with compaction suppressed only while ambiguous |

This is a source-specific analytic comparison. It does not create a mandatory review schema or an actual receiver acceptance protocol.

中文：Realtime 与 Runner 的观察通道不同；A2A 示例分别模拟回复丢失和本地字典写入后异常；重复历史项测试故意返回短视图，而非实际删除原项目；以上针对具体接口和断言解释局部状态的含义，不推导真实业务结果、跨通道统一身份或通用因果模型

## 13. Interpretation and competing explanations

Observed facts are release/tag identities, fixed source code and source-defined cases. The publisher's claims remain attributed. The observation-relation analysis is an inference from the comparison, not a new upstream experiment or an industry-wide trajectory. Unknown outcome, source-retention ambiguity and explicit rejection can each appear as an unaccepted claim while requiring different further evidence. Treat missing evidence as uncertainty rather than either falsity or implicit acceptance; no test evidence establishes a general resolution algorithm.

## 14. Relation to this repository

`DIRECTLY_RELEVANT` to typed claim evidence, preserved source identities, ambiguity, separate observation state and transfer acceptance. `CONTEXTUAL` for external executor/protocol operation. The current [`core/claim_transfer.py`](https://github.com/lostlight530/epistemic-pipeline/blob/ce257a8de9d039a2fddbfc5f01f0b75eb859cebf/core/claim_transfer.py#L98-L159) selects requested IDs, copies source/evidence references, ambiguity flags, record digests and conflicts, and refuses absent requested IDs; this is shape/selection validation, not claim correctness. [`core/evidence_envelope.py`](https://github.com/lostlight530/epistemic-pipeline/blob/ce257a8de9d039a2fddbfc5f01f0b75eb859cebf/core/evidence_envelope.py#L124-L150) projects portable claim identity/reference fields, not claim prose; reference-resolution coverage is not accepted scientific truth. Those modules are not an A2A executor, real receiver, or SDK compaction implementation. Similar epistemic separation is `PARALLEL_CONVERGENCE` only; no adoption, import dependency, historical influence or runtime gap has been established.

中文：对本仓有意义的是不同事实的独立归属，而非把外部软件的执行器、审批或压缩机制等同于现有证据封套；声明源身份、摘要、歧义、实际效果与独立验收各自需要证据，引用链接或工具可调用性没有这种授权和证明力

## 15. Current-repository implication boundary

- **Current implementation defect established?** `UNKNOWN / NOT_AUDITED`
- **Current active-contract drift established?** `UNKNOWN / NOT_AUDITED`
- **Current documentation drift established?** `UNKNOWN / NOT_AUDITED`
- **Candidate follow-up:** compare a synthetic transfer where the receiver effect is unknown and the original source snapshot is unavailable, retaining distinct observation and acceptance states, under an independently authorized executable study
- **Runtime change justified by this Part alone?** `NO`

## 16. Method amendments / deviations

| Date | Change | Reason | Effect on coverage/interpretation/comparability |
| --- | --- | --- | --- |
| 2026-12-30 Shanghai | documentary analytical Part at the original December 27 source cutoff; re-read fixed sources and add predicate–observation comparison axis | mature source evidence supports a distinct inferential question beyond monthly chronology | source set unchanged; no post-cutoff releases, no new execution, no independent validation |

## 17. Contribution and instrument provenance

The prior December research selections and contributor histories remain those recorded in their owning documents. This Part's documentary recheck, comparative question and writing were performed by an AI-assisted research collaborator in the 2026-12-30 project maintenance session, using the connected GitHub read interface as a source instrument and the repository's first-batch template. Human maintainer owns acceptance. No hidden model/backend identity, external reviewer, or new experimental execution is asserted.

## 18. Part conclusion

`SUPPORTED_OBSERVATION / BOUNDED_ANALYTIC_INTERPRETATION / INSUFFICIENT_EVIDENCE_FOR_EXTERNAL_EFFECT`. Across the four selected version objects, the inspected sources illustrate independent cutoffs for correlation, authority, execution and effect, and for present retention of earlier evidence. The analysis supports keeping those predicates separate in a receiving research record. It does not establish a universal gate, current implementation defect, external scientific validity, successful reproduction, or validation of any actual received artifact.

## 19. Unresolved questions

- Which separately observed artifact identity and acceptance criterion suffice for a particular receiving-side use case?
- How do independent runtimes and durable stores distinguish stale retrieval from genuine loss?
- Does a source-bounded analogue hold for different provider and transport implementations under actual fault injection?

## 20. Inputs to Stage synthesis

The conditional relation matrix and case-specific counterexamples may later inform Stage L synthesis after the applicable Parts, review and temporal prerequisites are met. Preserve every source/independence limit and the original October and December time boundaries; the November documentary reconstruction is contextual, not a replacement for a completed Part. This Part does not create a Stage synthesis, final handoff, month close or quarter close. The earlier October-19 YTD remains immutable.

中文结论：本部分可以提供跨来源观察关系的分析输入，但不宣布第四季度完成、全年结算、接收方验收或真实运行已执行；正式综合仍需适用的研究部分、复核及真实时间边界
