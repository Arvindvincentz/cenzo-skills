---
name: cenzo-ship-gate
description: The combined pre-ship gate. Merges the 20 category audits into 30 blocker checks (B), 29 should-fix checks (S) and 14 notes (N), each IDed and traceable to its owning skill, plus the verdict rule that turns a review into REJECT / HOLD / SHIP. Run last, on every surface. Use before a merge, a launch, a design review sign-off, or an A/B test rollout.
version: 1.0
applies_to: ["web", "mobile app", "desktop", "design review", "growth audit"]
pairs_with: ["all skills/cenzo-*"]
---

# Pre-Ship Gate

One gate, one verdict. The 20 category audits total ~240 checks and overlap heavily; this file is their **union, deduplicated**. Do not run all 20 audits — run this gate, then open the *owning skill* only for the lines that fail.

**A review that ends with a list of 60 observations has failed. A review that ends with a verdict and 4 named fixes has succeeded.**

---

## 1. How to Run It

| Pass | Time | What |
|---|---|---|
| **Fast gate** | 2 min | Scan only the *Starred* lines in §3. Any failure → REJECT immediately, stop. |
| **Full gate** | 15–30 min | §3 (blockers) → §4 (should-fix) → §5 (notes, optional) → §6 verdict → §7 record. |
| **Deep dive** | per line | Open the owning skill's own audit for a failed line only. Never pre-emptively. |

Order matters: **blockers before craft.** Arguing about spacing while a focus ring is missing is the failure mode this gate exists to prevent.

---

## 2. Tiers

| Tier | Definition | Test | Consequence |
|---|---|---|---|
| **B — Blocker** | Harms access, loses data/money, or is illegal/deceptive | "Would I sign my name to this in front of the affected user?" | **No ship.** No exceptions, no waivers, no "next sprint". |
| **S — Should-fix** | Costs comprehension, trust, or completion, but a user can still finish | "Would a reviewer who knows the field flag this?" | Ship only if recorded with an owner; >5 open or any on the primary path → HOLD. |
| **N — Note** | Polish; affects feel, not function | "Is this taste or is this a defect?" | Never blocks. Recorded for the backlog. |

**Waivers:** a blocker can only be overridden by a written, dated decision naming the harm and the compensating control. "Out of scope" is not a waiver.

---

## 3. Blockers (B) — 30 lines

★ = fast-gate line.

### Access (11)
| ID | Check | Pass when | Owner |
|---|---|---|---|
| **B01** ★ | Text contrast | ≥4.5:1 body, ≥3:1 large — **computed**, including muted and placeholder | `cenzo-color-systems` |
| **B02** ★ | Focus visible | 2px ring + offset, 3:1 against both adjacent colours, on every interactive element | `cenzo-accessibility` |
| **B03** ★ | Keyboard complete | Primary task finished with Tab/Enter/arrows only; no trap | `cenzo-accessibility` |
| **B04** | Control names | Every control (incl. icon-only) has an accessible name | `cenzo-accessibility` |
| **B05** | Field labels | Every field has a programmatic label; placeholder is never the label | `cenzo-forms-validation` |
| **B06** | Error text | Errors carry text + icon, focus moves to first invalid, value preserved | `cenzo-forms-validation` |
| **B07** ★ | Target size | ≥24×24 everywhere (WCAG 2.2 AA); ≥44×44 for primary/touch actions | `cenzo-responsive-adaptive` |
| **B08** | Contrast-only meaning | No requirement communicated by colour alone (required, error, status, series) | `cenzo-color-systems` |
| **B09** | Zoom / reflow | 200% zoom and 320px width: no clipping, no horizontal page scroll, no lost content | `cenzo-responsive-adaptive` |
| **B10** | Reduced motion | `prefers-reduced-motion` honoured with the meaning preserved, not just duration zeroed | `cenzo-motion` |
| **B11** | Flashing / autoplay | No >3 flashes/s; autoplay media has a pause control and stops on focus | `cenzo-accessibility` |

