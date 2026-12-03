---
name: feature-relocation
description: Move a feature from one location to another, or swap two features' locations, in an app or codebase (UI placement, screens/tabs/menus, routes, folders/modules). Use whenever the user says relocate, move, shift, reposition, swap, exchange, replace each other's place, "put X where Y is", or "move X to Y's spot" about a feature, screen, button, panel, tab, menu item, component or module, even if they don't say "relocation". Ships scripts that find every touchpoint (incl. same-order lists and index-bound numbers), make exact-match edits, and verify with real exit codes.
---

# Feature Relocation / Swap

Modes:
- **Relocate**: A moves from X to Y.
- **Swap**: A and B exchange locations.
- **Replace**: A takes Y's spot; the displaced feature is moved, swapped, or removed (only with the user's go-ahead for removal).

"Location" = UI placement (tab, menu, screen, panel, order) and/or code placement (folder, module, route). Infer from context.

## Anti-hallucination rules (apply throughout)
1. **Never assume a file, symbol, route or label exists. Open or grep it first.** Every path/name you act on must come from a tool result in this session.
2. **Never claim a check passed unless you ran it and saw the output.** If you couldn't run something, say "not verified" in the report.
3. **Resolve ambiguity from the repo before asking.** If two features match a name, or the target slot is unclear, list the candidates with paths and ask one short question. Never guess between them.
4. **Re-read each file right before editing it**, and re-read after to confirm the edit landed.
5. **No logic changes.** Relocation only. Behavior must stay identical.

## Tooling (use these scripts; do not improvise with ad-hoc regex)
Scripts live in `scripts/` next to this file (need Python 3; no other dependencies). Run them from the skill folder or with the full path.

| Step | Command | What it enforces |
|---|---|---|
| Baseline | `python scripts/verify.py baseline --root <repo> --cmd "<build>" --cmd "<test>" --probe "<behavior command>" --out base.json` | Records exit codes **and behavior probe output**; fails if any probe exits non-zero or has empty stdout (opt-out: `--allow-empty-probe`); records whether the git tree is clean; warns if the baseline is broken |
| Find touchpoints | `python scripts/scan.py --root <repo> --names <FeatureA> <FeatureB> <sibling names...> --out scan.json` | Token-aware hits in all text files (`--substring` for raw match), **parallel-list candidates**, **index-bound literals**, and **dynamic/persisted-state risks** (`RISK` items in ledger); saves a manifest |
| Edit | `python scripts/safe_replace.py replace --file F --old "..." --new "..."` or `swap --file F --a "..." --b "..."` | Target must match **exactly once** or nothing is written; literal by default (Windows-safe; pass `--unescape` for `\n`/`\t`, or `--old-file`/`--new-file`); preserves CRLF/LF; atomic write |
| Verify | `python scripts/verify.py check --root <repo> --base base.json --scan scan.json --names <...> --old "<old path/index text>" --expect-files <files> --allow-probe-change <probe indexes that SHOULD change> --rollback-on-fail` | Re-runs commands and non-empty probes; runs `import_check.py` (opt-out: `--no-import-check`) and auto-detected typecheckers (`--no-auto-typecheck`); enforces `--expect-files` (`--allow-any-files` to opt out); auto-excludes `--base`/`--scan`/`--ledger` paths; detects staged, moved (`git mv`), and untracked files; flags EOL churn and stale `no-change` ledger items; auto-reverts on FAIL if the baseline tree was clean |
| Import check | `python scripts/import_check.py --root <repo>` | Verifies relative imports, `tsconfig.json`/`jsconfig.json` path aliases (`@/*`, etc.), and local Python package imports resolve to existing targets (also runs automatically in `verify.py check`) |
| Preview | `python scripts/safe_replace.py ... --dry-run` | Shows the diff without writing |

Pass the sibling features' names to `scan.py` too (e.g. both swapped features plus the slot/neighbor), so same-order lists and switch cases surface.

