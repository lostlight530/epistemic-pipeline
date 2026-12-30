# Epistemic runtime Tool / CLI / Agent console

## Dependency failure contract / 依赖不可用

Lazy-import failures return `status=error`, `result=null`, and `error.code=DEPENDENCY_UNAVAILABLE` from `execute_tool_call`. No graph execution, claim acceptance, provider call or package installation is inferred. Resolve the runtime environment separately from claim/evidence validation.

缺失依赖属于执行环境失败，不是 claim 被反驳或已验证，也不触发自动安装

## 中文技术对应 / Chinese subject counterpart

**具体责任 / Owning subject:** 本地工具和 CLI 的 allowlist、参数校验与执行回执是不同状态，示范接口不是外部 Agent 服务

**English owner:** Epistemic runtime Tool / CLI / Agent console

**可重复检查 / Reproducibility:** 应先固定 Graph/profile、state、checkpoint 及上下游 sidecar 的精确版本和 bytes，再按原文命令判断返回结果，不能把测试定义、Provider 说明或高分视为已经独立复现 / Freeze actual source and sidecar identity, execution inputs, real receipts and unknown outcomes, a declared audit cannot certify truth

| English chapter / 原章节 | 中文对应定位 / Chinese meaning |
| --- | --- |
| Where this sits | 本地 CLI 与原生图执行的职责边界 |
| Registered tools | graph_inspect 与 claim_transfer 两项注册工具 |
| CLI: immediate practical use | YAML 图、声明侧车与参数文件调用 |
| Programmatic Agent binding (no vendor SDK needed) | tool_definitions、execute_tool_call 接口 |
| Agent plan harness: human collaboration and bounded execution | 1–16 步计划的预检、批准与失败保留 |
| Stable result contract | status、valid、退出码和报告路径 |
| UI style and accessibility scope | 目录、工具描述、审批与执行标签的区别 |
| Test and operational verification | 本地回归与独立验收的区别 |

**保存不确定性 / Preserve unknowns:** 原始冲突、缺失来源、非概率 score 与失败注入观察保持各自身份，本节不新增科学或外部效果验证 / Historical and local evidence states are not silently promoted


> Current implementation surface · 2026-10-19 · `epistemic-pipeline/tool-adapter`

## Where this sits

```text
caller / human / independent agent
    ├─ import agent_tools.tool_definitions() → JSON Schema declarations
    ├─ import agent_tools.execute_tool_call(name, arguments)
    └─ tool_cli.py (JSON / styled terminal / offline HTML)
                    ↓
          explicit allowlist dispatch
                    ↓
             existing core modules
                    ↓
        typed result + explicit error/domain finding
```

This is an **opt-in, local, synchronous** tool adapter. The caller orchestrates model decisions, approvals and persistence. No background agent, scheduler, online gateway, MCP server, remote model SDK, external provider authentication, unrestricted shell or automatic repository edits are introduced.

## Registered tools

`graph_inspect` loads a declared local YAML graph and reports structural validity, deterministic ordering, parallel groups, and critical path without executing LLMs. `claim_transfer` delegates to `core.claim_transfer.build_claim_transfer` and preserves existing claim evidence/ambiguity constraints without acceptance or verification.

Tool names, required arguments and JSON Schema are inspected with `list` and `describe`. The registry rejects unknown tool names, unexpected argument keys, wrong value types and malformed JSON before calling implementation. Runtime paths are caller-supplied and are *not* sandboxed; execute only with appropriate filesystem permissions and inspect untrusted inputs independently.

## CLI: immediate practical use

From this repository root with its existing Python dependencies installed:

```bash
python3 tool_cli.py list --format text
python3 tool_cli.py describe graph_inspect
python3 tool_cli.py invoke graph_inspect --args '{"graph":"graphs/diamond.yaml"}' --format text
python3 tool_cli.py invoke claim_transfer --args '{"claim_audit":"evidence/example.claim-audit.json","claim_ids":["claim-1"],"purpose":"downstream figure selection"}'
```

**JSON-first automation** (single JSON object on stdout, no ANSI escape sequences):

```bash
python3 tool_cli.py list
python3 tool_cli.py invoke graph_inspect --args-file request.json > result.json
cat request.json | python3 tool_cli.py invoke graph_inspect --args-file - > result.json
```

To generate a **standalone offline UI report**:

```bash
python3 tool_cli.py invoke graph_inspect --args '{"graph":"graphs/diamond.yaml"}' --format html --output output/tool-inspection.html
```

Open the resulting HTML file locally. It is a static report; it does not fetch content, execute JavaScript, host a server or provide live agent control.

The CLI resolves the requested `--output` against the explicit request/plan and recognized input-file arguments. Otherwise it writes a temporary sibling and replaces the report path atomically; an existing unrelated destination may be replaced. Use an authorized scratch/report location, not governed inputs or historical records. The guard is not a filesystem sandbox or a guarantee against concurrent filesystem changes.

