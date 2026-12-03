---
name: safe-refactoring
description: Surgical, behavior-preserving code refactoring and safe dead-code or asset removal with dependency classification, dry-run previews, patch-first execution, and verification with auto-rollback.
sources:
  - C:/Users/mrleo/.agents/skills/refactor/SKILL.md
  - C:/Users/mrleo/.agents/skills/safe-remove/SKILL.md
---

# Unified Refactoring

Gradual, test-backed structural improvement and safe, verified removal of unused code, feature flags, and plugin assets.

## When to Use

- Improving maintainability, readability, modularity, or type safety without changing external behavior (`refactor`).
- Eliminating code smells: long functions, duplicated code, god classes/modules, long parameter lists, feature envy, primitive obsession, magic numbers/strings, nested conditionals, or inappropriate intimacy.
- Removing dead code, unused files/exports, components, routes, retired feature flags, or plugin/skill assets (`skill`, `agent`, `rule`, `script`, `hook`) (`safe-remove`).

## Core Workflow

### Track A: Structural Refactoring (Behavior-Preserving)
1. **Prepare:** Ensure tests exist for the target area (add characterization tests first if missing), commit the current clean state, and work on a feature branch.
2. **Identify:** Pinpoint the code smell or structural bottleneck, understand exact current behavior, and plan incremental steps.
3. **Refactor in Small Steps:** Apply one transformation at a time, run tests, and commit after each passing step:
   - *Long function / Duplication:* Extract Method / shared helper.
   - *God class / Inappropriate intimacy:* Extract Class / Interface; "ask, don't tell."
   - *Long parameter list / Primitive obsession:* Introduce Parameter Object / Builder / typed domain Value Objects.
   - *Nested conditionals / Conditionals on type:* Guard clauses (early returns), `Result` composition, Strategy pattern, or Chain of Responsibility.
   - *Magic values / Untyped JS:* Replace with named constants (`as const` / enums) and explicit interfaces/return types.
4. **Verify & Clean Up:** Confirm all tests pass, performance is unchanged or improved, and comments/docs are updated.

### Track B: Safe Removal (`safe-remove`)
1. **Scan & Classify References:** Scan target paths/symbols (`scan_refs.py` + `ledger.py init`) and classify every reference:
   - **BLOCKER:** live imports, `require()`, active routes, tests, `skills:` / `hooks.json` bindings.
   - **RISK:** dynamic `import()`, non-literal `require()`, `localStorage`/`AsyncStorage`/`SharedPreferences`, template-literal navigation.
   - **PATCHABLE:** markdown docs, `README.md`, comments, tables.
2. **Record Baseline:** On a clean git tree, capture baseline build and test results (`verify.py baseline`).
3. **Preview Plan (`--dry-run`):** Preview the removal plan before modifying any files.
4. **Patch First, Delete Last (`--execute`):** Resolve every ledger item (`patched`, `deleted`, `no-change` with note, or `human`). Patch callers, barrel exports, and docs first; delete targets last only after confirmation.
5. **Verify & Auto-Rollback:** Run `verify.py check --rollback-on-fail` (runs import resolution across relative paths, `tsconfig.json`/`jsconfig.json` aliases, local Python packages, and typecheckers such as `tsc --noEmit`, `dart analyze`, `pyright`, plus residual-reference and clean-tree checks).

### Track C: Post-Diff Simplification Pass (After Feature / PR Edits)
Run a focused 4-angle cleanup over `git diff` (recent changes only—do not touch unrelated files) while preserving behavior:
1. **Dead Code & Unused Symbols:** Remove unused imports, variables, unreachable branches, and leftover debug logs introduced in the diff.
2. **Duplicate Logic:** Extract a shared helper or parameterize repeated blocks if two or more new/edited blocks share the same logic.
3. **Nesting & Control Flow:** Flatten deep `if/else` trees with guard clauses / early returns and replace repeated `if/elif` type/variant branches with a uniform mapping or table.
4. **Over-Engineering Check:** Inline single-use wrappers, speculative abstractions, or premature config flags that add indirection without value; re-run tests after simplifying.

## Rules & Checklists

### Refactoring Golden Rules & Quality Checklist
- [ ] **Behavior preserved** — external behavior does not change; never mix refactoring with feature changes.
- [ ] **Small steps + tests** — without tests, you are editing, not refactoring; test and commit after each safe step.
- [ ] **Functions & Structure:** Functions small (<50 lines) and single-purpose, no duplicated code, descriptive names, no magic numbers/strings, clear module boundaries with one-way dependencies and no cycles.
- [ ] **Type Safety:** Types defined for public APIs, no unjustified `any`, nullable types explicit.

### Safe Removal Safety Rules
- [ ] **`--dry-run` by default** — never delete or edit files until `--execute` is explicitly confirmed (`--dry-run` always overrides `--execute`).
- [ ] **Zero unresolved `BLOCKER`s** — live imports, routes, tests, or runtime bindings halt deletion until patched or explicitly scoped.
- [ ] **Patch first, delete last** — update docs, barrel exports, and callers before removing target files.
- [ ] **Verify with rollback** — validate build, tests, imports, and typecheckers against baseline with automatic rollback on failure.
- [ ] **Windows tooling note:** Use `python` (or `uv run python`), not `grep -rn` or `rm -rf`.

## Anti-Patterns

- **Refactoring untested critical code** without adding tests first, or refactoring stable code "just because" under a tight deadline.
- **Mixing feature changes with refactors** in the same step/commit, making regressions hard to isolate.
- **Big-bang rewrites** when gradual, surgical refactoring suffices.
- **Keeping commented-out dead code** instead of deleting it (git history preserves old code).
- **Blind deletion (`rm -rf`)** without scanning live imports, dynamic references, or config/hook bindings, or deleting targets before patching callers and exports.
