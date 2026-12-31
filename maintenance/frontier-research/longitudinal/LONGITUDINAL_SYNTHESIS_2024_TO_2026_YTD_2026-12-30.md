# Longitudinal Frontier Synthesis — 2024 to 2026 YTD / 跨年研究迄今

## 0. Identity

- **Repository:** `lostlight530/epistemic-pipeline`
- **Specification version:** `2026-09-19-first-batch`
- **Synthesis ID/title:** 2024→2026 YTD / Failure of evidence inheritance across measurement, trajectory and execution-state research
- **Stages/time span:** completed documentary Stages A–K; partial L context
- **Research performed:** 2026-12-30 Asia/Shanghai, pinned repository base `ce257a8de9d039a2fddbfc5f01f0b75eb859cebf`
- **Stage/source cutoff:** the original annual/Stage source cuts, latest partial L selected source cutoff `2026-12-27T03:01:25.529Z`
- **Coverage:** `SOURCE_BOUNDED` to retained Stage/annual and partial L records
- **Status:** `IN_PROGRESS / CROSS_YEAR_YTD_ONLY / 2026_YEAR_OPEN`; no new Stage L synthesis, natural-year final or handoff

## 1. Longitudinal research question

> Across three research vintages, why does evidence describing a measurement, task trajectory or software capability fail to inherit authority into a new receiving claim, and which identity constraints remain comparable?

The cross-year question is not which year produced better Agents or a higher evaluation score. It compares failures of inference when the supporting object or environment changes: measurement identity (2024), observed task and evaluation process (2025), and scoped execution/retention and receiver-effect relationships (2026). This builds on the [October 19 cross-year bridge](LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md) without altering it or requiring an unmerged 2026 annual-final candidate.

## 2. Included and excluded Stages

| Stage family | Include? | Reason | Method version | Comparability | Material sources |
| --- | --- | --- | --- | --- | --- |
| 2024 A–D | YES | completed documentary research on evaluation and evidence identity | first-batch | conceptual evidence axes; not quantitative | [2024 annual](LONGITUDINAL_SYNTHESIS_2024.md) |
| 2025 E–H | YES | completed documentary benchmark and trajectory research | first-batch | task, environment, authority dimensions | [2025 annual](LONGITUDINAL_SYNTHESIS_2025.md) |
| 2026 I–K | YES | completed documentary research on named version objects | first-batch | execution state/configuration/authority; methods differ from A–H | [I](../stage-i-2026-q1/STAGE_SYNTHESIS.md), [J](../stage-j-2026-q2/STAGE_SYNTHESIS.md), [K](../stage-k-2026-q3/STAGE_SYNTHESIS.md) |
| 2026 L | PARTIAL | October L1 plus November contextual and December MTD evidence only | first-batch, dated amendments | comparison at the level of source-supported predicates | [brief](../stage-l-2026-q4/STAGE_BRIEF.md), [chart](../stage-l-2026-q4/EVIDENCE_CHART.md), [review](../stage-l-2026-q4/RESEARCH_REVIEW.md) |

Excluded: unobserved 2026 future events, all of 2027, unreviewed draft Parts, quantitative cross-year performance aggregation, unsupported field-wide adoption/effect claims.

## 3. Cross-Stage method

Chronological process tracing of the 2024 and 2025 annual syntheses, the October 19 YTD/cross-year bridge, closed I–K syntheses, and the three L monthly records plus scope/register/chart/review. Derive a common comparison only where the same kind of evidence requirement can be stated. Treat the earlier 2024/2025 source classes and later 2026 versioned release selection as different methods and object identities; they do not supply a common sampling design or evaluator. No prior record was changed. Source inspection is re-reading retained research, not repeating the original primary-source searches or experiments.

## 4. Stable comparison dimensions

| Dimension | 2024 treatment | 2025 treatment | 2026 treatment (L partial) | Comparison boundary |
| --- | --- | --- | --- | --- |
| Object identity | benchmark/version/vintage | task, benchmark, environment | source release, protocol revision, run/session identity | only conceptual necessity of identity |
| Authority | evaluator, rubric/config/reference truth boundary | actor, policy, judge and environment | scoped input/decision/tool permissions and receiver authority | no common authority provider |
| Conditions | task/domain/split/freshness | prompt information, tools, worlds and budget constraints | workspace snapshot, toolset, invocation/retention state | constraints differ in meaning and unit |
| Result evidence | raw measurement and uncertainty/conflict | trajectory, tests, evaluator outcome | response, dispatch boundary, terminal state and effect readback | endpoints do not share a measurement scale |
| Temporal state | correction, vintage and date | evolving task/world/toolset | resume, prior receipt, current snapshot | no common chronological dataset |
| Acceptance | measurement supports a claim only within its scope | outcome plus process still bounded | transfer does not authorize receiver interpretation | no independent acceptance proof across years |

