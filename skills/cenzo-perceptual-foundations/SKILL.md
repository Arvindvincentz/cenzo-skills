---
name: cenzo-perceptual-foundations
description: How the human visual system decides what to see first. Pre-attentive feature priority, pop-out, a visual-weight model, the seven Gestalt laws with numeric rules, reading-pattern evidence, divided attention, change blindness, and cognitive-load limits (working memory, Hick, Fitts, Miller). Use to justify or diagnose hierarchy, grouping, and scanability before touching style.
version: 1.0
applies_to: ["web", "mobile app", "desktop", "design review"]
pairs_with: ["cenzo-visual-hierarchy", "cenzo-layout-grid-spacing", "cenzo-color-systems", "cenzo-accessibility"]
---

# Perceptual Foundations

Design for the automatic visual system first. A screen is parsed in **<100ms**, pre-consciously: colour, motion, and coarse shape before any word is read. If the 100ms read is wrong, no amount of copy fixes it.

---

## 1. Pre-attentive Feature Priority

Parallel visual processing fires before focal attention. Ordered by salience strength in UI contexts:

| Rank | Channel | Strength | Cheap way to add it | Cost / risk |
|---|---|---|---|---|
| 1 | **Motion & luminance contrast** | highest | animation, a light surface on dark | attention theft, vestibular harm |
| 2 | **Colour hue & saturation** | very high | one saturated accent in a desaturated field | loses power when used twice |
| 3 | **Size & orientation** | high | scale jump 1.5×, rotated badge | layout cost, breaks grid |
| 4 | **Shape & enclosure** | moderate | border, pill, card, inset | reads as "structure" even when it is an ad |
| 5 | **Position & proximity** | moderate | top-left / above-fold placement | culturally loaded (RTL, CJK) |
| 6 | **Text weight** | low-moderate | 600 vs 400 | needs reading to land |
| 7 | **Depth (shadow/blur)** | low | elevation ramp | expensive to paint, easy to overdo |

**Rules**

- **Never stack all four top channels on a low-priority element.** That is how upsells steal the primary read.
- **One focal target per view at maximum salience.** Everything else is a supporting actor with a deliberately lower channel count.
- **Salience is relative.** A saturated button in a grey UI is loud; the same button among three saturated buttons is invisible. Judge in context, always.
- **Two channels beat one.** If an element must survive greyscale, colourblindness, and reduced motion, give it a size or weight cue too.

---

## 2. Pop-Out and Visual Search

- **Feature search** (one distinct channel) is parallel and instant: find the only round thing among squares.
- **Conjunction search** (two features combined) is serial and slow: find the red *and* round thing. Cost grows with item count.
- **Design consequence:** a control that differs from its neighbours on only one feature pops; one that requires reading two features to distinguish does not. Differentiate the primary action on **two** channels (fill + weight), and keep the field visually uniform so it pops.
- **Search cost scales with distractors.** In a list, more decorative variation = slower target acquisition. Uniformity in the field is a feature.

---

## 3. Visual Weight Model

There is no standard formula, but the ordering below holds up in practice. Use it to check that weight matches priority.

```
weight ≈ (area × 0.25) + (contrast × 1.5) + (saturation × 1.0)
       + (isolation/whitespace × 1.2) + (shadow/elevation × 0.6)
       + (motion × 2.0) + (typeWeight × 0.4) + (novelty/shape × 0.8)
```

Practical checks rather than arithmetic:

| Test | How | Passing result |
|---|---|---|
| **Squint test** | blur to ~10% or half-close eyes | the intended focal area is the last thing to disappear |
| **Greyscale test** | remove all hue | hierarchy still legible from value + size alone |
| **Blur test** | Gaussian 8px | 2–3 blocks remain, in the intended order |
| **5-second test** | show 5s, hide, ask "what is this / what do I do" | answer matches the intended primary |
| **Peripheral test** | look at the opposite corner | the primary is detectable without foveating |

**Whitespace is weight.** Isolation raises salience more cheaply than saturation and costs no accessibility coverage. The most expensive thing you can surround an element with is *nothing*.

---

## 4. Gestalt Laws with Numbers

