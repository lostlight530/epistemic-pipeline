# GitHub collaboration and optional verification

This directory owns GitHub-native PR and issue forms and a single optional Tool/CLI/Agent smoke workflow. The forms are used by GitHub when contributing, not research evidence; the workflow is path-filtered or manually invoked, not a scheduled research task or mandatory scientific gate.

The PR path filter covers the runtime and executable examples, current machine contracts, and test/fixture paths, including `core/**`, `graphs/**`, `roles/**`, `states/**`, `validators/**`, `examples/**`, `tests/**`, `MANIFEST.yaml`, `CITATION.cff`, and `maintenance/cadence.yaml`. The existing explicitly named tool, dependency, documentation and workflow paths remain in scope. The recursive filters allow new legitimate files and nested extensions in these active directories to trigger the same optional checks; they do not impose an asset-count or file-type allowlist. Dated maintenance, independent research annotations and historical archives alone do not trigger this workflow. Actual check results remain scoped to their tested implementation and revision; each optional or unavailable runtime must retain its own verification status.

**Maintenance:** Change only when the contribution contract or relevant verification surface changes. ISSUE_TEMPLATE is a GitHub form-discovery directory, so no README is inserted there; workflows is a workflow-definition directory, so keep only supported workflow definitions.

## Governing references

- [Issue forms](ISSUE_TEMPLATE/)
- [Tool/CLI/Agent smoke workflow](workflows/tool-cli-agent-smoke.yml)
- [Contribution contract](../CONTRIBUTING.md)
- [Maintenance cadence](../docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md)

## Retained contents

- [pull_request_template.md](pull_request_template.md)
