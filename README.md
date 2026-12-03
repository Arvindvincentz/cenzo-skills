# cenzo-skills

A collection of reusable agent skills, organized by category.

## Engineering & Workflow Skills (`skills/`)

| Skill | Description | Path |
|---|---|---|
| `feature-relocation` | Relocate, swap, or replace features across UI, routes, and modules with touchpoint ledgering, relative/alias import checks, and behavior probes. | [`skills/feature-relocation`](skills/feature-relocation) |
| `safe-remove` | Safely remove dead code, unused files/exports, retired feature flags, and plugin assets with `BLOCKER`/`RISK`/`PATCHABLE` classification, dry-run planning, import verification, and auto-rollback. | [`skills/safe-remove`](skills/safe-remove) |
| `refactor` | Improve code structure, readability, and maintainability without changing external behavior (from `github/awesome-copilot`). | [`skills/refactor`](skills/refactor) |
| `plan` | Produce a grounded, step-by-step implementation plan with explicit scope and verification criteria before coding. | [`skills/plan`](skills/plan) |
| `grill-me` | Conduct a focused design and requirements interview to resolve ambiguity and edge cases before planning or coding. | [`skills/grill-me`](skills/grill-me) |
| `compact` | Summarize and compact a long session into a lossless, structured state snapshot. | [`skills/compact`](skills/compact) |
| `handoff` | Generate a self-contained handoff brief and starter prompt for a fresh session or agent. | [`skills/handoff`](skills/handoff) |
| `auth0` | Implement, audit, and troubleshoot Auth0 authentication, sessions, MFA, passkeys, SSO, Organizations, RBAC, and Universal Login across frameworks. | [`skills/auth0`](skills/auth0) |
| `icon-manager` | Extract all project icons (local files, inline SVGs, and icon-library imports), audit exact paths and usage counts, and replace icons in place with optional git commit/push. | [`skills/icon-manager`](skills/icon-manager) |
| `template-rebrand` | Rebrand a Next.js App Router project (and NestJS API) to a new brand across names, colors, logos, copy, metadata, emails, and seed data, then verify old names are gone. | [`skills/template-rebrand`](skills/template-rebrand) |
| `i18n-localization` | Internationalization and localization patterns for detecting hardcoded strings, managing translations, locale files, and RTL support. | [`skills/i18n-localization`](skills/i18n-localization) |
| `play-store-submission` | Guide and validate Google Play Store release preparation and submission (from `almasumdev/awesome-mobile-agent-skills`). | [`skills/play-store-submission`](skills/play-store-submission) |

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

## Unified Skills (`skills/<category>/`)

18 unified skills consolidating overlapping workflows across `gstack`, `skills-main`, `ECC`, and local/global skill packs:

| Category | Unified Skill | Path |
|---|---|---|
| **Engineering** | `unified-code-review`, `unified-planning`, `unified-debugging`, `unified-refactoring` | [`skills/engineering`](skills/engineering) |
| **Testing & QA** | `unified-testing-qa`, `unified-browser-automation` | [`skills/testing-qa`](skills/testing-qa) |
| **Security** | `unified-security-audit` | [`skills/security`](skills/security) |
| **Frontend & Design** | `unified-frontend-design`, `unified-react-nextjs` | [`skills/frontend-design`](skills/frontend-design) |
| **Backend & Data** | `unified-database-sql`, `unified-python`, `unified-mcp-builder` | [`skills/backend-data`](skills/backend-data) |
| **Performance & Ops** | `unified-performance`, `unified-deployment` | [`skills/performance-ops`](skills/performance-ops) |
| **Content, Growth & Meta** | `unified-documentation`, `unified-i18n`, `unified-seo-geo`, `unified-skill-authoring` | [`skills/content-growth-meta`](skills/content-growth-meta) |

## Install

```bash
npx skills add Arvindvincentz/cenzo-skills
```
