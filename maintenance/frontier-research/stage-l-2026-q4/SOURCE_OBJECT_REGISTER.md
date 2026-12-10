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