| Law | Rule | Numeric threshold | Common violation |
|---|---|---|---|
| **Proximity** | grouping strength from distance | `group_gap ≥ 1.5 × intra_gap` (2× reads cleanly) | label equidistant from its field and the next field's label |
| **Similarity** | shared style implies shared function | same role → same 4 properties (fill, radius, weight, colour family) | two different actions looking identical |
| **Common region** | enclosure overrides distance | max **2** nesting levels | card inside card inside card |
| **Figure–ground** | foreground must separate from ground | text/ground ≥4.5:1; busy imagery needs a scrim ≥40% | white text on a photo's bright sky |
| **Continuity** | the eye follows an edge | align to grid; ≤2 alignment axes per region | mixed left edges at 12/16/20px |
| **Closure** | the mind completes partial shapes | truncation, fade masks, partial lists | closing a box where a soft cut would read cleaner |
| **Common fate** | things moving together read as one | animate groups as a unit, not element-by-element | staggered per-row load animation that reads as chaos |
| **Uniform connectedness** | a connecting line beats all other cues | strongest grouping law | using it accidentally with a divider between unrelated things |

**Ordering when cues conflict:** uniform connectedness > common region > proximity > similarity > continuity. If a border fights proximity, the border wins and you have lied about the grouping.

**Dark applications of grouping** (see `cenzo-persuasion-ethics`): *false common region* (upsell inside the content card inherits content trust), *similarity laundering* (paid CTA styled as nav chrome), *closure on the paywall* (truncate mid-sentence), *proximity trap on cancel* (retention offer inside the decision group).

---

## 5. Reading Patterns (evidence, not folklore)

- **F-pattern:** text-heavy pages without subheads get two horizontal passes and a short vertical scan. Fix with subheads, bolded lead-ins, and left-aligned scanning anchors — not by centring body copy.
- **Layer-cake / spotted:** users hop between headings, links, and numbers. This is normal and is why **scan targets** matter more than prose quality.
- **Banner blindness:** anything in the ad band or in the right rail loses salience by *position alone*. Never put functional UI where users have learned to ignore.
- **Z-pattern:** sparse marketing surfaces with one focal per corner. Wrong for dense product UI.
- **Serpentine (mobile):** single column, alternating across the measure. Keep measure ≤ 75ch or the return sweep fails.
- **Inattentional blindness:** users miss unannounced state changes. Anything that changes without user action must be announced (`aria-live`, toast, count) — that is also an a11y requirement.
- **Change blindness:** a silent in-place update is invisible. Batch visible change into one moment, or highlight what changed.

---

## 6. Cognitive Load

- **Working memory:** ~**4±1** chunks in active use. A screen asking the user to hold 7 things (a code, 3 fields, and a step count) fails.
- **Miller's 7±2** is about recall of chunks, not menu length — do not use it to justify 7 nav items (see Hick).
- **Hick's law:** decision time grows ~log with the number of equally weighted choices. Reduce *equally weighted competing* options; do not just hide options in submenus (that trades Hick cost for navigation cost).
- **Fitts's law:** target acquisition time grows with distance and shrinks with size. Consequences: 44×44px minimum touch targets, primary actions near where the hand already is, screen-edge targets are effectively infinite in one axis (desktop menus, mobile bottom bars).
- **Progressive disclosure:** reveal complexity on demand, but keep the entry point honest — a "More options" that hides the only useful option is a trap.
- **Recognition over recall:** show the current value, the previous choice, the applied filter as a chip. Never make the user remember state.
- **Consistency reduces load:** every rule the user learns once should hold everywhere (same save behaviour, same back behaviour, same destructive pattern).
- **Interruption cost:** each modal, permission prompt, and toast is a context switch. Budget **≤2** interruptions per flow.

---

## 7. Attention Economics

- **Spotlight vs floodlight:** focal attention is narrow and serial; peripheral vision is broad and cheap. Put the primary in focus, put *reassurance* (price, safety, exit) in the periphery where it is sensed without reading.
- **Attention is zero-sum within a viewport.** Every added accent, badge, and animation takes salience from the primary. Subtraction is the highest-leverage edit.
- **Habituation:** the same accent repeated becomes wallpaper within a few sessions. Rotate emphasis by *context* (which step, which state), not by novelty for its own sake.
- **Motion salience decays** after ~3 exposures of the same animation; anything relying on animation alone loses its focal power — pair with static contrast.

---

## 8. Perceptual Audit Procedure

1. Desaturate the screen. Does hierarchy survive? If no, you are relying on hue alone.
2. Blur to 8px. Rank the remaining blocks. Compare to intended priority order.
3. Count maximal-salience elements. **Must be 1.** (2 acceptable only for a genuine binary decision, e.g. accept/decline in a consent dialog.)
4. Count nesting depth. **≤2.**
5. Measure gap ratios between groups. Adjacent-group gap must be ≥1.5× intra-group gap.
6. Check grouping truth: does every border/enclosure correspond to a real relationship?
7. Check the 5-second read against the intended message.
8. Verify nothing announces itself only via colour, only via motion, or only via position (RTL/i18n).
