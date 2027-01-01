# Document Status — epistemic-pipeline

**Status:** active document-governance router  
**Calibrated:** 2026-10-04  
**Stage note:** the August 2026 evidence-infrastructure phase closed on 2026-08-31

This file classifies current repository surfaces by role and authority. It is a router, not an independent source of runtime behavior, claim truth, provider identity, evidence sufficiency, or scientific validity.

See `docs/README.md` for the repository documentation taxonomy.

## Class 01 — implementation and explanation

Primary implementation and explanatory surfaces:

```text
core/
graphs/
states/
roles/
tests/
scripts/
requirements-python313.txt
Makefile
README.md
docs/01-source-and-explanation/ARCHITECTURE.md
```

Implementation determines actual runtime behavior. README and Architecture explain current behavior and must remain bounded by implementation and active contracts.

`core/maintenance_cadence.py` is executable source. Source presence is not scanner execution.

## Class 02 — machine rules, research contracts, examples, and scholarly metadata

Current capability and evidence constraints include:

```text
MANIFEST.yaml
OPEN_RESEARCH.md
RESEARCH_TEMPLATE.md
validators/
docs/02-examples-and-contracts/RESEARCH_CONTRACT.md
docs/02-examples-and-contracts/INTEROPERABILITY_VERIFICATION.md
docs/02-examples-and-contracts/CLAIM_AUDIT_CONTRACT.md
docs/02-examples-and-contracts/CLAIM_TRANSFER_CONTRACT.md
docs/02-examples-and-contracts/ASSERTION_BASIS_AND_AUDIT_COVERAGE.md
docs/02-examples-and-contracts/CUSTOMIZATION_GUIDE.md
examples/
AGENTS.md
CONTRIBUTING.md
CITATION.cff
codemeta.json
RELEASE_POLICY.md
LICENSE
```

`MANIFEST.yaml` and validators are machine-readable capability/rule surfaces. Specialized contracts define the semantics of claim, evidence, transfer, assertion-basis, and coverage records.

`OPEN_RESEARCH.md` is the durable repository-level open-research method and positioning guide. `RESEARCH_TEMPLATE.md` is prospective scaffolding for bounded research records. Both remain subordinate to current implementation, `MANIFEST.yaml`, validators, and more specific claim/evidence/runtime contracts; neither replaces the native `maintenance/frontier-research/` specification/templates nor rewrites historical Stage/Part records.

Structural state, validator success, linked evidence, imported references, and machine-readable metadata do not become scientific truth merely by being present or parseable.

`CITATION.cff`, `codemeta.json`, and `RELEASE_POLICY.md` describe public software discovery, citation, release, and archival identity.

```text
repository DOI != claim verification
citation metadata != evidence sufficiency
publication identity != current runtime state
DOI != R3 reproduction
```

## Class 03 — current maintenance and repository governance

Current maintenance surfaces include:

```text
docs/03-maintenance-and-audit/DOCUMENT_STATUS.md
docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md
docs/03-maintenance-and-audit/README.md
docs/03-maintenance-and-audit/independent-gpt/README.md
maintenance/cadence.yaml
.github/pull_request_template.md
.github/ISSUE_TEMPLATE/
```

These files govern maintenance, recovery, contribution, and delivery behavior. They do not outrank implementation, validators, machine contracts, or subject-specific research contracts for epistemic semantics.

## Class 04 — active frontier-research documentation

The current longitudinal frontier-research documentation surface is:

```text
maintenance/frontier-research/
```

`maintenance/frontier-research/FIRST_BATCH_SPECIFICATION.md` is the active documentation-method authority for this surface. Its templates and instantiated stages govern research framing, source/object discrimination, evidence charting, synthesis, review, correction/reconciliation, longitudinal routing, handoff, and contributor responsibility within the frontier-research documentation family.

This surface is explicitly non-normative to repository runtime and capability state. It does not outrank current implementation, `MANIFEST.yaml`, machine-readable configuration, or active subject-specific research contracts.

