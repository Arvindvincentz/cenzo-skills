# Category Map — doctrine ↔ catalogue

The skill has two layers. This file is the join.

- **Doctrine** (`references/domains/*.md`) — canonical thresholds, audits and the ship gate. **Wins every conflict.**
- **Catalogue** (`data/*.csv` via `scripts/search.py`) — searchable options: styles, palettes, pairings, charts, stacks.

## 1. Doctrine documents

| # | File | Skill id used in cross-references | Decides |
|---|---|---|---|
| 01 | `01-perceptual-foundations.md` | `cenzo-perceptual-foundations` | salience, grouping, attention, cognitive load |
| 02 | `02-layout-grid-spacing.md` | `cenzo-layout-grid-spacing` | grid, spacing scale, rhythm, density, containers |
| 03 | `03-typography.md` | `cenzo-typography` | type scale, measure, leading, pairing, loading, i18n |
| 04 | `04-color-systems.md` | `cenzo-color-systems` | tokens, contrast, dark mode, colourblind safety |
| 05 | `05-visual-hierarchy.md` | `cenzo-visual-hierarchy` | focal target, weight budget, exit inversion |
| 06 | `06-interaction-states.md` | `cenzo-interaction-states` | control + view states, feedback timing |
| 07 | `07-forms-validation.md` | `cenzo-forms-validation` | fields, validation timing, errors, destructive confirms |
| 08 | `08-navigation-ia.md` | `cenzo-navigation-ia` | shells, wayfinding, search, back behaviour |
| 09 | `09-motion.md` | `cenzo-motion` | durations, easing, choreography, reduced motion |
| 10 | `10-responsive-adaptive.md` | `cenzo-responsive-adaptive` | breakpoints, fluid type, targets, safe areas |
| 11 | `11-accessibility.md` | `cenzo-accessibility` | WCAG 2.2, focus, ARIA, targets, testing |
| 12 | `12-content-ux-writing.md` | `cenzo-content-ux-writing` | labels, errors, empty states, tone, localisation |
| 13 | `13-dataviz.md` | `cenzo-dataviz` | encoding, axes, series colour, charts vs tables |
| 14 | `14-components-patterns.md` | `cenzo-components-patterns` | which control, overlays, containers, feedback |
| 15 | `15-design-systems-tokens.md` | `cenzo-design-systems-tokens` | token tiers, component API, docs, governance |
| 16 | `16-flows-onboarding.md` | `cenzo-flows-onboarding` | activation, onboarding, upgrade, checkout, recovery |
| 17 | `17-performance-perceived.md` | `cenzo-performance-perceived` | latency bands, skeletons, CLS/INP, loading |
| 18 | `18-research-testing.md` | `cenzo-research-testing` | heuristics, tests, metrics, A/B, worked audits |
| 19 | `19-persuasion-ethics.md` | `cenzo-persuasion-ethics` | loops, dark patterns, regulation, off-ramp |
| 20 | `20-platform-conventions.md` | `cenzo-platform-conventions` | iOS/Android/Windows/web idioms and levers |
| — | `ship-gate.md` | `cenzo-ship-gate` | 30 blockers / 29 should-fix / 14 notes → verdict |

**Cross-reference rule:** where a doctrine doc says `` `cenzo-typography` §11 ``, read it as `03-typography.md` section 11 — same document, packaged under this skill.

## 2. Doctrine → catalogue queries

| Doctrine doc | Catalogue domain | Data file | Use the catalogue for |
|---|---|---|---|
| 01 perceptual | `style`, `product` | `styles.csv`, `products.csv` | style character, product conventions |
| 02 layout | `ux` | `ux-guidelines.csv` | responsive + spacing rules |
| 03 typography | `typography`, `google-fonts` | `typography.csv`, `google-fonts.csv` | pairings and individual families |
| 04 colour | `color`, `style` | `colors.csv` | palettes per product type |
| 05 hierarchy | `ux`, `landing` | `ux-guidelines.csv`, `landing.csv` | section order and focal patterns |
| 06 states | `ux` | `ux-guidelines.csv`, `app-interface.csv` | press/focus/loading guidance |
| 07 forms | `ux` | `ux-guidelines.csv` | validation and error rules |
| 08 navigation | `ux`, `product` | `ux-guidelines.csv`, `products.csv` | nav patterns per product |
| 09 motion | `gsap`, `motion` | `motion.csv` | ready presets by intensity tier |
| 10 responsive | `ux`, stack | `ux-guidelines.csv`, `stacks/*.csv` | breakpoints per framework |
| 11 accessibility | `ux`, `icons`, `web` | `ux-guidelines.csv`, `app-interface.csv` | criterion-level rules |
| 12 content | `ux` | `ux-guidelines.csv` | copy and error wording rules |
| 13 data viz | `chart` | `charts.csv` | chart type per intent |
| 14 components | `ux`, `product` | `ux-guidelines.csv` | component behaviour |
| 15 tokens | `color`, `typography` | `colors.csv`, `typography.csv` | starting values for the token tiers |
| 16 flows | `product`, `landing` | `products.csv`, `landing.csv` | activation and landing structure |
| 17 performance | `ux`, `react` | `ux-guidelines.csv`, `react-performance.csv` | budget and rendering rules |
| 18 research | `ux` | `ux-guidelines.csv` | heuristic wording for reviews |
| 19 ethics | `product`, `style` | `products.csv` | conversion context (never a licence to deceive) |
| 20 platform | `web`, stack | `app-interface.csv`, `stacks/*.csv` | per-OS and per-framework specifics |
| gate | all | — | nothing; the gate is doctrine only |

## 3. Using the two layers together

```
1. Doctrine  — load 2–4 category docs; fix the tier (L1/L2/L3) and the thresholds.
2. Catalogue — query only for taste/identity choices: which style, which palette,
               which pairing, which chart, which stack idiom.
3. Stack     — one stack query for implementation detail.
4. Gate      — ship-gate.md; a verdict, not a list.
```

**Precedence:** a catalogue suggestion never overrides a doctrine threshold (contrast, target size, duration bands, measure, CLS/INP). When they disagree, the doctrine wins and the divergence is a note, not a reversal.

## 4. Maintenance — one source of truth

These documents are authored **here**, in `src/ui-ux-pro-max/references/domains/`. Every other location is generated from this directory:

| Path | Produced by |
|---|---|
| `cli/assets/references/domains/` | `npm run sync:assets` — `src/` → `cli/assets/` |
| the plugin copy — `references/domains/` beside the plugin's `SKILL.md` | `npm run sync:assets` — `src/` → plugin copy |
| standalone `skills/cenzo-<category>/` set, outside this repo | that set's own sync script, which reads from here |

```bash
npm run sync:assets     # fan out src/ to both mirrors
npm run check:assets    # CI gate - fails on any drift
```

Edit here, never a generated copy. `check:assets` runs in CI on every change to `src/`, `cli/assets/` or the plugin skill tree, so a stale mirror cannot be pushed.
