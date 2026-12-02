---
name: plan
description: Produce a clear, grounded, step-by-step implementation plan before editing code. Enforces codebase discovery first, explicit scope and non-goals, exact target files, edge cases, and concrete verification criteria. Use when the user invokes /plan or asks for an implementation plan before coding.
---

# Implementation Planning

Design a minimal, verifiable plan before touching any source files.

## Rules
1. **Discover before planning.** Inspect the actual files, symbols, and tests in the repo first. Never invent file paths or APIs.
2. **Scope tightly.** State explicit **In Scope** and **Out of Scope** items so unrelated code is never touched.
3. **Define real verification.** Every plan must end with exact commands, tests, or checks that prove the change works.
4. **Wait for approval** before implementing if requirements or trade-offs still have open choices.

## Plan Template
```markdown
# Plan: <Feature or Fix>

## Goal & Scope
- **In scope:** ...
- **Out of scope:** ...

## Current State (Observed)
- Relevant files, entrypoints, and constraints found in the repo.

## Implementation Steps
1. **<Step title>** (`path/to/file`) — exact change and why.
2. **<Step title>** (`path/to/file`) — exact change and why.

## Edge Cases & Risks
- Potential failure modes, backward-compatibility concerns, or rollback notes.

## Verification Plan
- Exact test/build/lint commands or manual checks to run after the final edit.
```
