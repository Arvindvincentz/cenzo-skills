---
name: safe-remove
description: "Safely remove dead code, unused files/exports, retired feature flags, and plugin assets (skill/agent/rule/script/hook) with dependency classification, dry-run planning, patch-first execution, import verification, and auto-rollback. Use when user says 'safe remove', 'safe cleanup', 'remove dead code', 'delete unused', 'retire feature', 'remove skill', or /safe-remove."
---

# Safe Remove

Cross-platform safe removal for **both app codebases** (unused files, exports, components, routes, feature flags) and **plugin/skill assets** (`skill`, `agent`, `rule`, `script`, `hook`).

## Core Safety Rules
1. **`--dry-run` by default.** `safe_remove.py` never deletes or edits files unless `--execute` is explicitly passed (and `--dry-run` always overrides `--execute`).
2. **Never delete with unresolved `BLOCKER`s.** Live code imports, active routes/tests, or runtime bindings halt execution until patched or explicitly scoped into the removal ledger.
3. **Patch first, delete last.** Update docs, barrel exports, and callers before removing target files.
4. **Always verify with rollback.** Run `verify.py check --rollback-on-fail` after execution.

## Workflow (follow in order)

1. **Scan & classify references:**
   ```bash
   python scripts/scan_refs.py --root <repo> --targets <path_or_symbol...> [--type auto|code|skill|agent|rule|script|hook] --out scan.json
   python scripts/ledger.py init --scan scan.json --out ledger.json
   ```
   - **BLOCKER:** live imports, `require()`, routes, tests, `skills:` / `hooks.json` bindings.
   - **RISK:** dynamic `import()`, non-literal `require()`, `localStorage`/`AsyncStorage`/`SharedPreferences`, template-literal navigation.
   - **PATCHABLE:** markdown docs, `README.md`, comments, tables.

2. **Record baseline (clean git tree required for auto-rollback):**
   ```bash
   python scripts/verify.py baseline --root <repo> --cmd "<build>" --cmd "<test>" --out base.json
   ```

3. **Preview removal plan (dry-run):**
   ```bash
   python scripts/safe_remove.py --root <repo> --scan scan.json --targets <paths...>
   ```

4. **Resolve ledger & execute (`--execute` after confirmation):**
   - Mark each `ledger.json` item (`patched`, `deleted`, `no-change` with `--note`, or `human`).
   - Apply patches first, then delete targets:
   ```bash
   python scripts/safe_remove.py --root <repo> --scan scan.json --ledger ledger.json --targets <paths...> --execute
   ```

5. **Verify & auto-rollback on failure:**
   ```bash
   python scripts/verify.py check --root <repo> --base base.json --scan scan.json --ledger ledger.json --old "<removed_symbol_or_path>" --rollback-on-fail
   ```
   - Automatically runs `import_check.py` (relative + `tsconfig.json`/`jsconfig.json` aliases + local Python packages) and detected typecheckers (`tsc --noEmit`, `dart analyze`, `pyright`).
   - Auto-excludes `--base`, `--scan`, and `--ledger` files from residual-reference and dirty-tree checks.

> **Windows note:** Use `python` (or `uv run python` if `python` is a Store stub), not `grep -rn` or `rm -rf`.