> **Shell & Windows notes:** Use `python` (or `uv run python` if `python` is a Store stub), not `python3`. Never use `curl -s -o /dev/null -w "%{http_code}"` in PowerShell (`curl` is an alias for `Invoke-WebRequest`); use `python scripts/probes/http_probe.py <urls...>`. In `cmd.exe` or PowerShell, avoid complex nested quotes in inline probes/replacements — use `scripts/probes/order_probe.py` or `--old-file`/`--new-file`/`--a-file`/`--b-file`.

## Behavior probes (this is what pushes assurance toward 100%)
Static checks can't see behavior. So **before moving anything, write 1-3 probes**: commands that print a deterministic description of what the user sees or what the system does. Capture them at baseline; after the move they must differ *only* where the move intends.
- Navigation/order: a script, test, `scripts/probes/order_probe.py` (tab/menu order, switch cases), or `scripts/probes/route_probe.py` (Next.js `app`/`pages` or `--file`/`--pattern` route manifest).
- UI: a widget/component test or Playwright/Maestro flow (`scripts/probes/playwright_nav.js`) that visits each moved location, fails on `pageerror`/`console.error`, and prints title + key text + `shot=<sha256>` (`--no-shot` to opt out); a golden/snapshot test.
- Web/API: `python scripts/probes/http_probe.py <urls...>` to print status + redirect + `<title>`.
- CLI/library: run the command and print output.
If the project has no way to run the app (no display/emulator), say so and cap the assurance level (below). Don't pretend a grep is a UI check.
Expected change is declared with `--allow-probe-change <index>`; the printed diff must be exactly the intended change.

## Assurance level (state it in the report, never claim more)
- **L1 Static:** scan reviewed + build/analyze/tests pass. (Typical for code moves with no runtime probes.)
- **L2 Behavior-probed:** L1 + probes cover navigation/order/routes and match expectations.
- **L3 Runtime-verified:** L2 + the app was actually run (browser/emulator/e2e) and each moved location rendered and worked.
- **L4 Human-confirmed:** L3 + the user clicked through the manual checklist.
A result is only "done" at the level actually reached. 100% correctness cannot be proven in general (untested behavior is unknown); L3-L4 with good probes is the practical ceiling.

## Hard gates (the move is NOT done until all are true)
1. **Ledger (enforced by `ledger.py` and `verify.py --ledger`):** every scan item is `changed`, `no-change` (with a written reason) or `human`. `pending`, `human`, or stale `no-change` items fail verification. Paste `ledger.py show` into the report.
2. `verify.py check` printed PASS (with `--rollback-on-fail` set, so a FAIL never leaves the project half-moved), or each FAIL was fixed and re-run, or the user was told exactly what still fails.
3. You re-read the final diff yourself (`git status --short` + `git diff HEAD --stat` + any untracked files) and confirmed it contains only intended changes.
4. The report states the **assurance level reached (L1-L4)**, what is **not** verified, and the manual checklist.
If a gate can't be met, say so plainly. Never write "done" or "verified" otherwise.

## Workflow (follow in this order)

1. **Preflight & isolation.**
   - Run `python scripts/preflight.py --root <repo>`: reports git state, stack, tools and the **max assurance level reachable**. Tell the user that level up front. If L1 only, say so and say what would raise it (tests, headless browser, emulator/Maestro).
   - Confirm the project root and require a safety net: if git, check `git status`, then commit/stash or create a branch `relocate-<feature>` (clean tree needed for auto-rollback). If not git, copy affected files to a timestamped backup folder and record the exact undo command.
   - **Prefer an isolated worktree** for risky or large moves: `git worktree add -b relocate-<feature> <temp-path> HEAD`. A worktree only has tracked files, so copy or install untracked dependencies/generated files (`node_modules`, `.dart_tool`, `build/`, `.env`, codegen output) or the baseline will show false errors.

