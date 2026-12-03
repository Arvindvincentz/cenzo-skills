---
name: cenzo-visual-hierarchy
description: The hierarchy discipline — one focal target per view, visual-weight budgeting, layered hierarchy, exit inversion (quiet but visible exits), and the operational tests that prove hierarchy (squint, blur, greyscale, 5-second, peripheral). Use when a screen "feels flat", when everything competes, or when reviewing whether the intended primary action wins in under 100ms.
version: 5.0
applies_to: ["web", "mobile app", "desktop", "design review"]
pairs_with: ["cenzo-perceptual-foundations", "cenzo-layout-grid-spacing", "cenzo-typography", "cenzo-color-systems"]
---

# Visual Hierarchy

Hierarchy is the delivery mechanism for every other decision. It is not "make it pretty": it is the assignment of a **salience budget** across a view so the eye's order of arrival matches the product's priority order.

Two-part artifact: **what the eye cannot avoid seeing**, and **what it can find when it needs it**.

---

## 1. The Salience Budget

Think of the view as a fixed budget of attention. Spend it on one thing.

| Level | Share of salience | How many | Implementation |
|---|---|---|---|
| **Focal** | ~50% | **exactly 1** | fill/saturation + weight + isolation |
| **Primary support** | ~25% | 1–2 | heading weight, full-contrast text |
| **Secondary** | ~15% | 3–7 | muted text, outline controls |
| **Tertiary** | ~10% | many | captions, dividers, chrome, exits |

If two elements claim focal, the page has **none** — users resolve the tie by scanning, which is the expensive path you were trying to avoid. The only legitimate two-focal case is a genuine symmetric binary decision (accept/decline in a consent dialog, "keep / discard" in a confirm).

---

## 2. Visual Weight in Practice

Weight is **area × contrast × saturation × isolation × motion × type-weight**. You rarely need all six; you need to know which one you are spending.

- **Isolation is the cheapest weight.** Add whitespace before adding colour: it costs no accessibility coverage and no saturation budget.
- **Saturation is the most expensive.** Once the accent is loud twice, neither instance means anything.
- **Elevation is the weakest and most overused.** A shadow says "floats", not "important".
- **Size jumps must be ≥1.25×** to read as a step. Between 1.0 and 1.25 the difference looks like an error.
- **Weight jumps land at 400 → 600.** 400 → 500 is invisible on most screens.

---

## 3. Layered Hierarchy

A view needs **three** readable layers, not one. The test of a good layout is that the second and third layers are findable without being seen first.

| Layer | What the user is doing | Design job |
|---|---|---|
| 1. Arrival | "what is this, where do I click" | one focal, one verb, one destination |
| 2. Orientation | "where am I, what is the state" | title, breadcrumb, count, status, active nav |
| 3. Reassurance | "is this safe, can I leave, what will it cost" | price, terms, exit, undo, privacy |

The third layer is the most commonly missing and the most punished when absent. It is **peripheral by design** — sensed, not read.

---

## 4. Exit Inversion

The focal target is the reward or the next step — **never the exit**.

- Close, back, skip, cancel, "no thanks": present, pre-attentively **quiet**, and never invisible.
- Exit chrome lives at the bottom of the salience stack: muted colour, regular weight, no fill, no shadow, no motion — but ≥44×44px and ≥3:1 contrast.
- **Never** apply friction to an exit that the user cannot see. That is the definition of a dark pattern; see `cenzo-persuasion-ethics`.
- Exits must be **predictable in position** across the product (top-right for modals on web, top-left on iOS navigation stacks).

---

## 5. Hierarchy of the Action Set

Within one region:

1. **One primary** — filled, accent, the verb of the screen.
2. **1–2 secondary** — outline or tonal, the alternates.
3. **Tertiary** — text links, "learn more", "skip".
4. **Destructive** — separated by space, never adjacent to primary without a gap and a distinct treatment (danger colour, or danger-on-confirm).

Rules:

- **≤1 primary per region.** Two primaries mean no primary.
- Cancel sits **left of** the confirm in dialogs (LTR) and is **never** styled as primary.
- Destructive confirm: label the verb ("Delete project"), not "OK". Require typed confirmation only for irreversible bulk loss.
- Do not stack 5 equal-weight buttons in a toolbar — group by role, use overflow menu for the rare actions.

---

## 6. Testing Hierarchy (operational)

Run these before arguing about taste. Any failure is objective.

