---
name: cenzo-design-systems-tokens
description: Design systems and tokens — three-tier token architecture, naming, theming and density, component APIs and variants, documentation, versioning and deprecation, adoption metrics, and designer-to-engineer handoff. Use when starting or auditing a design system, naming tokens, or deciding whether a component belongs in the library.
version: 1.0
applies_to: ["web", "mobile app", "desktop", "design system"]
pairs_with: ["cenzo-color-systems", "cenzo-typography", "cenzo-components-patterns", "cenzo-platform-conventions"]
---

# Design Systems & Tokens

A design system is a **contract**, not a component gallery. Its job: make the good decision the cheap one, and the off-brand decision visibly expensive.

---

## 1. Token Architecture (3 tiers)

```
TIER 1 — primitive (raw values, never used in components)
  color.blue.500        #3b6ef5
  space.4               16px
  radius.md             8px
  font.size.2           16px

TIER 2 — semantic (role, themed)
  color.action.default       → color.blue.500
  color.surface.raised       → color.neutral.0 / neutral.800 (dark)
  color.text.muted           → color.neutral.600 / neutral.300
  space.inset.md             → space.4
  radius.control             → radius.md

TIER 3 — component (local overrides only)
  button.primary.bg          → color.action.default
  button.primary.bg.hover    → color.action.hover
  button.height.md           → 36px
```

Rules:

- **Components reference tier 2** (tier 3 only when a component genuinely needs its own knob).
- Theming = remapping tier 2. If a theme needs tier-1 changes, the semantic layer is too thin.
- **No raw hex, px, or font-family in component code.** A `#fff` in a component is a theming bug waiting.
- Token names are `category.object.property.state`: `color.border.strong.hover`, `space.gap.section`.
- Semantic names describe **role**, never appearance: `color.danger`, not `color.red`; `color.surface.sunken`, not `color.grey100`.

**Token files**: platform-agnostic JSON → generated CSS custom properties / Swift / Kotlin. One source, many outputs. Never hand-edit generated files.

---

## 2. Scale Tokens to Define

| Category | Minimum set |
|---|---|
| Color | surface (3), text (4), border (3), action (4), status (4×2), focus, overlay |
| Space | 2,4,8,12,16,24,32,48,64 + `gap.*` aliases |
| Radius | sm 4, md 8, lg 12, full 9999 + `control`/`card`/`modal` |
| Shadow | 4 levels, plus a border-based elevation for dark |
| Type | size (6), weight (3), line-height (4), tracking (3), family (3) |
| Motion | duration (4), easing (4) |
| Breakpoint | 5 |
| Z-index | 6 named layers |
| Opacity | disabled .38, overlay .48, muted .64 |
| Border width | 1, 2 (focus), 0 |

Naming: pick **one** convention (`--ds-color-text-muted`) and never mix `--colorTextMuted` in the same codebase.

---

## 3. Component API

- **Props are intent, not style.** `variant="danger"`, `size="sm"`, `isLoading` — not `background="red"`, `padding="12px"`.
- Variants ≤ 6 per component; sizes ≤ 3. A component with 24 boolean props is two components.
- **Composition over configuration**: `<Card><Card.Header/></Card>` scales; `<Card header={...} footer={...} media={...} actions={...}>` does not.
- Every component ships: all states, focus ring, disabled reason slot, loading state, a11y semantics, RTL support, and reduced-motion behaviour.
- **No visual escape hatches** (`className` styling per-consumer) without an explicit `unstyled` variant — otherwise the system's guarantees are gone after month three.
- Document the *when*, not just the *what*: "use a dialog for decisions that block; use a drawer for editing beside context."

---

## 4. What Belongs in the System

**In:** anything used 3+ times, anything carrying brand semantics, anything with hard a11y requirements, layout primitives, form controls, feedback components.

**Out:** one-off marketing sections, experimental surfaces, page-level composition, content-specific cards for a single team.

Rule of three: **first use local, second use copied, third use systemised.** Premature abstraction costs more than duplication.

---

## 5. Documentation

Each component page needs:

1. One-sentence purpose + one anti-example.
2. When to use / when not (with the alternative named).
3. Anatomy diagram with token annotations.
4. All states, rendered (not described).
5. Props/variants table with defaults.
6. Accessibility notes (roles, keys, announcements).
7. Do/don't with real screenshots.
8. Live code + copyable snippet for each major platform.

Docs that drift are worse than none — generate props/states from the source where possible.

---

## 6. Governance & Versioning

- **Semver:** breaking API = major, new variant = minor, visual fix = patch.
- **Deprecation window:** ≥1 minor version with a console warning and a migration note; remove at the next major.
- **Ownership:** a named owner (not a committee) for decisions; a public changelog; a contribution path with an RFC-lite template.
- **Change review** covers: a11y, dark mode, RTL, density, and every platform target — not just the screenshot.
- **Visual regression tests** on every component state; token snapshots to catch accidental drift.
- Adoption is the metric: % of screens using system components, count of raw hex/px in product code, number of local forks. A system nobody uses is a cost centre.

---

## 7. Handoff

- **Design tokens are the handoff.** A Figma file is a proposal; the token diff is the contract.
- Ship with: tokens, component states, edge cases (long text, empty, error, 320px, RTL, dark), and interaction notes (timing, easing, what happens on failure).
- Redlines are dead; annotate **behaviour** (what happens on submit, on error, on success, on slow network).
- Keep a "decisions" log: the alternatives considered and why not. That is what stops re-litigating in month four.
- Engineers should be able to build the screen without asking a question; every question asked twice becomes a doc entry.

---

## 8. System Audit

1. Three token tiers exist; components reference semantic tokens only?
2. Zero raw hex/px/font-family in component code?
3. Theming works by remapping tier 2 alone?
4. Names describe role, not appearance; one naming convention?
5. Every component: all states, focus ring, loading, disabled reason, RTL, reduced motion?
6. Props are intent-based; variants ≤6, sizes ≤3; composition supported?
7. Docs include when-not-to-use and a11y notes; generated where possible?
8. Semver + deprecation window + named owner + changelog?
9. Visual regression coverage on states, not just the happy path?
10. Adoption measured (raw values count, forks, % screens)?
11. Handoff includes edge cases and behaviour, not just redlines?
