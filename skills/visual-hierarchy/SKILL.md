---
name: visual-hierarchy
description: Entry point and router for a 20-skill UI/UX system. Use when designing, reviewing, or fixing any interface — sets the intensity dial, enforces always-on invariants (one focal target, legible exits, 44px targets, contrast floor, reduced-motion, honesty), and tells you which category skill to load per task. Covers app, web, desktop.
version: 5.0
applies_to: ["mobile app", "web", "desktop", "design review", "growth audit", "design system"]
loads: ["skills/*/SKILL.md"]
---

# Cenzo UI/UX System — Entry Point

This file is the **router**, not the manual. The knowledge lives in `skills/<category>/SKILL.md` (20 category skills). Load only the categories the task actually touches; loading all of them dilutes the guidance and slows the work.

**Rule of the whole system:** you are not done when it looks right. You are done when the hierarchy is intentional, the states are all designed, the metric that justifies the pattern is instrumented, and its kill criterion is written down.

---

## 1. Skill Map

| # | Skill | Load when the task is about | Key numbers baked in |
|---|---|---|---|
| 01 | `cenzo-perceptual-foundations` | why the eye lands where it does; salience, grouping, attention, cognitive load | 4-channel salience stack, 1.5× proximity ratio, 4±1 chunks |
| 02 | `cenzo-layout-grid-spacing` | grids, spacing scales, rhythm, density, containers, breakpoints | 4/8pt scale, 12-col grid, 32/40/48 row density |
| 03 | `cenzo-typography` | type scale, line-height, measure, pairing, font loading, i18n text | 45–75ch measure, 16px mobile body, 1.4–1.6 leading |
| 04 | `cenzo-color-systems` | palettes, semantic tokens, contrast, dark mode, colorblind safety | 4.5:1 / 3:1 floors, 60-30-10, APCA Lc targets |
| 05 | `cenzo-visual-hierarchy` | one focal target, visual weight, exit inversion, layered hierarchy | weight formula, squint/blur/5-second tests, exit salience rank |
| 06 | `cenzo-interaction-states` | hover/focus/pressed/disabled/loading/empty/error design | 100/150/200ms ladder, 6 states per control, focus ring 2px+2px |
| 07 | `cenzo-forms-validation` | inputs, labels, errors, multi-step, destructive confirms | label-above, inline-on-blur, 320px min, 44px targets |
| 08 | `cenzo-navigation-ia` | nav patterns, tabs vs sidebar, search, wayfinding, back behaviour | 5±2 top items, 3-level max depth, 7-item tab cap |
| 09 | `cenzo-motion` | transitions, easing, choreography, micro-interactions, reduced motion | 100–400ms bands, ease-out entrances, 5:1 budget |
| 10 | `cenzo-responsive-adaptive` | breakpoints, fluid type, touch targets, thumb zones, density | 44/48px targets, clamp() type, 320–1920 range |
| 11 | `cenzo-accessibility` | WCAG 2.2, focus management, ARIA, keyboard, screen readers | 4.5:1, 24×24 AA / 44 AA+, 200% zoom, AA is the floor |
| 12 | `cenzo-content-ux-writing` | microcopy, error copy, labels, empty states, tone, localization | reading level ≤ grade 8, 40–60 char labels, sentence case |
| 13 | `cenzo-dataviz` | charts, tables, dashboards, encoding choice, legends, annotation | ≤7 series, 0-baseline bars, 1.4:1 series separation |
| 14 | `cenzo-components-patterns` | which control to use; buttons, cards, modals, drawers, toasts | 1 primary per region, ≤2 modal levels, toast 4–8s |
| 15 | `cenzo-design-systems-tokens` | token architecture, theming, component APIs, docs, governance | 3-tier tokens, semantic naming, semver + deprecation window |
| 16 | `cenzo-flows-onboarding` | first run, activation, upgrade, checkout, recovery paths | time-to-first-value < 60s, ≤3 onboarding steps |
| 17 | `cenzo-performance-perceived` | perceived speed, skeletons, latency budgets, CLS/INP | 100/300/1000ms response bands, CLS < 0.1, INP < 200ms |
| 18 | `cenzo-research-testing` | audits, usability tests, analytics events, A/B, heuristics | 5 users/round, 10 heuristics, one primary + one guardrail |
| 19 | `cenzo-persuasion-ethics` | retention loops, dark patterns, regulation, humane off-ramps | 2 traps/flow max, kill criteria per mechanic |
| 20 | `cenzo-platform-conventions` | iOS / Android / Windows / web idioms, gestures, chrome | 44pt iOS, 48dp Android, 32px Windows, browser back rules |
| **GATE** | `cenzo-ship-gate` | the verdict before any merge, launch or review sign-off | 30 B / 29 S / 14 N → REJECT · HOLD · SHIP |

**Cross-cutting pairs:** 01+05 (salience), 02+03 (rhythm), 04+11 (contrast), 06+17 (state + speed), 07+12 (form copy), 13+04 (series color), 16+19 (loops + exit), 15+20 (platform tokens).

**Pre-ship gate (run last):** `skills/cenzo-ship-gate/SKILL.md` merges all 20 audits into one tiered verdict — 30 blockers, 29 should-fix, 14 notes, each IDed and traced to its skill. A review ends with a verdict (`REJECT` / `HOLD` / `SHIP`), not a list. It is the only checklist that decides a ship.

---

## 2. Load Protocol

