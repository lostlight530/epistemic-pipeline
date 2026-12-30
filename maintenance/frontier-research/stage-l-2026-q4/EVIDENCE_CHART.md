# Evidence and comparison chart — Stage L / 2026-Q4

## Variables and authority
Variables: object/release, date, published change, claimed capability/behavior, analytic evidence consequence, provenance/source family, independent verification state, negative space. Method: descriptive authority appraisal + chronological comparison, no quantitative meta-analysis.

| Finding | Object | Publisher-described evidence | Research interpretation | Authority/directness | Independent reproduction | Temporal scope |
|---|---|---|---|---|---|---|
| F-L1 | O11 | Agents SDK v0.24.0 exposes MCP annotations on converted tools and defers automatic compaction when approvals are pending. | Tool metadata and pending decisions are explicit parts of the policy/replay envelope; compaction timing must not erase an unresolved authority transition. | S11: direct release assertion; one origin | `UNKNOWN / NO_LOCAL_RUN` | 2026-10-15 |

## Comparison across research objects
One or fewer selected research object(s) prevent a within-Stage cross-object trend claim. That limitation is carried to synthesis.

## Competing interpretation and negative-space chart
- Strong alternative: object selection exposes the provenance dimensions this study prioritizes; it is not representative sampling of the whole field.
- Unsupported: release announcements => independent conformity; public documentation => successful local reproduction; same vendor sources => independent confirmation.
- Missing: measured downstream adoption, release-by-release controlled output comparison, independent specialist review, `epistemic-pipeline` runtime/contract audit.
- Schema/format/SDK changes can be incompatible or source-specific; no forced equivalence judgment.

## December 10 evidence extension / December AS-OF

