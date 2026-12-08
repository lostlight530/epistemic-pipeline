# Document/code maintenance — 2026-12-08

Repository: epistemic-pipeline
Task: configured Daily maintenance; Weekly/Monthly scans are AS_OF structural checks, not final W50 or December settlement
Base source: 77a7dff6d876dd1b7b9bc9b3e82493211155e1a8
Producer: Codex / maintainer-requested maintenance

## Reproduced defect
All three configured cadence commands returned exit 1 before this repair. The only error was the literal fixture counters preserved in the dated Dec01 reconciliation's Dec05 lexical control table. These are deliberate negative examples, not active exported profiles.

## Minimal correction
The scanner recognizes only the two named fixture tokens in the explicitly marked lexical-control table of a dated document/code reconciliation. It emits an informational negative-control reference, retaining the token and source path. All other matches still use existing active/historical classification. Real active-profile violations remain errors, including a genuine counter in the same dated report.

## Actual regression evidence
New four-case regression failed in the baseline (two subcase failures), then passed after the code change. Cases cover marked dated evidence, unmarked prose, active source and mixed evidence plus a real active counter. One shared regression design per repository is not three independent scientific experiments.

| Cadence | Actual exit | Finding counts |
| --- | --- | --- |
| daily --as-of 2026-12-08 | 0 | {"error":0,"warning":0,"info":3} |
| weekly --as-of 2026-12-08 | 0 | {"error":0,"warning":0,"info":3} |
| monthly --as-of 2026-12-08 | 0 | {"error":0,"warning":0,"info":3} |

Execution used existing Python 3.12.16 and selected current-remote input copies; original sandboxes and original evidence were not overwritten. No dependency installation, new scheduler, workflow or merge gate was added. Calibration data and historical Epistemic tags are preserved; no capability refresh or Stage success follows from these scans.

## Limits, risk and rollback
No external provider, rendering, benchmark, authority or scientific-reproduction execution. The rule is limited to two named fixture values and explicit dated control-table context; it does not exempt arbitrary records or active code. Recover via a normal focused revert of this repair, without deleting historical evidence.
