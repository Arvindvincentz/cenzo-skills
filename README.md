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

## Install

```bash
npx skills add Arvindvincentz/cenzo-skills
```
