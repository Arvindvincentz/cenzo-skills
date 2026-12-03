---
name: agentic-ai
description: Design, build, evaluate, and harden AI and agentic applications—covering action-space & tool-schema design, structured observation/error-recovery contracts, streaming chat & resumable state, human-in-the-loop approvals, durable execution, context budgeting, and deterministic agent eval harnesses. Use when building LLM apps, multi-agent workflows, tool-calling backends, or AI productivity assistants.
sources:
  - ECC-main/ECC-main/skills/agent-harness-construction/SKILL.md
  - ECC-main/ECC-main/skills/agent-eval/SKILL.md
  - cloudflare/skills/agents-sdk/SKILL.md
---

# Agentic AI & LLM Application Engineering

Build reliable, observable, and cost-bounded AI/agentic applications with typed tool contracts, streaming/durable execution, human-in-the-loop gates, and reproducible evaluation harnesses.

## When to Use

- Designing tool definitions, action spaces, and structured LLM outputs for an agentic app
- Building streaming chat interfaces, resumable streams, WebSocket/RPC agent state, or durable multi-step workflows
- Adding human-in-the-loop approval gates, retries/backoff, queues, or context-compaction strategies
- Setting up deterministic eval harnesses (`pass@1`, `pass@3`, cost, latency) to prevent prompt/model regressions

## Core Workflow

### 1. Action Space & Tool Contract Design
- **Schema-First & Narrow:** Use stable, explicit tool names with narrow, typed input schemas and deterministic output shapes; avoid catch-all tools unless isolation is impossible.
- **Right-Sized Granularity:** Use micro-tools for high-risk operations (deploy, migrations, permissions), medium tools for common read/edit/search loops, and macro-tools only when round-trip latency dominates.
- **Structured Observation Format:** Return consistent tool responses containing `status` (`success` | `warning` | `error`), a one-line `summary`, `next_actions`, and `artifacts` (file paths / IDs).
- **Error Recovery Contract:** Every error path must include a root-cause hint, a safe retry instruction, and an explicit stop condition.

### 2. Orchestration, Streaming & Durable Execution
- **Hybrid Execution:** Combine ReAct planning for uncertain paths with typed function/tool calling for deterministic execution; pair with `mcp-builder` for external MCP tool integrations.
- **Streaming & State Sync:** Use resumable streams and explicit state validation (`validateStateChange`) so disconnects or invalid client mutations never corrupt agent state.
- **Durable Long-Running Tasks:** Run multi-step background work in durable workflows/queues with exponential backoff + jitter retries; isolate high-risk actions behind **human-in-the-loop** approval gates with explicit timeouts.
- **Context Budgeting:** Keep the system prompt minimal and invariant; load large instructions on demand via skills/references rather than inlining, and compact state at phase boundaries.

### 3. Evaluation Harness & Regression Gates
- **Declarative Task Suites:** Define reproducible eval tasks with target inputs, expected constraints, and deterministic judges (unit tests, schema checks, regex/AST assertions, or LLM-as-judge with pinned baselines).
- **Track Core Metrics:** Measure **completion / pass rate (`pass@1`, `pass@3`)**, **consistency** across repeated runs (e.g., 3/3), **retries per task**, **wall-clock latency**, and **token/API cost per successful task**.
- **Isolated Runs:** Execute evals in isolated git worktrees or mocked MCP sandboxes so runs never interfere with each other or mutate production state.

## Rules & Checklists

- [ ] **Typed Tools & Recovery:** All tools have narrow schemas, deterministic return shapes, and explicit stop conditions on error.
- [ ] **Human-in-the-Loop:** Destructive, billing, external-write, or permission-changing actions require explicit user approval before execution.
- [ ] **Resumable & Bounded:** Streaming supports reconnect/resume; loops have max-step, retry, and token/cost budgets.
- [ ] **Eval Gate:** Prompt, model, or tool changes are benchmarked against a reproducible eval suite (`pass@1`, latency, cost) before shipping.

## Anti-Patterns

- **Never ship prompt/model changes on "vibes"** without measuring pass rate, consistency, latency, and cost on a task suite.
- **Never expose raw, unvalidated catch-all shell/DB tools** without narrow schemas, permission boundaries, or human approval gates.
- **Never inline huge static docs into the system prompt** or let agent loops run unbounded without max-step/cost caps.
