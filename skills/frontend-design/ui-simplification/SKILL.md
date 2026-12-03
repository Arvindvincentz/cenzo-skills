---
name: ui-simplification
description: Feature-preserving UI complexity reduction and interface consolidation orchestrator. Reduces cognitive load, visual clutter, and navigation sprawl without removing any capability—using a Feature-Parity Ledger, Two-Axis Consolidation, 3-Layer Progressive Disclosure, and Salience Budgeting while orchestrating internal `ui-ux/`, `grill-me`, `feature-relocation`, `safe-refactoring`, `uiux-ship-gate`, and `browser-automation` skills. Use when a UI feels cluttered, has too many menus/tabs/modals, or needs sibling screens (e.g., Skills + MCP + Plugins) unified into one clean surface.
orchestrates:
  - workflow-meta/grill-me
  - ui-ux/visual-hierarchy
  - ui-ux/uiux-perceptual-foundations
  - ui-ux/uiux-navigation-ia
  - ui-ux/uiux-visual-hierarchy
  - ui-ux/uiux-flows-onboarding
  - ui-ux/uiux-components-patterns
  - engineering/feature-relocation
  - engineering/safe-refactoring
  - ui-ux/uiux-ship-gate
  - testing-qa/browser-automation
---

# UI Complexity Reduction (Feature-Preserving Orchestrator)

Simplify cluttered interfaces, consolidate fragmented screens, and cut cognitive load **without removing a single feature**. This skill provides the complexity-reduction thinking model and coordinates your internal `ui-ux/`, `engineering/`, and `testing-qa/` skills in sequence.

## When to Use

- Merging sibling surfaces (e.g., separate *Skills*, *MCP*, and *Plugins* panels) into one unified hub
- Fixing screens where "everything competes" (too many buttons, cards, badges, filters, or nested menus)
- Simplifying dense settings, dashboards, or multi-step forms without dropping power-user controls
- Refactoring UI layout/navigation across web, desktop, or mobile apps

## Core Thinking Model (This Skill's Individuality)

1. **Zero-Feature-Loss Rule (Feature-Parity Ledger):**
   Before changing any layout, record every existing capability, action, state, and route in a parity ledger (`Capability | Current Location | New Location | Click Depth`). Simplification means **reorganizing and disclosing progressively**, never deleting functionality.
2. **Consolidate Sibling Concepts:**
   When 2+ top-level tabs/pages represent variations of the same entity (e.g., *Skills*, *MCPs*, *Plugins*), merge them into **one unified hub** with type filters, badges, or a shared detail drawer—eliminating duplicate shells and search bars.
3. **Respect the Two-Axis & 5 ± 2 Cap:**
   Collapse 3+ simultaneous navigation axes into **1 global axis + 1 local axis**, keep primary nav to **5 ± 2** items and depth **≤ 3 levels**, and route ≥20 rare/power destinations through a **Command Palette (`Ctrl/Cmd+K`)**.
4. **3-Layer Progressive Disclosure Budget:**
   - **Layer 1 (At Rest / <100ms Read):** Exactly **1 Focal CTA** (~50% salience), **4 ± 1** visual chunks, smart defaults, and uniform list/card fields (no conjunction-search clutter).
   - **Layer 2 (1 Click Away):** Secondary actions, bulk tools, and item details inside contextual menus, segmented controls, or a slide-over drawer.
   - **Layer 3 (On Demand):** Rare configuration, raw JSON/YAML, and power overrides behind an **Advanced** disclosure or Command Palette.

## Orchestration Pipeline (Internal Skills)

Execute in this order—do not skip phases:

1. **Clarify Mental Model (`workflow-meta/grill-me`):**
   If the user's primary workflow or grouping boundaries are ambiguous, run a short targeted interview to lock what belongs on Layer 1 vs. Layer 2/3.
2. **Diagnose & Design (`ui-ux/visual-hierarchy`):**
   Load only the relevant `ui-ux/` skills:
   - `uiux-perceptual-foundations` → check `<100ms` read, salience channels, and visual-weight formula
   - `uiux-navigation-ia` → enforce the Two-Axis rule, `5 ± 2` nav limit, and `≤ 3` depth
   - `uiux-visual-hierarchy` → enforce the Salience Budget (1 Focal, 1–2 Primary support, 3–7 Secondary, Tertiary) and 3-layer hierarchy (Arrival / Orientation / Reassurance)
   - `uiux-flows-onboarding` & `uiux-components-patterns` → pick drawers/popovers/tabs/command-palettes and enforce interruption budget `≤ 2`
3. **Relocate & Refactor (`engineering/feature-relocation` + `engineering/safe-refactoring`):**
   - Use `feature-relocation` to move/merge UI panels, routes, and menu items cleanly with touchpoint ledgering and import checks.
   - Use `safe-refactoring` (Track B + Track C) to remove orphaned wrapper components/CSS and simplify recent diff complexity.
4. **Verify Parity & Ship (`ui-ux/uiux-ship-gate` + `testing-qa/browser-automation`):**
   - Confirm every row in the Feature-Parity Ledger is reachable in `≤ 2` interactions (or via Command Palette for Layer 3).
   - Pass `uiux-ship-gate` (0 blockers) and verify rendered states/breakpoints in `browser-automation`.

## Rules & Checklists

- [ ] **Feature-Parity Ledger Complete:** 100% of original capabilities mapped to their new Layer 1/2/3 location—zero accidental deletions.
- [ ] **Salience & Chunking:** Exactly **1 Focal CTA** per view, **4 ± 1** chunks, whitespace/isolation used before colour or borders.
- [ ] **Navigation Hygiene:** At most **2** simultaneous nav axes (1 global + 1 local), **≤ 3** levels deep, tabs only for peer views of the same object.
- [ ] **Gates Passed:** `feature-relocation` import checks, `uiux-ship-gate`, and live visual/interaction verification pass.

## Anti-Patterns

- **Never "simplify" by deleting features** users still rely on—move them to Layer 2 (drawer/menu) or Layer 3 (Advanced/Command Palette).
- **Never hide the primary action** inside a hamburger menu or behind a hover-only control.
- **Never introduce a 3rd simultaneous navigation axis** (e.g., top bar + sidebar + nested sub-tabs + card tabs).
- **Never stack multiple bright badges/accents** on every card—if everything pops, nothing pops.
