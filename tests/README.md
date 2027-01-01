# Revision-scoped engineering tests

Tests exercise the state graph, runtime failure and provenance handling, claim/evidence transfer, CLI plans, cross-repo contracts and maintenance scanner controls. Test definitions are current verification tools, not stored execution receipts; fixture outputs are transient.

**Maintenance:** Change with implemented behavior and new reproducible regressions, and run the supported Makefile targets with actual environment. Do not treat an unexecuted or skipped check as passing.

## Governing references

- [Local test entries](../Makefile)
- [Current engineering contract](../docs/01-source-and-explanation/README.md)

## Retained contents

- [test_agent_plan.py](test_agent_plan.py)
- [test_all.py](test_all.py)
- [test_cross_repo_contract.py](test_cross_repo_contract.py)
- [test_maintenance_scan_scope.py](test_maintenance_scan_scope.py)
- [test_negative_control_evidence.py](test_negative_control_evidence.py)
- [test_provenance.py](test_provenance.py)
- [test_runtime_failure_injection.py](test_runtime_failure_injection.py)
- [test_tool_cli.py](test_tool_cli.py)