### Overlays & flow integrity (5)
| ID | Check | Pass when | Owner |
|---|---|---|---|
| **B12** | Modal contract | Focus moves in, is trapped, `Escape` closes, focus returns to trigger | `cenzo-components-patterns` |
| **B13** | Overlay depth | ≤2 levels; no stacked dialogs on a dialog | `cenzo-components-patterns` |
| **B14** ★ | Back behaves | Browser/gesture/in-app back works; not hijacked for marketing | `cenzo-navigation-ia` |
| **B15** | Deep link fidelity | Link resolves mid-flow after auth; cold start restores the destination | `cenzo-navigation-ia` |
| **B16** | Context preserved | Detail → back keeps scroll position and filters | `cenzo-navigation-ia` |

### Data, money, irreversibility (5)
| ID | Check | Pass when | Owner |
|---|---|---|---|
| **B17** ★ | Destructive named | Confirm/undo names the object and the consequence; verb on the button | `cenzo-forms-validation` |
| **B18** | No silent loss | Failed submit preserves input; no form reset on error | `cenzo-forms-validation` |
| **B19** ★ | No false success | Nothing shows success before the write is confirmed (optimistic only where reversible) | `cenzo-performance-perceived` |
| **B20** | Rollback exists | Every optimistic write has a visible failure + rollback path | `cenzo-interaction-states` |
| **B21** | Offline honesty | Queued/failed writes are shown as pending, never as done | `cenzo-interaction-states` |

### Honesty & law (7)
| ID | Check | Pass when | Owner |
|---|---|---|---|
| **B22** ★ | Real numbers | Every count, timer, seat, odds value derivable from the backend | `cenzo-persuasion-ethics` |
| **B23** ★ | Cancel symmetry | Cancel/pause as easy as subscribe — same channel, same step count | `cenzo-persuasion-ethics` |
| **B24** | Nothing pre-ticked | No pre-checked consent, add-on, insurance or paid plan | `cenzo-persuasion-ethics` |
| **B25** | Trial disclosure | Conversion date + amount + cancel method stated where the trial starts | `cenzo-persuasion-ethics` |
| **B26** | Full price early | Mandatory fees in the total before commitment, not at the last step | `cenzo-flows-onboarding` |
| **B27** | Exit visible | Close/skip/cancel present, ≥44px, ≥3:1, not delayed — on every blocking or paid surface | `cenzo-visual-hierarchy` |
| **B28** | No obstruction | Data export and account deletion reachable without support contact | `cenzo-persuasion-ethics` |

### Hierarchy & truth of the page (2)
| ID | Check | Pass when | Owner |
|---|---|---|---|
| **B29** ★ | One focal target | Exactly one element at maximum salience, and it is the reward/next step — not the upsell, not the exit | `cenzo-visual-hierarchy` |
| **B30** | No forged grouping | No upsell or commercial element inheriting the content container's trust (false common region) | `cenzo-perceptual-foundations` |

---

## 4. Should-Fix (S) — 29 lines

Grouped so a failed line points at one skill. All are ship-blocking only under the HOLD rule in §6.

