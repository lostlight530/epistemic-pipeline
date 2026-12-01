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