```text
frontier-research documentation method != runtime capability
structured research artifact != scientific truth
research handoff != authority transfer
later template revision != earlier stage rewrite
```

Instantiated Stage and Part records remain bounded by their declared evidence window and executed method. Later corrections move interpretation forward without silently rewriting earlier research artifacts.

## Historical and dated evidence

Dated maintenance records and materials under the maintenance `history/` tree remain point-in-time evidence. The August stage, frontier material, FOUR/FIVE/SIX_DAY consolidations, correction records, demonstrations, and later dated reconciliations remain recoverable at their original time boundary.

```text
historical snapshot != current contract
current path presence != earlier execution
later success != earlier success
correction != history rewrite
```

A later current document can narrow or correct interpretation without pretending that the corrected meaning existed at the earlier observation time.

## Current authority by question

### Runtime / claim / evidence question

```text
current implementation
> current validator or machine-readable rule/configuration for the subject
> active subject-specific contract
> revision-matched executable/operational evidence
> current explanatory documentation
> current maintenance/document router
> historical records
```

### Publication or citation question

```text
CITATION.cff / codemeta.json / RELEASE_POLICY.md / DOI record
```

These identify the software publication and citation surface; they do not validate the repository's claims or external evidence.

### Maintenance/document-routing question

Use the current maintenance contract, this router, cadence configuration, and current repository state. Dated maintenance records inform history but remain time-scoped.

## Epistemic hard boundaries

```text
claim indexed != claim true
evidence linked != evidence sufficient
structured verification != scientific verification
heuristic score != probability
runtime-policy pass != truth
claim transfer != acceptance
identity ambiguity != contradiction
provider-adapter-reported != vendor authentication
assertion basis != correctness
coverage != quality
coverage ratio != probability
```

`validators/` may define machine rules but cannot silently promote a structural result into probability, source authority, external corroboration, peer review, or scientific truth.

## Execution evidence boundary

```text
implementation presence != execution evidence
scanner source != scanner execution
checker definition != checker execution
contract inspection != checker PASS
historical PASS != current PASS
```

Unknown or unexecuted evidence remains unknown or unexecuted. A document or metadata update must not manufacture runtime evidence.

## Current stage interpretation

The 2026-08-24 through 2026-08-31 evidence-infrastructure phase is closed. Later maintenance and publication updates do not reopen that historical phase.

Current September state must be recovered from current repository truth and current dated records rather than copied from an August or earlier September snapshot.


## Nightly September reconciliation — 2026-09-22

Current-main review covers September maintenance through 2026-09-22, including the merged Stage C 2024-Q3 frontier reconstruction and all active evidence/claim-transfer governance surfaces.

Current interpretation:
- the August research-infrastructure stage remains closed;
- September remains month-to-date;
- Stage C reconstruction is research documentation, not new runtime verification or claim-validity evidence;
- evidence-envelope / claim-verification / claim-transfer semantics remain bounded by their active contracts and implementation;
- no validator/test/runtime execution is inferred from documentation maintenance alone.

No standalone maintenance/audit sidecar is created by this nightly pass.


## 2026-09-23 dual-view annotation on the 2026-09-22 router

### View 1 — N-1 / 2026-09-22 router state

The router remains the point-in-time document/authority map for that review cut.

### View 2 — N / 2026-09-23 current interpretation

Stage D / 2024-Q4 and the A→D longitudinal material are later current state. They may update current routing, but do not retroactively become 2026-09-22 evidence.

```text
N_MINUS_1_ROUTER_STATE
+
N_CURRENT_ROUTER_INTERPRETATION
!= EARLIER_AVAILABILITY_REWRITE
!= CLAIM_ACCEPTANCE
```
## 2026-09-24 A1 full-period reconciliation

Cutoff: 2026-09-23.

Re-read the complete September Stage A→D evidence-research sequence together with claim/evidence records, source registers, reconstructions, reviews, syntheses, handoffs, current manifest/router and longitudinal owners.