1. **Name the surface.** Screen, flow, or component? A component task needs 02, 03, 06, 14 — not 16 or 18.
2. **Pick 2–4 skills.** More than four means the task is a full audit; then run `cenzo-research-testing` first to scope it.
3. **Always load 01 and 05** for anything about what the eye sees first.
4. **Always load 11** if the surface ships to users. It is not optional.
5. **State which skills you loaded** in one line, so a reviewer can audit the coverage.
6. **Run the gate last.** `skills/cenzo-ship-gate/SKILL.md` — any open blocker is a no-ship. Open the owning skill only for the lines that fail; do not re-run the other 19 audits.

---

## 3. Intensity Dial — declare before coding

| Tier | Target | Session goal | Traps per flow | Loops per view |
|---|---|---|---|---|
| **L1 Light** | Utility, pro tools, internal tools, dashboards | Task completion | 0–1 | 0–1 |
| **L2 Hooked** | Consumer, social, media, commerce | Return visits, daily habit | 1–2 | 1 |
| **L3 Extractive** | Free-to-play, growth-at-all-costs | Session length, conversion | 2 | 1 |

Emit the declaration before any code: `Tier: L2 — one loop (variable reward), one trap (streak-freeze upsell), guardrail: search usage.` Detail lives in `cenzo-persuasion-ethics`.

**Evidence grades:** **A** robust, **B** moderate, **C** contested or context-dependent — a C means *test on your users*, not *it is wrong*.

---

## 4. Always-On Invariants

These hold in every skill, every tier. A violation is a bug, not a taste difference.

1. **One focal target per view.** One element owns maximum salience. Two maximal elements = zero hierarchy.
2. **Exit legibility.** Close, back, skip, cancel are quiet but always visible, always ≥44×44px, always ≥3:1 against their background.
3. **Never a low-salience trap.** Anything the user cannot see must not cost them anything (money, data, time, a streak).
4. **Contrast floor.** Text 4.5:1, large text 3:1, UI boundaries 3:1, focus indicator 3:1 against both adjacent colours.
5. **State completeness.** Every interactive element is designed in 6 states (default/hover/focus/pressed/disabled/loading) plus empty/error/success at the view level.
6. **Reduced motion.** Every animation has a `prefers-reduced-motion` substitute that preserves the *meaning*, not just the movement.
7. **Honesty.** Every number on screen is derivable from the backend. One inflated count poisons every other number on the page.
8. **One primary metric + one guardrail** per surface, and a kill criterion for every mechanic. No event, no ship.

---

## 5. Conflict Precedence

When two good rules fight, resolve downward and leave a comment naming the loser.

1. **Comprehension beats retention.** If a hook hurts scanability, the hook moves below the data — never above it.
2. **Completion beats session length.** If the core job is finding something, prefer a visible end; put the loop elsewhere.
3. **Trust beats conversion.** One dishonest number costs more than the conversion it buys.
4. **Accessibility beats aesthetic.** Focus order, contrast, reduced motion win over the composition you wanted.
5. **Legal beats dark.** Where regulation constrains a pattern, the compliant version ships even if it converts worse.
6. **Exit legibility beats exit friction.** Friction the user cannot *see* reads as a bug, not a decision.

---

## 6. Pre-Ship Gate (authoritative)

The 20 per-skill audits collapse into **one** tiered gate: `skills/cenzo-ship-gate/SKILL.md`. Run it last. It returns a verdict, not a list.

| Verdict | Condition |
|---|---|
| **REJECT** | any open Blocker |
| **HOLD** | 0 Blockers, but a Should-fix on the primary path or >5 open |
| **SHIP** | 0 Blockers, remaining Should-fixes recorded with an owner |

Five questions decide it; the gate expands each into concrete, IDed checks:

1. **Does the primary target win in <100ms** — and is it a way deeper rather than a way out? (`cenzo-visual-hierarchy`)
2. **Can everyone complete the task** — keyboard, screen reader, reduced motion, 320px, 200% zoom? (`cenzo-accessibility`)
3. **Is every state designed** — six control states, empty/error/loading/success? (`cenzo-interaction-states`)
4. **Is anything on screen a lie** — unbacked numbers, silent conversion, colour-only meaning? (`cenzo-persuasion-ethics`)
5. **Is the claim instrumented** — primary metric + guardrail wired, kill criterion written? (`cenzo-research-testing`)

**Fail condition:** if the primary focal element is a way out rather than a way deeper, it is a page, not a product. If it is *only* a way deeper, it is a trap.

---

## 7. Where the Old Sections Went

| Old section | Now lives in |
|---|---|
| §2 Pre-attentive, §3 Gestalt | `cenzo-perceptual-foundations` |
| §1 Dial, §4 Loop matrix, §5 Mechanics, §6 Pricing, §7 Attention, §8 Friction, §12 Backfire, §15 Compliance, §16 Humane | `cenzo-persuasion-ethics` |
| §9 Platform levers | `cenzo-platform-conventions` |
| §10 Micro-copy | `cenzo-content-ux-writing` |
| §11 Conflicts, §13 Metrics, §18 Audit | this file (§5, §6) |
| §17 Worked audits (17a mobile feed L2, 17b desktop tool L1) | `cenzo-research-testing` §8 |
| §14 Accessibility | `cenzo-accessibility` |
| §19 CSS primitives | `cenzo-visual-hierarchy` §9 (layout versions in `cenzo-layout-grid-spacing` §6, reduced-motion block in `cenzo-motion` §6) |