## 5. Turning points / phase transitions

These are comparisons of research questions in the retained studies, not a history of industry performance.

- **2024:** The [annual synthesis](LONGITUDINAL_SYNTHESIS_2024.md) identifies measurement object, vintage, reference/judge/configuration and uncertainty as boundaries. An example from [Stage A1](../stage-a-2024-q1/A1_BENCHMARK_EVIDENCE_ENVELOPES.md), [RAGTruth](https://arxiv.org/abs/2401.00396), describes word-level manual annotations of generated answers relative to retrieved source content. The authors' corpus is an empirical object; its annotations do not make every retrieved reference sufficient evidence for a proposition.
- **2025:** [Stage E3](../stage-e-2025-q1/E3_QUESTBENCH_UNDERSPECIFICATION_AND_INFORMATION_ACQUISITION.md) studies an underspecified task and information-acquisition state; [Stage H1 / TRAJECT-Bench](../stage-h-2025-q4/H1_TRAJECT_BENCH_TRAJECTORY_CORRECTNESS.md) separates trajectory questions from final outcome, while [H2 / CostBench](../stage-h-2025-q4/H2_COSTBENCH_DYNAMIC_COST_AND_REPLANNING_STATE.md) and [H3 / MCPAgentBench](../stage-h-2025-q4/H3_MCPAGENTBENCH_TOOLSET_ENVIRONMENT_AND_EFFICIENCY.md) concern evolving cost/blocking and available toolsets. These distinct benchmark designs are not empirical replications of RAGTruth or each other.
- **2026 I–K:** The SDK [v0.8.0](https://github.com/openai/openai-agents-python/releases/tag/v0.8.0), [v0.17.6](https://github.com/openai/openai-agents-python/releases/tag/v0.17.6) and [v0.22.3](https://github.com/openai/openai-agents-python/releases/tag/v0.22.3) release notes separately report approval/resume, an input guardrail before approval, and conditional approval checks against validated input. [MCP 2026-07-28](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28) is a separate normative version object, not proof of server implementation.
- **L partial:** [December MTD](../stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md) compares a Realtime rejection event, a separate Runner tracing callback, a simulated cancellation reply loss, a scripted local reservation dictionary write before an exception, a non-streaming cancelled-provider check, and a mocked shorter retained-history read. [November context](../stage-l-2026-q4/MONTH_2026_11_RECONSTRUCTION.md) separately discusses local claim-ID multiplicity and preserved conflicts. These are code/documentary sources and fixture designs, not newly observed real user/receiver outcomes.

## 6. Persistent structures

The cross-year comparison concerns the **object and context needed to interpret an observation**. RAGTruth's retrieved content and annotations delimit a measurement; TRAJECT-Bench's trajectory dimensions delimit an evaluation; the Realtime event and A2A source examples delimit particular local observations. They are not successive stages of one experimental pipeline. The non-inheritance analogy is analytical: do not replace source/annotation scope with an unrelated score, tool availability with an observed action, or a locally visible status with evidence of a different receiving object's state.

## 7. Emergence, maturation, decline and reversal

| Theme | Earlier treatment | Later treatment | Validation state | Reversal or limit |
| --- | --- | --- | --- | --- |
| Version identity | 2024 benchmark and revision comparability | 2025 toolset/trajectory, 2026 protocol and release/source identities | documentary selected sources | versioned object changes are not a repeat of one evaluator |
| Control | 2024 judge and reference authority | 2025 actors/policies, 2026 approvals and validated inputs | different sources, no common execution | scripted approved callback can mutate a local dictionary before failing |
| Temporal state | 2024 dataset/correction timestamps | 2025 dynamic environment, 2026 persistence/resume/replay and partial L retention | source-bounded | later visibility is not past availability |
| Evidence sufficiency | 2024 uncertainty/conflict | 2025 process evidence, 2026 explicit transfer/receiver distinction | no independent cross-year validation | more visible evidence does not make stronger claims automatically valid |

No observed cross-year adoption, decline or monotonic field progress is claimed.

## 8. Evidence-quality evolution

A–H describe heterogeneous benchmark/research object classes and their scope-bounded analysis; I–K are selected publisher-release studies. L adds tag- and constituent-bounded source analysis and documentary comparisons. The October bridge already cautioned against pooling differently selected objects. Later fixed-source readback improves precise traceability of *what was inspected*, not independent corroboration, runtime execution, scientific validity, or maturity across the earlier Stages. The cross-year relationship is non-quantitative.

## 9. Contradictions across time

Different measurement objects and conditions can make results incomparable without making one false. The earlier October 19 bridge legitimately marked November and December future; the later recorded monthly evidence changes the current route only. A scoped 2026 source-defined A2A example contradicts the implication that a failed task necessarily means no local mutation; it does not establish real business effect. No documented disagreement frequency or real-world replication rate exists across these sources, and no later data is backdated to earlier observations.

## 10. Negative-space evolution

- 2024: no universal normalization across benchmarks, zero error/contamination proof, or context-free judge authority
- 2025: no common task/evaluator population, independent benchmark rerun or trajectory replay
- 2026: no independently executed cross-version SDK comparison, verified receiver-effect study or current retained-state result outside the actual source records; Stage L remains partially reviewed

A later specific source-defined negative control clarifies the failure relation but cannot retrospectively fill earlier missing measurements or certify unknown actual user behavior.

## 11. Source/ecosystem bias over time

The research question changed along with selected objects. A–H center on named benchmarks and different task designs; I–L concentrate on selected official release sources from one SDK ecosystem and one MCP standard release, with contextual comparator sources. No representative population across vendors, developers, geographies or modes of deployment is established. Apparent evolution may reflect source-selection changes and the project's own evidence lens.

## 12. Repository-level longitudinal interpretation

### Independent convergence over time

Common needs are exact object identity, differential observation scope, conflict preservation and bounded interpretation. This describes parallel conceptual convergence only; documentary similarity does not establish historical influence.

### Persistent deliberate divergence

The current [`core/claim_transfer.py`](https://github.com/lostlight530/epistemic-pipeline/blob/ce257a8de9d039a2fddbfc5f01f0b75eb859cebf/core/claim_transfer.py#L124-L154) copies named claim IDs, origin/digest sets, evidence references, ambiguity and conflicts while explicitly preventing inherited evidence sufficiency; coverage counts do not adjudicate them. Its local reference interfaces are not generalized benchmark adjudicators, agent permission services or receiver-effect verification infrastructure. The repository's independent research tracks may use external evidence without inheriting external science or runtime guarantees.

### Newly exposed candidate gaps

For a later authorized study, compare three conditions with a common claim-transfer schema: changed benchmark/evaluator identity, altered task/environment identity, and retained source evidence with unknown receiver effect. Test whether the receiving representation preserves the difference among those cases rather than collapsing all to `verified` or a scalar score. This is a candidate research question, not an identified defect, scheduled task or new runtime mechanism.

### Historical similarities that do not establish influence

The comparison of measurement identity, process context and execution/observation state relates selected record families; it does not prove that the earlier studies caused later SDK implementations or that this repository implemented those upstream mechanisms.

## 13. Repository hard boundaries

`claim indexed != claim true`; `evidence linked != evidence sufficient`; `heuristic score != probability`; `runtime-policy pass != truth`; `claim verification != scientific adjudication`; `claim transfer != acceptance`; `provider identity != output validity`; `provenance != truth`.

## 14. Correction integration

Preserve [2024 annual](LONGITUDINAL_SYNTHESIS_2024.md), [2025 annual](LONGITUDINAL_SYNTHESIS_2025.md), [2024→2025-Q4](LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q4.md), [2026 YTD 10-19](LONGITUDINAL_SYNTHESIS_2026_YTD_2026-10-19.md) and [cross-year 10-19](LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md). The December evidence route is the prior [L register](../stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md) and [December MTD](../stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md), not a rewritten previous Stage. Earlier project existence or execution is not inferred from retrospective source windows.

## 15. Current-repository implication

`UNKNOWN / NOT_AUDITED` for present implementation or active-contract drift. `NO_RUNTIME_CHANGE / NO_CONTRACT_CHANGE` describes this documentary continuation, not an all-clear or engineering conformance proof.

## 16. Limitations and non-comparability

Three distinct research vintages and non-equivalent object sets. No shared evaluator or score; no independent cross-year execution; no population-level causality; no verified recipient acceptance. The fourth-quarter Stage remains open. The cross-year synthesis is not a single continuous experiment or quantitative historical trend.

## 17. Review and independence

Source annual and Stage documents retain their individually stated reviews. This new analysis is based on documentary readback and author-side scope review. Independent specialist/third-party verification is not established, and no new runtime/CI execution or publication acceptance is claimed. The new draft references only files in pinned current main, not sibling branches awaiting acceptance.

## 18. Longitudinal conclusion

The retained 2024 measurement, 2025 trajectory research and 2026 release-source examples each identify a different bounded observation. Their comparison supports keeping the relevant object and observation context explicit when evidence is transferred rather than replacing them with one status or score. These questions reinforce one another without forming a single validation procedure or evidence hierarchy based on time. The 2026 partial context sharpens the counterexamples to inference inheritance but does not close Stage L, the year, or this research agenda.

中文：三年对照只能在可比较的证据要求上形成研究连续性，不能把不同评测、不同任务和后来不同版本软件放进同一个成绩序列；研究对象和证据范围可以更加明确，却不自动提高旧证据等级，也不代表任何真实运行或研究发现已获独立验收

## 19. Future research agenda

- Complete and review Stage L through its true source boundary before a natural-year cross-year final
- Seek independent runnable comparisons of evidence transfer across the three non-inheritance conditions under separate authorizations
- Carry correction lineage and negative evidence into any future synthesis without revising the earlier observation timestamps

## December 31 engineering readback / 本仓工程承接

This dated extension reads current main at [`fe3dbc595f8d12db395e43ca4188b0ffb9c7bbb6`](https://github.com/lostlight530/epistemic-pipeline/tree/fe3dbc595f8d12db395e43ca4188b0ffb9c7bbb6). It adds a repository-specific application of the cross-year interpretation; the December 27 external source cutoff and December 30 synthesis remain unchanged.

| Research question inherited from earlier Stages | Concrete current representation and interpretive limit |
| --- | --- |
| A–D: which instrument and version generated the result? | [`run_bundle._load_graph_snapshot`](https://github.com/lostlight530/epistemic-pipeline/blob/fe3dbc595f8d12db395e43ca4188b0ffb9c7bbb6/core/run_bundle.py) reads graph bytes and passes the captured digest into provenance and the evidence envelope. This identifies an input and its parsed form; a graph hash is not the identity of an evaluator or proof of its scientific correctness. |
| E–H: how does the process affect a receiving interpretation? | [`build_run_provenance`](https://github.com/lostlight530/epistemic-pipeline/blob/fe3dbc595f8d12db395e43ca4188b0ffb9c7bbb6/core/provenance.py) links activities, output identities and declared dependencies; [`build_evidence_envelope`](https://github.com/lostlight530/epistemic-pipeline/blob/fe3dbc595f8d12db395e43ca4188b0ffb9c7bbb6/core/evidence_envelope.py) records upstream local-byte references or opaque locators, run state and claim index. The receiver can inspect the names and scopes rather than assume all dependency or external effects occurred. |
| I–L: which claim is being transferred, with which evidence? | [`build_claim_transfer`](https://github.com/lostlight530/epistemic-pipeline/blob/fe3dbc595f8d12db395e43ca4188b0ffb9c7bbb6/core/claim_transfer.py) preserves per-record identities, references, observations, conflicts and ambiguity. Its byte capture change [#376](https://github.com/lostlight530/epistemic-pipeline/pull/376) separates the evidence actually parsed from a mutable locator. A transfer has its own scope and does not grant a receiver new execution authority. |

A useful applied reading is to follow one local artifact reference through graph execution, provenance, claim audit and a selected claim transfer in the [evidence-bearing CLI example](../../../README.md#evidence-bearing-cli). The chain makes the research question operational: when the supporting object changes, a receiver can distinguish the currently retained source from the previous object. The pre-2026 research windows remain retrospective; the repository's own engineering dates and the bridge between the two histories are in the [A–L research guide](../README.md#how-the-evidence-question-evolved--证据问题如何演进).

此处从本仓当前源码反向理解历史研究问题：图来源字节与图结构的身份、执行活动和输出关系、上游制品引用及 claim 的身份/冲突，可以分别记录并交给下一环节复核；外部研究时期的评价分数、执行基准与协议版本依然是不同来源对象。研究依旧截至已纳入的外部版本，12月31日只补自身工程承接