```text
CLAIM_INDEXED
!= CLAIM_TRUE
EVIDENCE_LINKED
!= EVIDENCE_SUFFICIENT
PROVENANCE
!= TRUTH
VERIFICATION
!= SCIENTIFIC_ADJUDICATION
TRANSFER
!= ACCEPTANCE
```

No external audit file is created. Earlier ambiguity, conflicts and point-in-time evidence remain preserved.
## Stage E current document-routing reconciliation — 2026-09-24

Current frontier-research documentation now includes `stage-e-2025-q1/` and `longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q1.md`.

The earlier same-day A2 observation that no Stage E path existed remains valid at that earlier cut. Later research delivery advances current routing only.

```text
STAGE_E_RESEARCH_PRESENT
!= CLAIM_TRUE
!= EVIDENCE_SUFFICIENT
!= SCIENTIFIC_ADJUDICATION
!= RUNTIME_CHANGE
```
## Stage F current document-routing reconciliation — 2026-09-25

Current frontier-research documentation now includes `stage-f-2025-q2/` and `longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q2.md`.

Stage E remains preserved point-in-time research. Stage F advances current research routing only.

```text
STAGE_F_RESEARCH_PRESENT
!= CLAIM_TRUE
!= EVIDENCE_SUFFICIENT
!= SCIENTIFIC_ADJUDICATION
!= RUNTIME_CHANGE
```


## Stage G current document-routing reconciliation — 2026-09-26

Current frontier-research documentation now includes `stage-g-2025-q3/` and `longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q3.md`.

Stage A→F evidence research remains preserved point-in-time documentation. Stage G advances current routing only.

```text
STAGE_G_RESEARCH_PRESENT
!= CLAIM_TRUE
!= EVIDENCE_SUFFICIENT
!= PRODUCTION_SECURITY_RESULT
!= GENERAL_AGENT_COMPETENCE
!= SCIENTIFIC_ADJUDICATION
!= RUNTIME_CHANGE
```


## Stage H current document-routing reconciliation — 2026-09-28

Current `main` contains `maintenance/frontier-research/stage-h-2025-q4/`, and `maintenance/frontier-research/LONGITUDINAL_INDEX.md` already records the Stage H / 2025-Q4 relation in the current documentary lineage.

The current `maintenance/frontier-research/longitudinal/` directory still ends at `LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q3.md`. This reconciliation therefore does **not** infer, manufacture, or claim an A→H longitudinal synthesis artifact that is not present.

Stage H remains `NON_NORMATIVE / SEARCH_BOUNDED` frontier-research documentation. This correction repairs current routing metadata only; it does not change implementation, machine-contract semantics, active research/communication contracts, release authority, reproduction status, or scientific validity.

```text
Provenance != Truth
claim transfer != acceptance
evidence presence != entailment
maintenance clean != scientific validation
Stage H presence != runtime capability
LONGITUDINAL_INDEX relation != synthesis artifact presence
historical stage record != current runtime authority
```


## September natural-month close — 2026-09-30

On the natural final calendar day of September, current temporal state is `calendar-month-close`. Earlier `month-to-date` statements remain point-in-time observations for their declared cutoffs and are not rewritten retroactively.

This is a temporal/current-state reconciliation only. It does not change implementation semantics, capability calibration, active subject-specific contracts, closed August stage status, frontier-research authority, reproduction status, or scientific validity.

```text
Provenance != Truth
claim transfer != acceptance
evidence presence != entailment
maintenance clean != scientific validation
calendar-month close != reproduction
calendar-month close != runtime validation
historical month-to-date observation != current month-close state
```

The current machine-readable temporal owner is `MANIFEST.yaml`; `calibrated: "2026-09-22"` remains unchanged because maintenance freshness alone is not a capability/profile/architecture recalibration trigger.

## October month-open reconciliation — 2026-10-01

On 2026-10-01 (Asia/Shanghai), September's natural calendar-month close remains point-in-time evidence while the current October calendar state returns to `month-to-date`.

This repair changes current temporal routing only. It does not change dependency/claim/evidence implementation, active machine contracts, evidence acceptance semantics, closed August-stage status, frontier-research authority, reproduction status, or scientific validity.