| ID | Check | Owner |
|---|---|---|
| **S01** | Spacing values all on one scale; no off-scale px in the diff | `cenzo-layout-grid-spacing` |
| **S02** | `inter_group_gap ≥ 1.5 × intra_group_gap` at every level | `cenzo-layout-grid-spacing` |
| **S03** | Heading space above ≈ 2× below; one rhythm per page | `cenzo-layout-grid-spacing` |
| **S04** | Container nesting ≤2; no card-in-card-in-card | `cenzo-layout-grid-spacing` |
| **S05** | Sticky chrome ≤64px; content not hidden behind fixed bars (safe-area padding present) | `cenzo-layout-grid-spacing` |
| **S06** | ≤6 type sizes; one scale; body ≥16px on mobile, nothing under 12px | `cenzo-typography` |
| **S07** | Measure 45–75ch; line-height inverse to size (body 1.4–1.55) | `cenzo-typography` |
| **S08** | ≤3 weights; one bold job per context; inline links distinguished without colour alone | `cenzo-typography` |
| **S09** | Truncation keeps the distinguishing part; full value reachable | `cenzo-typography` |
| **S10** | +40% text expansion room in every button, tab, badge, nav item | `cenzo-content-ux-writing` |
| **S11** | Dark mode is a ramp, not an inversion; borders lighten; weight compensated | `cenzo-color-systems` |
| **S12** | Accent under ~15% of pixels on the primary screen; one accent instance at max salience | `cenzo-color-systems` |
| **S13** | All six control states designed (default/hover/focus/pressed/disabled/loading) + disabled reason | `cenzo-interaction-states` |
| **S14** | Empty ≠ error ≠ loading, all three designed; every empty state has one action | `cenzo-interaction-states` |
| **S15** | Empty-state skeleton only where data is genuinely coming | `cenzo-interaction-states` |
| **S16** | One feedback channel per message; no toast carrying an error the user must act on | `cenzo-components-patterns` |
| **S17** | One primary per region; destructive separated and non-default focus | `cenzo-components-patterns` |
| **S18** | Switch used only for instant effects; checkbox inside Save-forms | `cenzo-components-patterns` |
| **S19** | Tabs are peer views of one object; nav depth ≤3; primary nav 5±2 | `cenzo-navigation-ia` |
| **S20** | Active nav state persistent and non-colour-only; title matches nav label | `cenzo-navigation-ia` |
| **S21** | Durations inside bands (≤400ms blocking); exits ~30% faster than entrances | `cenzo-motion` |
| **S22** | Transform/opacity only; no animated layout properties; one meaningful animation per interaction | `cenzo-motion` |
| **S23** | Numbers that align or update use tabular figures; no width jitter | `cenzo-typography` |
| **S24** | Charts: bars from zero, ≤7 series, direct labels, no dual axes, legend honest | `cenzo-dataviz` |
| **S25** | Chart values readable without hover (table view or text summary) | `cenzo-dataviz` |
| **S26** | Primary metric + guardrail wired; kill criterion written for every mechanic used | `cenzo-research-testing` |
| **S27** | CLS ≤0.25 and INP ≤500ms on the primary interaction (poor-range = must fix) | `cenzo-performance-perceived` |
| **S28** | Interruptions ≤2 per flow; cancellation/failure paths keep position and data | `cenzo-flows-onboarding` |
| **S29** | Platform shell, sizing units and back model match the OS (bottom tabs iOS, rail/drawer Android, sidebar/command bar Windows, URL-as-state web) | `cenzo-platform-conventions` |

---

## 5. Notes (N) — 14 lines

Record, don't argue, don't block.

| ID | Note | Owner |
|---|---|---|
| **N01** | Optical alignment nits (icons, quotes, round shapes) | `cenzo-layout-grid-spacing` |
| **N02** | Radius/shadow family consistency | `cenzo-design-systems-tokens` |
| **N03** | Optical tracking on display type and caps | `cenzo-typography` |
| **N04** | Hover/selected/focus visually distinct in a still screenshot | `cenzo-interaction-states` |
| **N05** | Skeleton shimmer cadence (1.2–1.5s), never a pulse beat | `cenzo-motion` |
| **N06** | Badges expire; counters announce politely and throttled | `cenzo-accessibility` |
| **N07** | Icon-only nav items labelled or tooltipped | `cenzo-navigation-ia` |
| **N08** | Command palette mirrors, never replaces, visible nav | `cenzo-navigation-ia` |
| **N09** | Microcopy: filler words, exclamation density, internal jargon | `cenzo-content-ux-writing` |
| **N10** | Dashboard tile comparisons and time windows stated | `cenzo-dataviz` |
| **N11** | Density mode offered where tables are heavy | `cenzo-layout-grid-spacing` |
| **N12** | Component docs include when-not-to-use | `cenzo-design-systems-tokens` |
| **N13** | Humane off-ramp present: terminal state, batched notifications, snooze | `cenzo-persuasion-ethics` |
| **N14** | Decision log updated with what was traded away | `cenzo-research-testing` |