- Design: `LIVE_FRONTIER_RESEARCH + TARGETED_EVIDENCE_SYNTHESIS / SOURCE_BOUNDED`; non-scheduled research on 2026-12-10 Asia/Shanghai
- Window: December 1 to `2026-12-10T13:48:22+08:00` (`05:48:22Z`). [Method](STAGE_BRIEF.md#december-10-successor-scope--december-as-of) · [Source identities](SOURCE_OBJECT_REGISTER.md#december-10-source-register-addendum--december-as-of)
- **Question:** When a call identifier is available on more than one surface, which claims can that identifier connect, and what remains needed to state that an external effect occurred? Select O12 once, not once per constituent source. The October chart above remains the one-object historical view

### Evidence and observations

| Finding | Evidence | Directness | Boundary |
|---|---|---|---|
| F-L2a | S12/S12a | Release and source | Realtime start/end event types support a call ID; ID is optional for legacy construction |
| F-L2b | S12/S12b | Release and source | A configured function tracing processor may receive the call ID; shared span/export need not reveal it |
| F-L2c | S12a/S13 | Test-source case plus semantic comparator | An end event with an identifier can represent a guardrail rejection rather than an external write; generation is a different assertion |

- **Realtime:** the inspected event constructors accept `call_id` without requiring it, and the session patch supplies it in named paths. The tests explicitly cover legacy construction and a guardrail-rejected end event carrying an ID. This establishes a representable event, not a replay on a public service
- **Function tracing:** the constituent code notifies processors that implement the dedicated callback after span start; the release notes distinguish this from ordinary span serialization. The upstream test source includes a blocked function call, default processor behavior and a processor raising an exception. The release warns that approval may produce a new span for the same call
- **Semantic control:** PROV-DM describes completion of production as generation and distinguishes derivation from mere co-occurrence of activity, use and generation. These distinctions motivate requiring a named subject and explicit relation rather than inferring artifact production from telemetry

### Counterexamples and negative space

Two counterexamples narrow the initial intuition that an identifiable end marker proves success. A guardrail rejection can produce a correlated end event even where the affected call does not run on that path. Conversely, an ordinary trace export may omit the identifier by design, so a missing exported field does not prove that no call happened. A source ref establishes inclusion, not that the deployed artifact used the same code or enabled the selected processor

No receiver-side artifact digest/version, idempotency record, effect readback, independent reproduction or SDK-to-this-repository implementation was examined for this object. These are `NOT_VERIFIED` or `NOT_EXECUTED`, not evidence of global absence. No developer machine, provider account or tool action was used to recreate the behavior

### Interpretation and verification boundary

Use four separate links in a receiving evidence envelope. First, anchor the proposed invocation to its run/session, tool identity and call ID when observable. Second, retain the actual authority decision and scoped execution state, including rejection, cancellation or unknown. Third, give the expected effect a typed identity: for a document write this could be the receiver path, revision and digest, whereas for a no-write lookup there may be no durable effect claim to adjudicate. Fourth, bind any acceptance judgment to an explicit receiver observation and expected artifact. Telemetry can support the first two links without populating the last two

A replay illustrates why the separation matters. A resume can preserve the logical call identity while creating a different span and observing a different delivery status. If the downstream write committed but the observer timed out, treating timeout as no effect can cause a duplicate write. If the authority layer rejected the call and a finish marker is interpreted as effect success, a nonexistent output can enter a research claim. Keeping both invocation and receiver evidence permits `UNKNOWN` without forcing an unsafe equivalence. This is a conceptual comparison, not a reproduced SDK replay

`DIRECTLY_RELEVANT` to typed claim/evidence relationships and to transfer versus acceptance. `CONTEXTUAL` to any implementation. Treat the release as a comparator for evidence envelopes rather than evidence of a dependency, runtime adoption, policy enforcement, provenance authenticity or scientific correctness

`SUPPORTED_OBSERVATION / INSUFFICIENT_EVIDENCE_FOR_EFFECT`. A correlated observation identifies a candidate invocation within a declared surface and scope. It is neither the authority decision nor a receiver-verified effect. An absent identifier may be a property of the projection, not evidence that the invocation did not occur

中文：调用 ID 可以关联同一次调用的观测记录，却不能证明授权通过、工具实际产生外部效果或接收方验收。实时结束事件也可能指向被拦截的调用；普通追踪不暴露 ID 也不能反证从未调用。对写入类主张，应另保留接收方产物版本、摘要或独立回读；缺证保持未知，不把日志当成运行复验

Carry forward the separation of policy continuity (L1), invocation correlation and effect acceptance rather than announcing a field-wide maturity trend. No runtime defect, active-contract drift, month close, Stage synthesis or handoff is established

## December 27 comparison

| Object | Compared boundary | Source-supported contrast and/or negative control | Validation |
| --- | --- | --- | --- |
| O-D27-01 | Caller protocol and scoped MCP approval | A known task may require readback after transport loss; no waiting interruption is not no approval. | Source inspection only; no executed acceptance |
| O-D27-02 | Executor, application authority and cooperative stop | Failed task may leave effect; cancelled provider response excluded before tool execution. | Source inspection only; no executed acceptance |
| O-D27-03 | Initial guardrail format, pending handoff input, retained history | Acknowledged append does not establish currently retained history; stale repeated-tail negative control. | Source inspection only; no executed acceptance |

Cross-check [specific conditions and longitudinal interpretation](MONTH_2026_12_RECONSTRUCTION.md), [fixed source identities](SOURCE_OBJECT_REGISTER.md#december-27-successor-source-register). No aggregate research-quality score, quantitative performance claim or independent reproduction. Earlier rows are retained as originally scoped.


## L2 relation-level comparison

The [L2 Part](L2_DECEMBER_AUTHORITY_EFFECT_AND_RETAINED_STATE.md) adds a derived comparison of six distinct source mechanisms over the same four objects (including separate Realtime and Runner trace channels), not additional experiments. The comparison separates call correlation, scoped authority, before-dispatch terminal status, task readback after simulated lost cancellation reply and separately scripted local dictionary mutation, and retained history at a later read. It explains why an evidence envelope can preserve an uncertain claim without approving it. No quantitative aggregate quality score, new source event, or external runner result is implied. Source IDs and source-family counts remain unchanged.