```text
current implementation > machine contracts > current maintenance/authority records > historical snapshots
Provenance != Truth
claim transfer != acceptance
evidence presence != entailment
maintenance clean != scientific validation
month-to-date != runtime validation
historical month-close evidence != current calendar state
```

The machine-readable temporal owner is `MANIFEST.yaml`. The dated reconciliation record is `maintenance/OCTOBER_OPEN_RECONCILIATION_2026_10_01.md`.


## Special historical-narrative closeout — 2026-10-04

Current authority review confirms that Stage H / 2025-Q4 is already part of the active frontier-research documentary lineage. The longitudinal index identity header is synchronized to A→H.

The separate additive longitudinal synthesis artifact remains bounded to A→G / 2025-Q3. Stage H presence does not authorize inference of an A→H synthesis.

```text
LONGITUDINAL_INDEX_A_TO_H
!= LONGITUDINAL_SYNTHESIS_A_TO_H

STAGE_H_DOCUMENTATION
!= RUNTIME_CAPABILITY
!= SCIENTIFIC_VALIDATION
!= INDEPENDENT_REPRODUCTION
```

Historical `FRONTIER_ALIGNMENT.md`, the August stage-maintenance index and earlier consolidation snapshots remain point-in-time historical documents and are not rewritten.

The machine-readable `MANIFEST.yaml` temporal `as_of` is intentionally not advanced solely for this narrative closeout because its declared meaning is last explicit calendar-state reconciliation, not a maintenance heartbeat.

No Stage I, runtime result, scientific-validation result or reproduction result is created.

## October–November maintenance reconciliation — 2026-11-30 (as-of)

Observation: 2026-11-30T00:05:20.583Z (UTC), logical date 2026-11-30 Asia/Shanghai; inspected main `68dbb5bf33e6fb6c7ad00de147476149eabc46a0`. This is an explicit current calendar-state reconciliation, not a daily heartbeat or a replay of historical maintenance.

