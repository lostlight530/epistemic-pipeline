# 2026-12-01 document/code maintenance reconciliation

- Repository: epistemic-pipeline
- Producer: Codex, maintainer-requested maintenance
- Base main: 32a6b0847ac4e2d91cccf805ffdcdc6051e88781
- Logical date: 2026-12-01 Asia/Shanghai
- Scope: existing maintenance scanner and document/profile classification only
- Result: REPAIR / configured structural maintenance checks have zero errors
- Scientific result: NOT_ASSESSED_BY_THIS_MAINTENANCE

## Confirmed issue and correction
The decorative-project-version expression matched the repository segment of a genuine GitHub release URL, such as a date-tagged archived software release
A URL path is not an internal project profile counter; the corrected expression requires a standalone profile-token boundary
Existing current profile counters still remain errors

Frozen files under docs/03-maintenance-and-audit/history/ retain original content and terminology
Their matched historical profile counters are still reported, explicitly marked historical_evidence_only and informational instead of requiring a historical rewrite
Path-containment and symlink checks are unchanged; no history is deleted or exempted from path safety

## Actual configured verification
Executed locally in an isolated full-history copy at the base above:
- python -B core/maintenance_cadence.py daily --as-of 2026-12-01
- python -B core/maintenance_cadence.py weekly --as-of 2026-12-01
- python -B core/maintenance_cadence.py monthly --as-of 2026-12-01

Reports were directed outside the repository and not committed
Before correction: all three cadences exited 1 with decorative-version errors
After final correction: all three exited 0, error count 0, warning count 0, informational count 2
Manifest capability-calibration dates and their measured ages remain unchanged. The former stale-frontier warning used that capability date as though it were a maintenance deadline; it is corrected to manifest-capability-calibration-age informational context, consistent with existing temporal semantics
Missing or future dates remain warnings, current decorative profile counters remain errors, and historical matches remain visible under historical-profile-reference instead of active violations
The existing maintenance-cadence documentation now explains the distinction; no Manifest date or configured threshold was changed to suppress a genuine stale-source finding
No additional test framework or new test file is included; existing tests are unchanged
Full regression suite, external converters/backends/providers and independent scientific reproduction were not executed for this maintenance
GitHub execution status is checked at publication time separately, not inferred from local success

## Period and evidence boundaries
The scanner's as_of is a maintenance observation date, not new Stage research or proof that a natural-month research phase closed
Existing stage configuration and source dates are unchanged
A configured structural maintenance pass is not a scientific-quality verdict, truth adjudication, conformance certificate or independent reproduction
No Native Stage credit, A1/A2 audit credit, new research conclusion or experimental success is created by this record

## Preserved surfaces and rollback
No Actions, scheduling, dependencies, lockfiles, formal research data, historical documents or accepted experiment results changed
Real release links stay unchanged
Rollback is a normal revert of this bounded code/report commit, with historical evidence retained

## Dec05 follow-up — five-day maintenance evidence and targeted lexical control

