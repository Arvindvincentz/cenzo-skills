# cenzo-skills

A collection of reusable agent skills.

## Skills

| Skill | Description | Path |
|---|---|---|
| `feature-relocation` | Relocate, swap, or replace features across UI, routes, and modules with touchpoint ledgering, relative/alias import checks, and behavior probes. | [`skills/feature-relocation`](skills/feature-relocation) |
| `compact` | Summarize and compact a long session into a lossless, structured state snapshot. | [`skills/compact`](skills/compact) |
| `handoff` | Generate a self-contained handoff brief and starter prompt for a fresh session or agent. | [`skills/handoff`](skills/handoff) |
| `plan` | Produce a grounded, step-by-step implementation plan with explicit scope and verification criteria before coding. | [`skills/plan`](skills/plan) |
| `grill-me` | Conduct a focused design and requirements interview to resolve ambiguity and edge cases before planning or coding. | [`skills/grill-me`](skills/grill-me) |
| `safe-remove` | Safely remove dead code, unused files/exports, retired feature flags, and plugin assets with `BLOCKER`/`RISK`/`PATCHABLE` classification, dry-run planning, import verification, and auto-rollback. | [`skills/safe-remove`](skills/safe-remove) |
| `refactor` | Improve code structure, readability, and maintainability without changing external behavior (from `github/awesome-copilot`). | [`skills/refactor`](skills/refactor) |
| `play-store-submission` | Guide and validate Google Play Store release preparation and submission (from `almasumdev/awesome-mobile-agent-skills`). | [`skills/play-store-submission`](skills/play-store-submission) |
| `visual-hierarchy` | Entry point and router (v5.0) for the 20-category UI/UX doctrine + `cenzo-ship-gate`. | [`skills/visual-hierarchy`](skills/visual-hierarchy) |
| `cenzo-perceptual-foundations` | Pre-attentive salience stack, Gestalt grouping, cognitive load, attention. | [`skills/cenzo-perceptual-foundations`](skills/cenzo-perceptual-foundations) |
| `cenzo-layout-grid-spacing` | Grids, 4/8pt spacing scale, rhythm, density modes, containers, breakpoints. | [`skills/cenzo-layout-grid-spacing`](skills/cenzo-layout-grid-spacing) |
| `cenzo-typography` | Type scale, measure, leading, font pairing, loading, i18n text expansion. | [`skills/cenzo-typography`](skills/cenzo-typography) |
| `cenzo-color-systems` | Semantic tokens, contrast floors, dark mode, colourblind safety. | [`skills/cenzo-color-systems`](skills/cenzo-color-systems) |
| `cenzo-visual-hierarchy` | Focal target budget, visual weight, exit inversion, layered hierarchy. | [`skills/cenzo-visual-hierarchy`](skills/cenzo-visual-hierarchy) |
| `cenzo-interaction-states` | Control + view states (default/hover/focus/pressed/disabled/loading/empty/error). | [`skills/cenzo-interaction-states`](skills/cenzo-interaction-states) |
| `cenzo-forms-validation` | Inputs, labels, inline-on-blur validation, errors, destructive confirms. | [`skills/cenzo-forms-validation`](skills/cenzo-forms-validation) |
| `cenzo-navigation-ia` | Navigation shells, wayfinding, search, command palettes, back behaviour. | [`skills/cenzo-navigation-ia`](skills/cenzo-navigation-ia) |
| `cenzo-motion` | Durations, easing, choreography, micro-interactions, reduced motion. | [`skills/cenzo-motion`](skills/cenzo-motion) |
| `cenzo-responsive-adaptive` | Breakpoints, fluid type, touch targets, thumb zones, safe areas. | [`skills/cenzo-responsive-adaptive`](skills/cenzo-responsive-adaptive) |
| `cenzo-accessibility` | WCAG 2.2, focus management, ARIA, keyboard navigation, screen readers. | [`skills/cenzo-accessibility`](skills/cenzo-accessibility) |
| `cenzo-content-ux-writing` | Microcopy, error copy, labels, empty states, tone, localisation. | [`skills/cenzo-content-ux-writing`](skills/cenzo-content-ux-writing) |
| `cenzo-dataviz` | Chart encoding, axes, series colour, dashboards, charts vs tables. | [`skills/cenzo-dataviz`](skills/cenzo-dataviz) |
| `cenzo-components-patterns` | Control selection, buttons, cards, overlays, modals, drawers, toasts. | [`skills/cenzo-components-patterns`](skills/cenzo-components-patterns) |
| `cenzo-design-systems-tokens` | 3-tier token architecture, theming, component APIs, governance. | [`skills/cenzo-design-systems-tokens`](skills/cenzo-design-systems-tokens) |
| `cenzo-flows-onboarding` | First run, activation, upgrade, checkout, and recovery paths. | [`skills/cenzo-flows-onboarding`](skills/cenzo-flows-onboarding) |
| `cenzo-performance-perceived` | Latency budgets (100/300/1000ms), skeletons, CLS/INP, loading states. | [`skills/cenzo-performance-perceived`](skills/cenzo-performance-perceived) |
| `cenzo-research-testing` | Heuristic audits, usability tests, analytics events, A/B, worked audits. | [`skills/cenzo-research-testing`](skills/cenzo-research-testing) |
| `cenzo-persuasion-ethics` | Retention loops, dark patterns, compliance, humane off-ramps. | [`skills/cenzo-persuasion-ethics`](skills/cenzo-persuasion-ethics) |
| `cenzo-platform-conventions` | iOS, Android, Windows, and web idioms, gestures, and platform chrome. | [`skills/cenzo-platform-conventions`](skills/cenzo-platform-conventions) |
| `cenzo-ship-gate` | Pre-ship gate (30 blockers / 29 should-fix / 14 notes → REJECT/HOLD/SHIP). | [`skills/cenzo-ship-gate`](skills/cenzo-ship-gate) |
| `auth0` | Implement, audit, and troubleshoot Auth0 authentication, sessions, MFA, passkeys, SSO, Organizations, RBAC, and Universal Login across frameworks. | [`skills/auth0`](skills/auth0) |
| `icon-manager` | Extract all project icons (local files, inline SVGs, and icon-library imports), audit exact paths and usage counts, and replace icons in place with optional git commit/push. | [`skills/icon-manager`](skills/icon-manager) |
| `template-rebrand` | Rebrand a Next.js App Router project (and NestJS API) to a new brand across names, colors, logos, copy, metadata, emails, and seed data, then verify old names are gone. | [`skills/template-rebrand`](skills/template-rebrand) |
| `i18n-localization` | Internationalization and localization patterns for detecting hardcoded strings, managing translations, locale files, and RTL support. | [`skills/i18n-localization`](skills/i18n-localization) |

## Install

```bash
npx skills add Arvindvincentz/cenzo-skills
```