2. **Scan & initialize ledger.**
   - Run `python scripts/scan.py --root <repo> --names <FeatureA> <FeatureB> <sibling names...> --out scan.json`, then `python scripts/ledger.py init --scan scan.json --out ledger.json`. Every item starts `pending` with a stable content-anchored `id`.
   - Inspect **dynamic references** `scan.py` can miss: `require(variable)`, `import()` with templates, file-based routing/folder-derived routes, reflection/registries, persisted keys, i18n, analytics, and styles.
   - Check **index/order-bound structures** (`switch/case` on an index, `index == N`, `tabIndex: 3`, `jumpToPage(2)`, `tabIndex * width`, deep links) and **parallel lists** surfaced by `scan.py`.

3. **Probes & baseline.**
   - Write 1-3 behavior probes (templates in `scripts/probes/`: `order_probe.py`, `http_probe.py`, `playwright_nav.js`). Use **one order probe per ordered list/switch found by the scan**, so a forgotten parallel list shows up as an unexpected diff.
   - Run `python scripts/verify.py baseline --root <repo> --cmd "<build>" --cmd "<test>" --probe "<...>" --out base.json`. Confirm every probe printed something (empty probe = useless; fix it). If the baseline fails with unrelated environment errors, fix the environment first.

4. **Plan** in 3-8 lines: what moves where, what else changes, what is displaced. State assumptions. Stop and ask only if removal/data loss is involved or rule 3 triggers.

5. **Execute in small steps.**
   - *Relocate*: move (`git mv` when renaming/moving files), then update every reference from the ledger.
   - *Swap*: never overwrite a side first (`safe_replace.py swap` swaps A and B atomically). Swap nav order, routes and layout slots together.
   - *Replace*: handle the displaced feature explicitly. Never delete silently. Add redirects for changed public URLs and handle every variant (desktop/mobile, light/dark, platform-specific).
   - Edit with `python scripts/safe_replace.py ...` (use `--dry-run` for risky edits; `--old-file`/`--new-file` for multi-line blocks; `--unescape` only when `\n`/`\t` expansion is wanted).
   - After each batch, mark each item in the ledger by `--id` or `--file` + `--line`:
     `python scripts/ledger.py set --ledger ledger.json --id <id> --status changed|no-change|human --note "..."`
     (Bulk marking a whole file requires `--all-in-file --note "..."`.)

6. **Verify (mandatory gate; every item needs pasted evidence).**
   - Run `python scripts/verify.py check --root <repo> --base base.json --scan scan.json --names <...> --old "<old names/paths/labels>" --expect-files <files> --ledger ledger.json --allow-probe-change <indexes> --rollback-on-fail`.
   - Fix and re-run until `PASS` (or verify rollback if aborted). Re-open every dynamic-reference risk spot and record a verdict for each.
   - **Runtime check (L3):** if reachable, start the app/dev server and run `python scripts/probes/http_probe.py <old and new URLs>` or Playwright/emulator flow for each moved location; otherwise mark UI/runtime as **NOT VERIFIED**.
   - **Diff review:** run `git status --short` and `git diff HEAD --stat` (plus inspect any untracked files) to catch staged, moved (`git mv`), and new files; revert any unrelated edits.

7. **Report** concisely:
   - Assurance level reached (L1-L4) and what moved / was displaced
   - Files changed (count + key ones)
   - Verified (`verify.py` summary, `ledger.py show`, commands/probes/results) vs **NOT VERIFIED**
   - Disposition of each dynamic-reference risk found & known risks
   - **Manual check list** specific to this change (e.g. open each moved tab, confirm title/icon/content, test deep links, saved-state restore, mobile/desktop layouts)
   - Undo command, and remind the user to review the diff and click through both locations before merging.

## What this skill cannot guarantee
Static checks (analyze/build/tests/grep) don't cover rendered layout, animations, runtime-built paths, persisted user state, or flows with no tests. Never say "works" for these; say "analysis and tests pass; UI not visually verified" and hand over the manual checklist.

## Rules
- Work autonomously; ask only for data loss, removal, or genuine ambiguity.
- Preserve data continuity (persisted keys, bookmarked URLs).
- Don't touch unrelated code. Don't refactor "while you're there".