ChatGPT cloud reviewer, 2026-12-05; continuation of original maintenance [#298](https://github.com/lostlight530/epistemic-pipeline/pull/298), not a rewrite of its Dec01 execution. Prior cloud #305/#308 documented month relations and bounded acceptance; no new audit is created here.

| Logical date | Retained evidence and interpretation |
| --- | --- |
| Dec01 | Original report above: configured daily/weekly/monthly exit1 before correction, exit0 after; error0/warning0/info2. |
| Dec02 | [#302](https://github.com/lostlight530/epistemic-pipeline/pull/302) preview reports three scans exit0; independent raw receipt UNKNOWN. |
| Dec03 | [#304](https://github.com/lostlight530/epistemic-pipeline/pull/304) records configured daily/weekly/monthly scans exit0, error0/warning0/info2. |
| Dec04 | [#307](https://github.com/lostlight530/epistemic-pipeline/pull/307) retains Dec01 repair and Stage L sources, no new Stage output; no additional scanner execution inferred from file custody. |
| Dec05 | [#310](https://github.com/lostlight530/epistemic-pipeline/pull/310) reports daily --as-of 2026-12-05 exit0, stderr empty, error0/warning0/info2. |

Current pinned [scanner](https://github.com/lostlight530/epistemic-pipeline/blob/fda3fe726f0ec56e37edbb635cd9d045db20f05d/core/maintenance_cadence.py) blob da81e5aae61fad37ee96ae1d37b283ba3b529371, [cadence configuration](https://github.com/lostlight530/epistemic-pipeline/blob/fda3fe726f0ec56e37edbb635cd9d045db20f05d/maintenance/cadence.yaml) blob 2e4fb54e2191ca38e5688b353aef13a2c336a6c9. The CLI exits 1 for error findings, not for every warning/info. Historical profile classification depends on the preserved history path; a caller-supplied as-of date is not an independent clock. Manifest calibration age is informational, not a daily heartbeat or fresh capability measurement. The configured August stage calendar is not Q4 Stage L closure.

Actual separate lexical control at 2026-12-05T06:29:53.433810Z, Python 3.13.5: transcribed the current shared expression r"(?<![\\w./:-])" + re.escape(prefix) + r"[A-Za-z0-9._/-]+(?:@\\d+|/v\\d+)\\b", using prefix epistemic-pipeline/. This executes only Python regex search, not the repository scanner or path classification.

| Constructed input | Observed match |
| --- | --- |
| epistemic-pipeline/fixture@1 | true |
| epistemic-pipeline/fixture/v2 | true |
| https://github.com/lostlight530/epistemic-pipeline/releases/tag/2026-08-31 | false |
| x-epistemic-pipeline/fixture@1 | false |
| epistemic-pipeline/fixture | false |
| backtick-quoted epistemic-pipeline/fixture@1 | true |

Six assertions passed, process exit0. These are authored lexical examples, not exhaustive parser/path-containment verification. Shared expression across three repositories is one family of controls, not three independent scientific reproductions.

Evidence-envelope boundary: the historical evidence-envelope@1/prov@2 reference is retained as information, not an active decorative-profile defect. A structurally complete envelope can still carry a claim with an old or mismatched effect receipt. Proposed negative control: fix receipt ID while varying claim/request digest and evidence revision; distinguish claim indexing, evidence support, transfer acceptance, checkpoint identity and current authorization. Preserve unsupported, conflict and missing fields rather than increasing field occupancy. No calibrated confidence, provider execution, durable effect or scientific acceptance follows from the cadence scan. Owning [assertion-basis contract](https://github.com/lostlight530/epistemic-pipeline/blob/fda3fe726f0ec56e37edbb635cd9d045db20f05d/docs/02-examples-and-contracts/ASSERTION_BASIS_AND_AUDIT_COVERAGE.md) blob db064336f45732440977c9c116a68af22fb544db.

Current disposition: original repair retained; no new confirmed code defect from this targeted control. Full scanner, Stage experiments, external toolchains and scientific verification NOT_EXECUTED in the cloud follow-up. No Manifest bump, new Stage, periodic acceptance or new A1/A2 credit. Preserve original failures, dates and original PR statistics.

## Dec07 follow-up — configuration receipt identity

- Reviewed exact `main` 9b7965e25e71a6068b4fff6ba2913deca8b132ad against the 19 merged PRs in the December 01–07 documentary and maintenance scope, including retained [Dec06 A2](https://github.com/lostlight530/epistemic-pipeline/pull/313), [Dec07 D7](https://github.com/lostlight530/epistemic-pipeline/pull/315) and [Dec07 A2](https://github.com/lostlight530/epistemic-pipeline/pull/316)
- The linked records report configured maintenance exits at their own cutoffs. This follow-up does not amend those observations or award a new A1, A2, D7 or Stage credit
- Controlled repair: the scanner now reads configuration bytes once, parses that UTF-8 snapshot, and computes the configuration receipt from those same bytes. A separate hash reread could relate the report to bytes other than those parsed; baseline file hashing is unaffected
- Ownership: scanner implementation, current cadence explanation and existing scan-scope regressions updated. Manifest dates, cadence configuration, paths, and finding severities unchanged
- Validation: the added focused regression ran in memory with Python 3.12.16 and passed. It confirmed one read, preserved CRLF/spacing in SHA-256, the parsed fixture purpose and the displayed repository-relative config path
- Full repository suite, end-to-end cadence runs, GitHub Actions, external providers and independent scientific reproduction were not executed for this follow-up