## Programmatic Agent binding (no vendor SDK needed)

```python
import json
from agent_tools import tool_definitions, execute_tool_call

definitions = tool_definitions()  # agent/model-side function declarations
assert len(definitions) == 2

# The caller chooses an allowlisted function and supplies validated arguments.
name = "graph_inspect"
arguments = { "graph": "graphs/diamond.yaml" }
result = execute_tool_call(name, arguments)
assert result["tool"] == name
print(json.dumps(result, ensure_ascii=False))
```

Stringified JSON arguments are also supported for provider-neutral function-call transport, but there is no built-in provider loop, approval policy, retry orchestration or MCP protocol conformance.

## Agent plan harness: human collaboration and bounded execution

`agent_plan.run_plan(plan, approved=False)` preflights a caller-authored plan of **1–16** allowlisted tool calls without invoking any tool. It returns `APPROVAL_REQUIRED` with the proposed arguments. Unknown tool names, invalid arguments, unexpected keys or more than 16 steps are rejected before execution.

```json
{
  "purpose": "review declared local research assets",
  "on_error": "stop",
  "steps": [
    {"tool": "graph_inspect",
     "arguments": {"graph":"graphs/diamond.yaml"}}
  ]
}
```

Save this object as `plan.json`, then review before explicitly approving:

```bash
python3 tool_cli.py plan --plan-file plan.json --format text
python3 tool_cli.py plan --plan-file plan.json --approve --format json
python3 tool_cli.py plan --plan-file plan.json --approve --format html --output output/approved-plan.html
python3 -m unittest tests.test_agent_plan -v
```

`--approve` is **caller-granted approval, not authenticated human identity or remote authorization**. It is deliberately opt-in. On execution, each step returns its own original tool envelope; a failed domain check is retained as a failed step. `on_error: stop` is the default; `continue` must be specified explicitly. No hidden retries, parallel branches, autonomous model reasoning, durable execution, background scheduling or arbitrary shell are implied.

The Agent plan is a narrow caller-to-tool **Harness**, not a replacement for `epistemic-pipeline`'s native StateMachineEngine nor an MCP host. A caller that requires persistent state must separately store and validate the returned JSON.

## Stable result contract

```json
{
  "profile": "epistemic-pipeline/tool-adapter",
  "tool": "an-allowlisted-tool",
  "status": "ok",
  "result": {},
  "error": null,
  "scientific_validity_claim": false,
  "remote_provider_called": false
}
```

The execution status reports whether **tool invocation succeeded**, not whether domain findings passed. For CLI automation, exit 0 means the requested operation returned `status: ok` without a domain-failure predicate. For `list` or `describe`, this is catalog or description success, not tool execution. Exit 1 includes invocation errors, domain failures, and an unapproved plan (`status: approval_required`, `APPROVAL_REQUIRED`), which invokes no tools. Exit 2 means the requested output could not be written, including an input-path collision. Error responses include `error.code` such as `UNKNOWN_TOOL`, `INVALID_ARGUMENT` or `EXECUTION_FAILED`. Failures are valid evidence and must not be rewritten into successes.

`graph_inspect` does not run state transitions, providers, traces, checkpoints or scientific verification. `valid:false` is a domain-failure signal and CLI exit status 1. Omitting `claim_ids` means all indexed source claims are selected; never imply selection is acceptance.

## UI style and accessibility scope

The console shares a single visual language across all three repositories:

| Surface | Design | Reliability boundary |
|---|---|---|
| `--format json` | stable key structure, machine-readable, no decorative output | interpret the operation status and domain findings separately; neither certifies scientific truth |
| `--format text` | compact cyan console frame; CATALOG LISTED, TOOL DESCRIBED, NEEDS APPROVAL, EXECUTED, PLAN EXECUTED or CHECK FAILED | ANSI only for interactive TTY, removable with `--no-color` or `NO_COLOR` |
| `--format html` | navy/teal editorial style, responsive cards, system typography, auto light/dark mode, readable monospace blocks | local static HTML with escaped user data and **no scripts** |

Color is never the only status indicator. A result can be `EXECUTED` while its research/diagnostic meaning stays bounded; a human should still review the original evidence and source.

## Test and operational verification

```bash
python3 -m unittest tests.test_tool_cli -v
python3 tool_cli.py list
python3 tool_cli.py list --format html --output output/tool-catalog.html
```

These are executable instructions, **not a claim that any runner, GitHub Actions, security review or independent reproduction passed**. The adapter is optional and deliberately does not alter the canonical scientific/runtime paths.

For the three-repository chain, produce upstream artifact/claim/figure sidecars with each repository's native runtime first; then use these explicit read/transfer tools for portable handoffs. There are no hidden direct cross-repository imports, shared secrets, or automatic promotion of source evidence into scientific truth.
