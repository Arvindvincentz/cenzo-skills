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
| `visual-hierarchy` | Enforce visual hierarchy grounded in perceptual psychology and behavioral reinforcement mechanics with metrics, accessibility, and compliance. | [`skills/visual-hierarchy`](skills/visual-hierarchy) |
| `auth0` | Implement, audit, and troubleshoot Auth0 authentication, sessions, MFA, passkeys, SSO, Organizations, RBAC, and Universal Login across frameworks. | [`skills/auth0`](skills/auth0) |
| `icon-manager` | Extract all project icons (local files, inline SVGs, and icon-library imports), audit exact paths and usage counts, and replace icons in place with optional git commit/push. | [`skills/icon-manager`](skills/icon-manager) |
| `template-rebrand` | Rebrand a Next.js App Router project (and NestJS API) to a new brand across names, colors, logos, copy, metadata, emails, and seed data, then verify old names are gone. | [`skills/template-rebrand`](skills/template-rebrand) |
| `i18n-localization` | Internationalization and localization patterns for detecting hardcoded strings, managing translations, locale files, and RTL support. | [`skills/i18n-localization`](skills/i18n-localization) |

## Install

```bash
npx skills add Arvindvincentz/cenzo-skills
```
