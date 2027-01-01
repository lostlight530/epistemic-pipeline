# Source/Object Register — Stage L / 2026-Q4

- Repository: `lostlight530/epistemic-pipeline`; register/access date: 2026-10-19; source cutoff: 2026-10-19
- Unit of analysis: **upstream release/version**, distinct from an independently reproduced experiment or downstream implementation.
- Object ID `O*` != source ID `S*`; a publisher's release description and tag are **one originating source family**.
- Status: `PARTIAL / QUARTER_OPEN`.

| Object | Canonical release | Release event date | Source | Source family | Decision | Provenance / authority limit |
|---|---|---|---|---|---|---|
| O11 | `openai/openai-agents-python@v0.24.0` | 2026-10-15 | [S11](https://github.com/openai/openai-agents-python/releases/tag/v0.24.0) | `openai/openai-agents-python` | `INCLUDE` | Official project release notice only; not local runtime or external replication |

## Same-origin duplication, correction, unresolved identity
Different tags are different versioned events, not independent corroborations of the same proposition. Upstream documentation rephrasing or mirrors are not additional object counts. No source-object identity conflict was found **within the selected records**; identities outside these records were not investigated. Versioned statements may later need correction without rewriting this register's time-bound observation.

## Not selected / source-selection boundary
- Every included month contains at least one source-backed selected event; completeness beyond these sources is not claimed.

## December 10 source register addendum / December AS-OF

The original October register above remains fixed. Selection and identity checks below were observed on 2026-12-10 Asia/Shanghai; source cutoff for this addendum is `2026-12-10T13:48:22+08:00`

| Object | Canonical version and identity | Event / publication | Source(s) | Decision / limit |
|---|---|---|---|---|
| O12 | `openai/openai-agents-python@v0.27.0`, GitHub release ID `475632638`, stable non-draft/non-prerelease tag at [`3da5edaaaf56f0725f5f7f9eb8a87ccd9b99766f`](https://github.com/openai/openai-agents-python/commit/3da5edaaaf56f0725f5f7f9eb8a87ccd9b99766f) | `2026-12-09T18:22:19Z` = `2026-12-10T02:22:19+08:00` | S12, S12a, S12b | INCLUDE one December release; source inclusion does not prove runtime or receiver effects |

| Source ID | Fixed identity | Relation and directness | Limit |
|---|---|---|---|
| S12 | [Publisher release v0.27.0](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0) | O12 publication and announced changes, direct | Not a receiver receipt or independent reproduction |
| S12a | [Realtime event commit `383b222ceacb76ef3f406bb365658337f66c6aa9`](https://github.com/openai/openai-agents-python/commit/383b222ceacb76ef3f406bb365658337f66c6aa9) | O12 constituent event interfaces, session wiring and test source, direct | Compare endpoint established its ancestry in the tagged commit; tests were read, not run |
| S12b | [Trace processor commit `82a58166a54666fd5c9db9b0667d82bd40371ef2`](https://github.com/openai/openai-agents-python/commit/82a58166a54666fd5c9db9b0667d82bd40371ef2) | O12 constituent function trace callback and test source, direct | Compare endpoint established its ancestry in the tagged commit; shared trace export is a different surface |
| S13 | [W3C PROV-DM Recommendation, 2013-04-30](https://www.w3.org/TR/2013/REC-prov-dm-20130430/#term-Generation) | Historical terminology control: generation and derivation | CONTEXT ONLY; neither a December object nor an evaluation of O12 |

S12/S12a/S12b are one publisher/source family. S13 is independent in origin but comparative in purpose, not corroboration that the SDK produced an effect. Exact cross-run identifier uniqueness, deployed transport behavior and receiver acceptance were not established

## December 27 successor source register

Continuation after the Dec10 original cutoff `2026-12-10T05:48:22Z` UTC; release-list readback `2026-12-27T03:01:23.994Z`–`2026-12-27T03:01:25.529Z` UTC. 3 newly selected version objects, preserving 1 original December objects and the October/November history. No independent runtime or acceptance receipt.

| Object | Release / fixed tag commit | Publication UTC / Shanghai | Evidence lens |
| --- | --- | --- | --- |
| O-D27-01 | [openai/openai-agents-python v0.28.0](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0) · Release 488212157 · [bc66eb31a815c818e1b5c22a712114dfd0e725a2](https://github.com/openai/openai-agents-python/commit/bc66eb31a815c818e1b5c22a712114dfd0e725a2) | 2026-12-18T17:02:54Z / 2026-12-19T01:02:54.000+08:00 | S-D27-01; Caller protocol and scoped MCP approval |
| O-D27-02 | [openai/openai-agents-python v0.29.0](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0) · Release 491866448 · [853434bcd78ca542363ead8504d20cd56a49d011](https://github.com/openai/openai-agents-python/commit/853434bcd78ca542363ead8504d20cd56a49d011) | 2026-12-21T21:11:58Z / 2026-12-22T05:11:58.000+08:00 | S-D27-02; Executor, application authority and cooperative stop |
| O-D27-03 | [openai/openai-agents-python v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0) · Release 495829329 · [46167fb392dda864984e2097f4157a9cef588588](https://github.com/openai/openai-agents-python/commit/46167fb392dda864984e2097f4157a9cef588588) | 2026-12-24T08:30:07Z / 2026-12-24T16:30:07.000+08:00 | S-D27-03; Initial guardrail format, pending handoff input, retained history |

### Constituent source checks (not additional release objects)

- S-D27-01: [official release detail](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0) and resolved tag, Caller protocol and scoped MCP approval. A known task may require readback after transport loss; no waiting interruption is not no approval.
  - S-D27-01-6725: [change 6725 files](https://github.com/openai/openai-agents-python/pull/6725/files), [merge object](https://github.com/openai/openai-agents-python/commit/80deee41e4bd6c40b640707853f8197756b584bb), merged 2026-12-15T08:15:13Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-01-6660: [change 6660 files](https://github.com/openai/openai-agents-python/pull/6660/files), [merge object](https://github.com/openai/openai-agents-python/commit/fdbea736417c32765b7f1b2befbee27602206f15), merged 2026-12-11T07:18:15Z; merge-to-tag compare ahead with behind=0 (ancestor).
- S-D27-02: [official release detail](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0) and resolved tag, Executor, application authority and cooperative stop. Failed task may leave effect; cancelled provider response excluded before tool execution.
  - S-D27-02-6670: [change 6670 files](https://github.com/openai/openai-agents-python/pull/6670/files), [merge object](https://github.com/openai/openai-agents-python/commit/838fd6d3b7f1c8b0b27c40284f9a816235376d15), merged 2026-12-19T00:43:42Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-02-6778: [change 6778 files](https://github.com/openai/openai-agents-python/pull/6778/files), [merge object](https://github.com/openai/openai-agents-python/commit/efd5a2db80cca05c4f45d4bc4cc2ec17f5d2e536), merged 2026-12-18T23:41:18Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-02-6864: [change 6864 files](https://github.com/openai/openai-agents-python/pull/6864/files), [merge object](https://github.com/openai/openai-agents-python/commit/d88bdeb6aaff29326ecc743c104199eaca17ed88), merged 2026-12-21T04:32:22Z; merge-to-tag compare ahead with behind=0 (ancestor).
- S-D27-03: [official release detail](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0) and resolved tag, Initial guardrail format, pending handoff input, retained history. Acknowledged append does not establish currently retained history; stale repeated-tail negative control.
  - S-D27-03-6951: [change 6951 files](https://github.com/openai/openai-agents-python/pull/6951/files), [merge object](https://github.com/openai/openai-agents-python/commit/f16f5328aadb459f1fd03df1be0de27b519a5277), merged 2026-12-22T22:06:59Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-03-6962: [change 6962 files](https://github.com/openai/openai-agents-python/pull/6962/files), [merge object](https://github.com/openai/openai-agents-python/commit/f8bbbe995099c9ec0f2238d48a6053f3758345f2), merged 2026-12-22T22:47:43Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-03-6984: [change 6984 files](https://github.com/openai/openai-agents-python/pull/6984/files), [merge object](https://github.com/openai/openai-agents-python/commit/74e6551db5c1575f403327e94558f47721b8ccb9), merged 2026-12-24T07:20:41Z; merge-to-tag compare ahead with behind=0 (ancestor).

[December month-to-date analysis](MONTH_2026_12_RECONSTRUCTION.md) separates the predecessor and successor periods, directly observed source identity, source statement, counterexample interpretation and unperformed runtime checks. No source is made independent merely by multiple related URLs.


## L2 tagged-source readback

Readback 2026-12-29 UTC / December 30 Shanghai; original selected-release cutoff stays `2026-12-27T03:01:25.529Z`. Four stable release IDs and exact tag commits remain as above. Six constituent-to-tag comparisons returned `ahead`, `behind=0`; the corresponding merge bases equal the constituent SHA. Ahead counts (respectively S12a, S12b, S-D27-01-6725, S-D27-02-6670, S-D27-02-6864, S-D27-03-6984) were 37, 32, 27, 51, 31, 2. This is only ancestry evidence. Because a later commit may change a constituent file, the selected tagged paths below were separately read. No new source object is registered. All remain one SDK source family, not independent reproductions.

| Existing object | Tagged source path (fixed link) | Observed blob SHA |
| --- | --- | --- |
| O12 | [`src/agents/realtime/events.py`](https://github.com/openai/openai-agents-python/blob/3da5edaaaf56f0725f5f7f9eb8a87ccd9b99766f/src/agents/realtime/events.py) | `176cd6aeec2c9843015b0351f76875df44455c73` |
| O12 | [`tests/realtime/test_session_approvals.py`](https://github.com/openai/openai-agents-python/blob/3da5edaaaf56f0725f5f7f9eb8a87ccd9b99766f/tests/realtime/test_session_approvals.py) | `8f54a905b9a954e059dc28a7d43a452a8e96a46b` |
| O12 | [`src/agents/tracing/processor_interface.py`](https://github.com/openai/openai-agents-python/blob/3da5edaaaf56f0725f5f7f9eb8a87ccd9b99766f/src/agents/tracing/processor_interface.py) | `084ed0aa6e358dbdf9b36de0265503cc2beacc60` |
| O-D27-01 | [`examples/a2a/client/reconcile.py`](https://github.com/openai/openai-agents-python/blob/bc66eb31a815c818e1b5c22a712114dfd0e725a2/examples/a2a/client/reconcile.py) | `cb78160afbf511dd3f4bd0efdf5794c36577fc38` |
| O-D27-02 | [`examples/a2a/after_approval.py`](https://github.com/openai/openai-agents-python/blob/853434bcd78ca542363ead8504d20cd56a49d011/examples/a2a/after_approval.py) | `867061217c7ee64f49e9fa886a528aba370f49db` |
| O-D27-02 | [`src/agents/models/openai_responses.py`](https://github.com/openai/openai-agents-python/blob/853434bcd78ca542363ead8504d20cd56a49d011/src/agents/models/openai_responses.py) | `058cbbe246e1e3a37d74002dc578a1bda518489f` |
| O-D27-03 | [`tests/memory/test_openai_responses_compaction_session.py`](https://github.com/openai/openai-agents-python/blob/46167fb392dda864984e2097f4157a9cef588588/tests/memory/test_openai_responses_compaction_session.py) | `0756eab75b51c9df662f3053082205b66433b196` |
| O-D27-03 | [`src/agents/memory/openai_responses_compaction_session.py`](https://github.com/openai/openai-agents-python/blob/46167fb392dda864984e2097f4157a9cef588588/src/agents/memory/openai_responses_compaction_session.py) | `f77985e2be7986bea1a8b01fcce78cc38f2e9387` |

Subsequent independent-agent documentary recheck resolved all eight listed blob IDs and the six ancestry results. It also read [`tests/models/test_openai_responses.py`](https://github.com/openai/openai-agents-python/blob/853434bcd78ca542363ead8504d20cd56a49d011/tests/models/test_openai_responses.py#L3015-L3056), blob `eb34a66ac833dd78c5490a710b87101d46ccbde6`, which is the cancelled-response mocked test at the tagged revision. This is a ninth inspected file, not a new object or execution.

These exact source reads support the [L2 predicate comparison](L2_DECEMBER_AUTHORITY_EFFECT_AND_RETAINED_STATE.md); source test assertions and demonstration code are not execution receipts. The original October and December records remain historical observations with their own access times.

## 2027-01-01 end-window source reconciliation

The historical selected-source acquisition ended at `2026-12-27T03:01:25.529Z`. On 2027-01-01 Asia/Shanghai, after the calendar window closed, the connected GitHub read interface queried each named project's `GET /repos/{owner}/{repo}/releases?per_page=30&page=1` and each selected `/releases/tags/{tag}` record. The successor interval is strictly after that acquisition cutoff and before `2026-12-31T16:00:00Z` (2027-01-01 00:00 Asia/Shanghai, end exclusive). Each page returned 30 records and reached earlier than the cutoff; the selected stable, non-draft tag bodies were returned. No later stable release in a checked stream is not evidence of no commits, private/unlisted work or ecosystem activity. This is a bounded known-source publication check, not a comprehensive survey. The original source cutoffs are not overwritten.

| Known stream | Returned | Oldest publication UTC | Newest publication UTC | New eligible stable records |
| --- | ---: | --- | --- | ---: |
| [openai/openai-agents-python releases](https://github.com/openai/openai-agents-python/releases) | 30 | 2026-08-04T07:17:48Z | 2026-12-24T08:30:07Z | 0 |

Exact release-by-tag metadata and nonempty release bodies were reread for 5/5 admitted version records, with stable/non-draft status. The 1 original October records and 4 December records remain identifiable; November monthly objects remain contextual, not newly admitted. No additional stable selected tag occurred in the named streams during the checked interval; existing register identities and counts remain unchanged.