| Test | Method | Pass |
|---|---|---|
| **Squint** | blur to ~10px or half-close eyes | focal area last to disappear, in intended order |
| **Greyscale** | desaturate | hierarchy survives on value + size alone |
| **Blur-8** | Gaussian 8px | 2–3 blocks remain, correctly ranked |
| **5-second** | show 5s, hide, ask purpose + next action | answers match intent |
| **Peripheral** | fixate opposite corner | primary detectable pre-attentively |
| **First-click** | ask "where would you click to X" | ≥80% of users pick the intended target |
| **Removal** | delete one element | if nothing is lost, it was noise |

**Diagnosis table**

| Symptom | Likely cause | Fix |
|---|---|---|
| "Feels flat" | everything at 400 weight, no size jumps, uniform gaps | one size jump ≥1.25×, one weight jump to 600, isolate focal |
| "Too busy" | >1 maximal element; accent reused | demote accents, remove a divider, increase group gaps |
| "Can't find the CTA" | CTA competes with nav chrome / badges | make chrome neutral; CTA gets fill + isolation |
| "Looks cheap" | inconsistent spacing, 3+ type sizes, mixed radii | snap to scale, one radius family, 6 sizes max |
| "Hard to scan" | uniform gaps, no headings, wide measure | group with proximity ratio 1.5×, headings every 3–5 rows |
| "User leaves the flow" | exit is louder than continue, or exit is hidden | invert: quiet the exit, keep it visible |

---

## 7. Hierarchy Across Platforms

- **Mobile:** vertical hierarchy only — one focal per viewport height, because scrolling fragments the view. Focal must be inside the first viewport or it does not exist.
- **Web:** the fold is a soft boundary; hierarchy must survive scroll (sticky state, section headings).
- **Desktop:** denser tolerances (more elements per salience step) but same single-focal rule; menus and toolbars are tertiary by default.
- **Dark mode:** luminance contrast does more work; saturation does less. Re-tune the focal rather than reusing the light-mode treatment.

---

## 8. Anti-Patterns

- **Everything is a card.** Cards flatten hierarchy by giving every item the same enclosure weight.
- **Bold-on-bold-on-bold.** Three bold elements = no emphasis.
- **Rainbow status chips.** Five saturated status colours make status the loudest thing on the page.
- **Shadow ladder.** Six elevations used to signal importance instead of grouping.
- **Centred everything.** Kills the left alignment anchor and the scan path.
- **Upsell at focal.** Commercial element in the content's salience slot (see `cenzo-persuasion-ethics`).
- **Icon soup.** Decorative icons at accent saturation compete with the primary action.

---

## 9. Primitives (CSS)

Executable form of the rules above. Tokens (colour, space, radius, duration) come from `cenzo-design-systems-tokens`; the stack/cluster/auto-grid layout versions live in `cenzo-layout-grid-spacing` §6, and the full reduced-motion block in `cenzo-motion` §6.

```css
/* focal: one per view, two channels (fill + isolation), never three */
.focal  { filter: saturate(1.15); box-shadow: 0 0 0 2px var(--accent), 0 8px 24px rgb(0 0 0 / .35); }

/* exit: quiet, present, always tappable */
.exit   { color: var(--fg-muted); font-weight: 400; min-width: 44px; min-height: 44px; }

/* group gap >= 1.5x intra gap — the proximity contract, encoded */
.group > * + * { margin-top: 6px; }
.group + .group { margin-top: 28px; }

/* paywall breaks out of the content group instead of inheriting its trust */
.paywall { background: var(--surface-raised); border-radius: 12px; padding: 20px; }

/* closure on truncation: the mind completes what it cannot see */
.truncated { mask-image: linear-gradient(#000 55%, transparent); }

@media (prefers-reduced-motion: reduce) {
  .shimmer { animation: none; background: var(--surface-2); }
  .focal   { filter: none; box-shadow: 0 0 0 3px var(--accent); } /* static substitute — salience preserved */
}
```

Note the reduced-motion rule: it does not remove the focal cue, it swaps the motion-assisted version for a static one. Deleting the emphasis instead would delete the hierarchy for those users.

---

## 10. Hierarchy Audit (blocks output)

1. Exactly **one** focal target, and is it the reward/next step?
2. Salience rank matches priority rank (squint + greyscale)?
3. Three layers readable: arrival, orientation, reassurance?
4. Exits quiet, visible, 44px, ≥3:1, predictable position?
5. One primary action per region; destructive separated?
6. Weight added by isolation before saturation?
7. Size steps ≥1.25×, weight steps to 600?
8. ≤1 accent instance at maximal salience?
9. Focal survives greyscale, reduced motion, and RTL?
10. Removing any element loses something (no decorative filler)?
11. Mobile: focal inside the first viewport?
12. Failure condition: is the primary a way out rather than a way deeper? If it is *only* a way deeper, it is a trap.
