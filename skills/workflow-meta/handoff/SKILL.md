---
name: handoff
description: Create a self-contained handoff document or starter prompt for a new chat or another agent so they can immediately pick up the task with full context, exact file paths, constraints, and verification requirements. Use when the user invokes /handoff or asks to hand off work to a new session or teammate.
---

# Session Handoff

Generate a standalone handoff brief that a fresh agent (with zero prior memory of this conversation) can execute immediately.

## Workflow
1. **Verify current workspace state** (`git status --short`, active branch, and any uncommitted edits) before writing the handoff.
2. **List only confirmed artifacts and paths** — never cite files or test results from memory.
3. **Include a copy-pasteable starter prompt** at the end so the user can launch the next chat in one paste.

## Handoff Structure
```markdown
# Handoff: <Task Title>

## Context & Objective
- What is being built/fixed and why.
- Approved spec/plan path (if any).

## Workspace & Branch State
- Repo root, active branch, clean vs dirty files.

## Completed Work
- Exact files created/modified and what each does.

## Open Work & Blockers
- Remaining tasks in priority order.
- Any unresolved questions or environment blockers.

## Verification State
- What has already passed (exact command + output) vs what still needs to be run.

## Starter Prompt for Next Session
> Continue `<task>` in `<repo-path>`. Read `<spec/file>` first, then execute `<first concrete step>`.
```
