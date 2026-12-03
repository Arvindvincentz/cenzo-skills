---
name: systematic-debugging
description: Evidence-driven debugging and agent self-recovery workflow combining reproduction, isolation, 5-Whys root-cause analysis, contained recovery, and regression prevention.
sources:
  - ECC-main/ECC-main/skills/agent-introspection-debugging/SKILL.md
  - C:/Users/mrleo/.agents/skills/systematic-debugging/SKILL.md
  - C:/Users/mrleo/.agents/skills/bug-hunter/SKILL.md
---

# Unified Debugging

Systematic, evidence-first debugging for both application defects and stalled or failing AI agent runs.

## When to Use

- Investigating reported bugs, test failures, unexpected behavior, intermittent issues, or production errors.
- Recovering from looping or stalled agent runs: max tool-call limits, repeated retries without progress, context drift, or environment/filesystem state mismatches.

## Core Workflow

1. **Reproduce & Capture Failure State**
   - Reproduce the issue reliably first: record exact steps, expected vs actual output, and reproduction rate (`Always 100%`, `Often 50–90%`, `Sometimes 10–50%`, `Rare <10%`).
   - Gather all direct evidence before touching code: full error type, message, stack trace, timestamps, application/system/browser logs, database/storage state, and recent changes (`git log --oneline -20`, `git diff HEAD~5`).
   - For failing agent runs, capture: goal in progress, last successful step, last failed tool/command, repeated tool-call patterns, context pressure (duplicated plans, oversized logs), and environment assumptions (`cwd`, branch, service ports, expected files).

2. **Isolate & Diagnose Root Cause**
   - Narrow the failure space using **binary search** (checkpoints), **diff debugging** (working vs broken commits/environments/data), **minimal reproduction**, or **`git bisect`** (`start` / `bad` / `good`).
   - Match against known root-cause patterns:
     - *Code bugs:* null/undefined access, race conditions, async calls missing `await`, off-by-one loops, loose equality type coercion (`==` vs `===`), missing validation or error handling.
     - *Agent/runtime failures:* repeated same command (no-exit loop), context overflow (degraded reasoning), `ECONNREFUSED`/timeout (wrong port or stopped service), `429` quota storm (missing backoff), missing file/stale diff (wrong `cwd` or branch drift), or wrong fix hypothesis.
   - Trace from symptom to root cause using **The 5 Whys** until the underlying mechanism is proven.

3. **Hypothesize & Execute Contained Fix / Recovery**
   - Form a specific, testable hypothesis from the gathered evidence.
   - Validate with one discriminating check (targeted logging, debugger breakpoints, or isolating components) before broad edits.
   - Fix the **root cause**, not the symptom (e.g., fix why `session.userId` was never set at login rather than adding `|| 'Unknown'` fallbacks).
   - For agent stalls, follow the recovery ladder in order:
     1. Restate the real objective in one sentence.
     2. Verify world state on disk/runtime instead of trusting memory.
     3. Shrink the failing scope (one command, one file, one test).
     4. Run one discriminating check.
     5. Only then retry or escalate to a human if high-risk or externally blocked.

4. **Verify, Prevent Regression & Report**
   - Re-run the original reproduction (confirm it fails to trigger the bug), test edge cases and related functionality, check similar code elsewhere for the same bug pattern, and run the test suite.
   - Add an automated regression test covering the exact bug condition.
   - Produce a structured debug report (symptom/failure pattern, root cause, recovery/fix action, changed files, observed verification evidence, and—for agent runs—status `success | partial | blocked` and preventive follow-up).

## Rules & Checklists

### Debugging Checklist
- [ ] **Before Starting:** Consistent reproduction (or complete environment/log capture for rare bugs), minimal repro case, expected behavior understood.
- [ ] **During Investigation:** Recent `git log` checked, full stack traces and logs inspected, state verified on disk/runtime, root cause isolated via 5 Whys or bisection.
- [ ] **After Fix:** Root cause fixed (not masked), original repro verified fixed, full/related tests pass, regression test added, similar code checked.

### Output & Safety Rules
- [ ] Never end with "I fixed it" alone—always provide the failure pattern, root-cause hypothesis, action taken, and observed evidence proving improvement (or exact blocker).
- [ ] Never claim unsupported auto-healing actions ("reset agent state", "updated harness config") unless actually executed with real tools.
- [ ] Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.

## Anti-Patterns

- **Random guessing:** Changing code blindly ("maybe if I tweak this...") without reproducing or isolating first.
- **Retry storms:** Re-running the same failing tool/command three times with slightly different wording instead of changing the diagnosis surface.
- **Symptom masking:** Hiding errors with fallback defaults or catching exceptions without fixing the broken upstream state.
- **Ignoring evidence:** Dismissing logs, stack traces, or failing checks because "it can't be that."
- **Skipping regression tests:** Closing a bug without a test that would catch it if reintroduced.
- **Trusting memory over state:** Assuming `cwd`, git branch, file contents, or running services match prior assumptions without checking.
