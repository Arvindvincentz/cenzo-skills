---
name: compact
description: Summarize and compact a long conversation into a lossless, structured state snapshot (goal, locked decisions, modified files, code map, remaining steps, and verification status) so work can continue cleanly in a fresh context without losing critical details. Use when the user invokes /compact or asks to compact, summarize, or checkpoint the current session.
---

# Compact Session State

Produce a concise, high-signal state snapshot that preserves every fact needed to resume without re-reading the entire history.

## Rules
1. **Only state verified facts.** Every file path, symbol name, command result, and test status must come from files read/written or tool output in this session. Mark unverified items explicitly.
2. **Preserve exact constraints.** Never drop user-approved specs, non-goals, or hard rules.
3. **Omit chatter.** Drop dead ends and superseded drafts unless a failed attempt explains why a constraint exists.

## Output Template
```markdown
## 1. Goal & Scope
- Core objective and active constraints/non-goals.

## 2. Decisions Locked
- Key architectural, UX, or scope decisions already confirmed.

## 3. Files & Artifacts
- `path/to/file` — what changed or why it matters (with line ranges if relevant).

## 4. Code Map / Key Findings
- Exact symbols, entrypoints, config flags, or environment quirks discovered.

## 5. Verification Status
- Commands/tests run after the last edit and their exact observed outcome (or `NOT RUN`).

## 6. Next Steps
1. Exact next concrete action.
2. Remaining steps in order.
```
