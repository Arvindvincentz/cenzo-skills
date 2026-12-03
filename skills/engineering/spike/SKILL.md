---
name: spike
description: Time-boxed, throwaway experiments and prototypes to validate technical feasibility, unfamiliar APIs, performance assumptions, or architecture choices before committing to production implementation. Use when de-risking an unknown before writing production code.
---

# Engineering Spike (Throwaway Prototype)

Validate high-uncertainty technical questions quickly with isolated, disposable experiments before writing production code.

## When to Use

- Evaluating an unfamiliar SDK, API, library, or platform constraint (e.g., browser APIs, native bridges, auth flows)
- Testing whether a performance, latency, or bundle-size assumption actually holds
- Comparing 2 architectural approaches before locking a spec in `architecture-planning`

## Core Workflow

1. **Define the Question & Exit Criteria:** Write down the single technical question to answer, the success/failure threshold, and a strict time box (e.g., 30–90 minutes).
2. **Isolate the Experiment:** Work in a dedicated `spike/*` branch or `scratch/` directory—never mix spike code into `main` or active feature branches.
3. **Optimize for Speed, Not Polish:** Hardcode fixtures, skip production error-handling/lint/full test suites, and test the riskiest assumption first.
4. **Record Findings:** Summarize what worked, what failed, hard constraints/limits discovered, and the recommended production approach.
5. **Delete the Throwaway Code:** Discard or archive the spike branch/files before starting the real implementation via `architecture-planning` / TDD.

## Rules & Checklists

- [ ] **Single question** stated upfront with clear pass/fail criteria.
- [ ] **Isolated** in `spike/*` branch or `scratch/` (never merged directly to `main`).
- [ ] **Findings documented** (exact APIs, timings, limits, gotchas observed).
- [ ] **Throwaway code deleted** before production implementation begins.

## Anti-Patterns

- **Never merge spike code directly into production** ("temporary" prototypes become permanent tech debt).
- **Never spike without a clear question or time box** (turns into unfocused wandering).