---

## 6. Verdict Rule

```
count blockers open        > 0   → REJECT   (fix, re-gate; no partial ship)
blockers 0, and  (any S on the primary path  OR  S_open > 5)  → HOLD
blockers 0,  S_open ≤ 5,  none on the primary path            → SHIP
notes are recorded and never change the verdict
```

- **Primary path** = the steps between entry and the activation event (see `cenzo-flows-onboarding`). A should-fix there counts double.
- **REJECT is not negotiable by volume.** Ten notes fixed do not offset one missing focus ring.
- **HOLD is a decision with a date**, not a pile of tickets: name the S lines, the owner, and the re-gate trigger.
- **SHIP requires** the §7 record to be filled, including the guardrail and its kill criterion. A ship with no instrumented claim is a HOLD.

**Verdict line, exactly:** `GATE: SHIP · B 0/30 · S 3/29 (S05, S14, S27) · N 6 · primary metric X · guardrail Y · kill: Z`

---

## 7. Gate Record (fill before handing over)

```
Surface:            <screen or flow>            Tier: L1 / L2 / L3
Skills loaded:      <2–4, named>
Fast gate:          PASS / FAIL (failed IDs)
Full gate:          B <fails> · S <fails> · N <count>
Verdict:            REJECT / HOLD / SHIP
Open B:             —  (must be empty to ship)
Open S:             <IDs + owner + date>
Notes logged:       <count>
Primary metric:     <event name>
Guardrail:          <event name + threshold>
Kill criterion:     <if guardrail crosses X → pattern off>
Waivers:            <none, or: what / harm named / compensating control / approver / date>
```

---

## 8. De-duplication Map

Run the gate; go to the skill only for a failed line.

| Gate block | Merged from |
|---|---|
| B01, B08, S11, S12 | `cenzo-color-systems` §8 (11 checks) |
| B02–B04, B11, N06 | `cenzo-accessibility` §9 (13 checks) |
| B05, B06, B17, B18 | `cenzo-forms-validation` §8 (12) |
| B07, B09 | `cenzo-responsive-adaptive` §9 (12) |
| B10, S21, S22, N05 | `cenzo-motion` §8 (10) |
| B12, B13, S16–S18 | `cenzo-components-patterns` §8 (12) |
| B14–B16, S19, S20, N07, N08 | `cenzo-navigation-ia` §8 (12) |
| B19, S27 | `cenzo-performance-perceived` §8 (12) |
| B20, B21, S13–S15, N04 | `cenzo-interaction-states` §8 (10) |
| B22–B25, B28, N13 | `cenzo-persuasion-ethics` §11 (12) |
| B26, S28 | `cenzo-flows-onboarding` §8 (12) |
| B27, B29 | `cenzo-visual-hierarchy` §10 (12) |
| B30 | `cenzo-perceptual-foundations` §8 (8) |
| S01–S05, N01, N11 | `cenzo-layout-grid-spacing` §11 (11) |
| S06–S09, S23, N03 | `cenzo-typography` §13 (13) |
| S10, N09 | `cenzo-content-ux-writing` §9 (12) |
| S24, S25, N10 | `cenzo-dataviz` §9 (12) |
| S26, N14 | `cenzo-research-testing` §9 (10) |
| N02, N12 | `cenzo-design-systems-tokens` §8 (11) |
| S29 | `cenzo-platform-conventions` §7 (12) |

Anything a category audit covers that is **not** in this gate was either a duplicate of a line above or a note; nothing load-bearing was dropped.
