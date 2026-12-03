# cenzo-skills

A collection of 51 reusable agent skills, organized by category with zero duplicates.

## Categorized Skills (`skills/<category>/`)

29 engineering, workflow, security, frontend, backend, and growth skills across 8 categories (synthesized without duplicates from `gstack`, `skills-main`, `ECC`, `android/skills`, `awesome-mobile-agent-skills`, `app-store-compliance`, and local/global skill packs):

| Category | Skills | Path |
|---|---|---|
| **Engineering** | `code-review`, `architecture-planning`, `systematic-debugging`, `safe-refactoring`, `feature-relocation`, `mobile-android`, `spike`, `agentic-ai` | [`skills/engineering`](skills/engineering) |
| **Workflow & Meta** | `compact`, `grill-me`, `handoff` | [`skills/workflow-meta`](skills/workflow-meta) |
| **Testing & QA** | `testing-qa`, `browser-automation` | [`skills/testing-qa`](skills/testing-qa) |
| **Security** | `security-audit`, `auth0` | [`skills/security`](skills/security) |
| **Frontend & Design** | `frontend-design`, `react-nextjs`, `icon-manager`, `template-rebrand`, `ui-simplification` | [`skills/frontend-design`](skills/frontend-design) |
| **Backend & Data** | `database-sql`, `python-engineering`, `mcp-builder` | [`skills/backend-data`](skills/backend-data) |
| **Performance & Ops** | `performance-benchmarking`, `release-deployment` | [`skills/performance-ops`](skills/performance-ops) |
| **Content, Growth & Meta** | `documentation`, `i18n-sync`, `seo-geo`, `skill-authoring` | [`skills/content-growth-meta`](skills/content-growth-meta) |

## UI/UX Skills (`skills/ui-ux/`)

All 20 UI/UX category skills, the entry-point router, and the pre-ship gate live under [`skills/ui-ux/`](skills/ui-ux) (see [`skills/ui-ux/category-map.md`](skills/ui-ux/category-map.md)).

| Skill | Description | Path |
|---|---|---|
| `visual-hierarchy` | Entry point and router (v5.0) for the 20-category UI/UX doctrine + `uiux-ship-gate`. | [`skills/ui-ux/visual-hierarchy`](skills/ui-ux/visual-hierarchy) |
| `uiux-perceptual-foundations` | Pre-attentive salience stack, Gestalt grouping, cognitive load, attention. | [`skills/ui-ux/uiux-perceptual-foundations`](skills/ui-ux/uiux-perceptual-foundations) |
| `uiux-layout-grid-spacing` | Grids, 4/8pt spacing scale, rhythm, density modes, containers, breakpoints. | [`skills/ui-ux/uiux-layout-grid-spacing`](skills/ui-ux/uiux-layout-grid-spacing) |
| `uiux-typography` | Type scale, measure, leading, font pairing, loading, i18n text expansion. | [`skills/ui-ux/uiux-typography`](skills/ui-ux/uiux-typography) |
| `uiux-color-systems` | Semantic tokens, contrast floors, dark mode, colourblind safety. | [`skills/ui-ux/uiux-color-systems`](skills/ui-ux/uiux-color-systems) |
| `uiux-visual-hierarchy` | Focal target budget, visual weight, exit inversion, layered hierarchy. | [`skills/ui-ux/uiux-visual-hierarchy`](skills/ui-ux/uiux-visual-hierarchy) |
| `uiux-interaction-states` | Control + view states (default/hover/focus/pressed/disabled/loading/empty/error). | [`skills/ui-ux/uiux-interaction-states`](skills/ui-ux/uiux-interaction-states) |
| `uiux-forms-validation` | Inputs, labels, inline-on-blur validation, errors, destructive confirms. | [`skills/ui-ux/uiux-forms-validation`](skills/ui-ux/uiux-forms-validation) |
| `uiux-navigation-ia` | Navigation shells, wayfinding, search, command palettes, back behaviour. | [`skills/ui-ux/uiux-navigation-ia`](skills/ui-ux/uiux-navigation-ia) |
| `uiux-motion` | Durations, easing, choreography, micro-interactions, reduced motion. | [`skills/ui-ux/uiux-motion`](skills/ui-ux/uiux-motion) |
| `uiux-responsive-adaptive` | Breakpoints, fluid type, touch targets, thumb zones, safe areas. | [`skills/ui-ux/uiux-responsive-adaptive`](skills/ui-ux/uiux-responsive-adaptive) |
| `uiux-accessibility` | WCAG 2.2, focus management, ARIA, keyboard navigation, screen readers. | [`skills/ui-ux/uiux-accessibility`](skills/ui-ux/uiux-accessibility) |
| `uiux-content-ux-writing` | Microcopy, error copy, labels, empty states, tone, localisation. | [`skills/ui-ux/uiux-content-ux-writing`](skills/ui-ux/uiux-content-ux-writing) |
| `uiux-dataviz` | Chart encoding, axes, series colour, dashboards, charts vs tables. | [`skills/ui-ux/uiux-dataviz`](skills/ui-ux/uiux-dataviz) |
| `uiux-components-patterns` | Control selection, buttons, cards, overlays, modals, drawers, toasts. | [`skills/ui-ux/uiux-components-patterns`](skills/ui-ux/uiux-components-patterns) |
| `uiux-design-systems-tokens` | 3-tier token architecture, theming, component APIs, governance. | [`skills/ui-ux/uiux-design-systems-tokens`](skills/ui-ux/uiux-design-systems-tokens) |
| `uiux-flows-onboarding` | First run, activation, upgrade, checkout, and recovery paths. | [`skills/ui-ux/uiux-flows-onboarding`](skills/ui-ux/uiux-flows-onboarding) |
| `uiux-performance-perceived` | Latency budgets (100/300/1000ms), skeletons, CLS/INP, loading states. | [`skills/ui-ux/uiux-performance-perceived`](skills/ui-ux/uiux-performance-perceived) |
| `uiux-research-testing` | Heuristic audits, usability tests, analytics events, A/B, worked audits. | [`skills/ui-ux/uiux-research-testing`](skills/ui-ux/uiux-research-testing) |
| `uiux-persuasion-ethics` | Retention loops, dark patterns, compliance, humane off-ramps. | [`skills/ui-ux/uiux-persuasion-ethics`](skills/ui-ux/uiux-persuasion-ethics) |
| `uiux-platform-conventions` | iOS, Android, Windows, and web idioms, gestures, and platform chrome. | [`skills/ui-ux/uiux-platform-conventions`](skills/ui-ux/uiux-platform-conventions) |
| `uiux-ship-gate` | Pre-ship gate (30 blockers / 29 should-fix / 14 notes → REJECT/HOLD/SHIP). | [`skills/ui-ux/uiux-ship-gate`](skills/ui-ux/uiux-ship-gate) |

## Install

```bash
npx skills add Arvindvincentz/cenzo-skills
```