- The date-only classifier in `core/maintenance_cadence.py` labels 2026-10-31 and 2026-11-30 `calendar-month-close`, and 2026-11-01 / 2026-12-01 `month-to-date`. The current temporal fields in MANIFEST are aligned to the November 30 date label. The August stage-close fields and capability calibration are preserved.
- October calendar window has elapsed; October historical execution completeness is UNKNOWN where original receipts are unavailable. November natural-month FINAL remains NOT_DUE at this morning observation (before 2026-12-01T00:00:00+08:00). A last-day calendar label is not a completed monthly audit or full-day execution receipt.
- Daily: closed-PR metadata from the October–November window includes [#165](https://github.com/lostlight530/epistemic-pipeline/pull/165), [#190](https://github.com/lostlight530/epistemic-pipeline/pull/190), [#279](https://github.com/lostlight530/epistemic-pipeline/pull/279). These are delivery evidence, not a per-day execution ledger. Missing original external runner receipts are EXECUTION_NOT_OBSERVED, not a reconstructed PASS or FAILED.
- Weekly: all 27 configured canonical paths were present in the pinned nontruncated tree; this is path inventory, not full semantic validation. The 10 dated first-level maintenance documents in this window were retrieved and their scope/identity screened. D7/D10/D14 and the November 28 operational audit retain their original independent audit roles and cutoffs, and are not counted as native Weekly or Monthly execution. The remaining A2 branch differs only in its historical annotation and is 31 commits behind this base; it does not overlap this correction.
- Monthly: retain [October month-open](../../maintenance/OCTOBER_OPEN_RECONCILIATION_2026_10_01.md) and [temporal semantics reconciliation](../../maintenance/TEMPORAL_AS_OF_SEMANTICS_RECONCILIATION_2026_10_04.md) as original observations. The current calendar state is reconciled here rather than rewriting those dated records. October final execution and November full-month execution are not established by this inventory.
- Verification: GitHub state, canonical path inventory, dated-record identity screening and current source/contract reading executed; seven cases executed once against the shared transcribed date classifier in Python 3.13.5 (exit 0), not three native checker runs. Full checkout blocked by DNS in the execution environment; native checker, suite, CLI, evidence runtime and scientific reproduction NOT_EXECUTED. Overall PARTIAL_VERIFIED.

No new historical Daily, Weekly or Monthly records, A1/A2 output, Stage research, scientific result or merge receipt is implied by this correction. Provenance is not truth; claim transfer is not acceptance.

## December 31 bounded maintenance reconciliation — 2026 close preparation

Observation: 2026-12-31T06:37:43Z UTC (14:37:43 Asia/Shanghai), inspected main [`34158629088efaf7b3d3651ef5ed2d83d7096de8`](https://github.com/lostlight530/epistemic-pipeline/commit/34158629088efaf7b3d3651ef5ed2d83d7096de8), complete tree `1e98b139478b93b8085a97185a9ecda6608c45b1`, 476 tracked blobs; no open PR at baseline. This explicit calendar snapshot reconciles the December last-day label in `MANIFEST.yaml`; capability calibration and the closed August phase remain unchanged.

- The actual local Daily, Weekly and Monthly scanner runs used Python 3.13.5 and caller date 2026-12-31 in an isolated checkout. Each returned `calendar-month-close` and the configured historical August phase `closed`, with 0 errors, 0 warnings and 3 informational findings (negative-control/historical evidence where applicable, advisory capability-calibration age). Weekly and Monthly each produced 27 configured baseline hashes and four historical inventory entries. These are structural as-of checks, not proof of a completed day, week, natural month or scientific reproduction.
- The [D30 independent audit](../../maintenance/frontier-research/annotations/2026-12-30_D30_PERIODIC_AS_OF.md) retains its actual earlier cutoff. All 60 registered A1/A2 path/blob identities through Dec30 matched the inspected tree. December now has 31 distinct dated pairs / 62 retained A records; the two Dec31 paths matched the actual merged-file identities in [A1 #399](https://github.com/lostlight530/epistemic-pipeline/pull/399) and [A2 #400](https://github.com/lostlight530/epistemic-pipeline/pull/400). This is a custody/relation check, not a fresh reconstruction of the original 60 executions. The D7/D10/D14/D20/D28/D30 identities and historical scopes remain unchanged.
- [Stage L December MTD research](../../maintenance/frontier-research/stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md) and the [Dec30 annual YTD synthesis](../../maintenance/frontier-research/longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-12-30.md) retain their selected-source cutoff 2026-12-27T03:01:25.529Z. The Dec31 maintenance observation does not extend the external acquisition window or create a new research Part, Stage synthesis, handoff, publication or annual final. Approval, observed effect, retained evidence and evaluated claim remain separate
- W53 extends across year-end, and the December/2026 natural window does not elapse until 2027-01-01T00:00:00+08:00; no final closure before the actual end, and no historical Daily/Weekly/Monthly execution inferred from a date label. Original predecessor records remain intact.

中文：本次按实际本地扫描与固定 Git 证据完成 12 月 31 日收尾前维护和现行日历快照对账，保留独立 A1/A2、D 系列、原生三种维护及 Stage 研究的不同证据身份；W53、12 月、2026 年和 Stage L 尚不作最终结算，不改变源代码、科研来源、发行记录和历史截止时间

## 2027-01-01 calendar-state readback

The local read-only weekly structural scanner was run with caller date 2027-01-01 in the isolated checkout (Python 3.12.16). It returned month-to-date for the January calendar and closed for the distinct configured August 2026 stage, 0 errors / 0 warnings / 3 informational findings, 27 configured baseline hashes and four retained history entries. These establish scanner semantics, not completion of January, an ISO week or a research experiment. The prior Dec31 state is retained above at its observation cutoff. [Stage L post-window documentary review](../../maintenance/frontier-research/stage-l-2026-q4/RESEARCH_REVIEW.md#2027-01-01-post-window-documentary-review) is a separate research record.
