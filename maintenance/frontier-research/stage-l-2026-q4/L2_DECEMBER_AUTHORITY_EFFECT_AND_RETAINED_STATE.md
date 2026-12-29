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

Four existing Stage L selected stable version objects, O12 and O-D27-01/02/03, remain the denominator. A constituent commit, distinct source file, declared test case, release-body statement, or another view of the same release is not another object or another independent experiment. The unit of the comparison is a *predicate–observation pairing* attached to one existing version object, not a count of real-world successful invocations.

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

The existing [December chronology](MONTH_2026_12_RECONSTRUCTION.md) and [register](SOURCE_OBJECT_REGISTER.md#december-27-successor-source-register) supplied fixed candidates. This Part separately retrieved release records, tag refs, six constituent commit diffs, six commit-to-tag compare responses, and eight tagged source files via public GitHub's API. It did not run a new discovery census.

| ID | Surface | Exact navigation | Executed at | Filters/limits | Coverage/reproducibility limitation |
| --- | --- | --- | --- | --- | --- |
| QL2-01 | GitHub release and tag | `GET /repos/openai/openai-agents-python/releases/tags/{tag}` and `/git/ref/tags/{tag}` | 2026-12-29 UTC / Dec 30 Shanghai | v0.27.0–v0.30.0 only | known-source readback; metadata can be mutable |
| QL2-02 | GitHub commit / comparison | `GET /repos/openai/openai-agents-python/commits/{sha}` and `/compare/{commit}...{resolved_tag_sha}?per_page=1` | same readback | six selected constituent commits; ancestry counters, not full compare-files enumeration | ancestry alone does not establish unchanged later files |
| QL2-03 | Tagged source files | file contents at exact resolved tag commits, retained blob SHA and path in the register | same readback | eight selected source/test/example paths | source inspection, not execution or independent reproduction |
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

The existing [Source/Object Register](SOURCE_OBJECT_REGISTER.md) owns all four release identities; the [L2 tagged-source readback](SOURCE_OBJECT_REGISTER.md#l2-tagged-source-readback) records re-read blobs and ancestry. Release publication dates and stable (non-draft/non-prerelease) tags were re-read: v0.27.0 `2026-12-09T18:22:19Z`, v0.28.0 `2026-12-18T17:02:54Z`, v0.29.0 `2026-12-21T21:11:58Z`, v0.30.0 `2026-12-24T08:30:07Z`. Every selected constituent has the resolved tag ahead with behind=0. This is one publishing/source family. The eight source blobs allow revision-specific source claims; no test pass or deployment follows from reading a test file.

## 7. Evidence extraction / charting

The existing [December chart](EVIDENCE_CHART.md#december-27-comparison) owns the per-release extraction. The comparison below adds a distinct derived observation-relation axis.

| Case | Object / sources | Predicate directly supported by the source | Over-broad predicate rejected by the example/interface | Evidence class and independence |
| --- | --- | --- | --- | --- |
| P1 | O12 / S12a, S12b | call identity can appear in a rejected end event; a shared projection may omit it | terminal marker proves dispatch; absent exported ID proves no invocation | inspected tagged source and test assertion / same origin |
| P2 | O-D27-01 / S-D27-01-6725 | example reconciles a known task when cancellation response is lost | transport failure proves remote non-execution | inspected demonstration / same origin |
| P3 | O-D27-02 / S-D27-02-6670 | example preserves order-side write before a raised error | failed task proves no business effect | inspected demonstration / same origin |
| P4 | O-D27-02 / S-D27-02-6864 | non-streaming provider terminal status is checked before conversion | returned tool-call item proves dispatch | inspected source / same origin |
| P5 | O-D27-03 / S-D27-03-6984 | shorter repeated tail can fail the pending-append confirmation; compaction skipped pending readback | acknowledged append proves current retention | inspected source and test assertions / same origin |

## 8. Observations

### O1 — Correlation survives rejection but projection can lose correlation

At the v0.27.0 tag, `events.py` places `call_id` outside dataclass fields so ordinary serialization can omit it. The guardrail test explicitly expects an end event carrying the rejected call's ID. The trace processor's opt-in callback is a different observable surface, and approval can create more than one span for the same logical call. This establishes representation and its limitations at that tag, not actual captured events in a deployed run.

### O2 — Transport result and business effect need different readbacks

The v0.28.0 reconcile demonstration intentionally loses the cancellation response after the demo peer accepts a request, then refreshes the original task on unknown outcome. The v0.29.0 after-approval example writes an application-owned order quantity before raising; its code expects a failed task and then consults the order record. These source examples expose two different relations: transport response ↔ task state, and task result ↔ business effect. Neither example was executed here.

### O3 — Terminal status at a pre-dispatch boundary is not terminal status after effect

The v0.29.0 non-streaming response handler rejects provider responses marked cancelled, failed or incomplete before returning the response for conversion. The retained prior source test attempts to include a completed- or incomplete-marked call in a cancelled response and asserts no tool invocation. This is a specified ordering case, not evidence that every asynchronous cancellation prevents all external actions.

### O4 — Original receipt and present retention are separate clocks

The v0.30.0 pending-window source requires a visible suffix compatible with the expected appended items, preserving observed-count constraints and rejecting an ambiguous shorter repeated tail. The tagged tests distinguish rolling retention from limited retrieval, then check that ambiguous tail evidence does not produce compaction. An original append and a later usable snapshot are two observations, not necessarily the same evidence state.

## 9. Counterevidence and competing interpretations

The common shortcut is that a trace or final task status summarizes all necessary facts. P1 and P4 weaken this shortcut at a pre-dispatch boundary; P2 and P3 weaken it at a lost-response/post-effect boundary; P5 weakens it at a retention boundary. These are source-defined negative cases, not five newly executed independent experiments. An alternative explanation for the thematic continuity is the researcher's intentionally selected visibility and state-identity problem. No broad negative search or competing runtime comparison was performed, so counterevidence outside the selected sources remains unknown.

## 10. Negative space

No controlled external calls, real provider traces, persistent task-store fault injection, receiver payload/digest verification, independent reviewer or scientific replication were observed. No unique cross-run call-ID guarantee was inferred. Lack of a trace field, absent current state, and failed task status do not by themselves establish no historic operation; this study does not globally establish that every unknown can be resolved.

## 11. Critical appraisal

The qualitative criteria are source authority, exact object/revision, evidence directness, counterexample scope, and independence. Fixed tag blob readback was stronger for source semantics than release-description wording alone. Official example/test files document intended controls and expected assertions but do not substitute for execution receipts. Source-family concentration limits the comparison to an analytic structure across named versions. No aggregate numeric quality or performance score is appropriate.

## 12. Analysis — decision boundaries rather than final-state aggregation

The cases admit a partial order of evidence *requirements*, not a universal maturity scale. At the correlation boundary the strongest justified assertion is the identity of an observation with a declared invocation when such identity is visible. To assert permission, another record must name the actor/tool/input, decision phase and applicable authority. To assert an effect, a receiving-side observation must identify the expected business subject and agreed effect criterion. To assert present usability of prior evidence, a fresh snapshot must establish the exact inputs remain observable, not simply that a prior write was acknowledged.

These requirements cannot be reduced to one Boolean. A rejected call can be fully correlated; a provider cancellation can establish non-dispatch in a particular inspected path; a failed result after a write can justify an unknown effect until receiver readback. The two kinds of failure demand different dispositions. Likewise, even if the receiver effect was observed at one time, it cannot settle retention at the later time of compaction. Retaining a claim's earlier observation identity while reporting current unavailability is preferable to reconstructing a missing artifact from a summary.

| Researcher question | Required direct record if materially asserted | Insufficient on its own |
| --- | --- | --- |
| Which invocation? | run/session scope, call ID, tool identity and observation surface | tool name or a terminal marker |
| Was it authorized? | scoped decision and phase, linked actor/input and authority owner | correlated span or no pending interruption |
| Did it produce intended effect? | receiver/business object and current readback matching the expected criterion, with time | local completed/failed status or permission |
| Is evidence available to next phase? | retained revision/snapshot, compare occurrence count and suffix or exact object identity as appropriate | prior append receipt or a shorter matching tail |
| Has the receiving research claim been accepted? | explicit review of expected proposition, effect and unresolved alternatives | transferred document, referenced evidence or a syntactically correct envelope |

The table is a derived research comparison, not a new protocol to authorize actions. It does not require durable-effect identity for read-only calls with no such claimed effect. A source-specific check could make a narrow non-dispatch claim when the relevant execution boundary is known; that is different from inferring no execution out of missing telemetry.

## 13. Interpretation and competing explanations

Observed facts are release/tag identities, fixed source code and source-defined cases. The publisher's claims remain attributed. The observation-relation analysis is an inference from the comparison, not a new upstream experiment or an industry-wide trajectory. Unknown outcome, source-retention ambiguity and explicit rejection can each appear as an unaccepted claim while requiring different further evidence. Treat missing evidence as uncertainty rather than either falsity or implicit acceptance; no test evidence establishes a general resolution algorithm.

## 14. Relation to this repository

`DIRECTLY_RELEVANT` to typed claim evidence, preserved source identities, ambiguity, separate observation state and transfer acceptance. `CONTEXTUAL` for external executor/protocol operation. The current `core/claim_transfer.py` validates selected claims and preserves evidence/conflicts; `core/evidence_envelope.py` retains source-state/claim-body identities and exposes coverage rather than accepted scientific truth. Those modules are not an A2A executor, real receiver, or SDK compaction implementation. Similar epistemic separation is `PARALLEL_CONVERGENCE` only; no adoption, import dependency, historical influence or runtime gap has been established.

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
