---
name: cenzo-motion
description: Motion design for interfaces — duration and easing bands by element size, choreography and sequencing, transform-based continuity, micro-interaction recipes, loading transitions, and the reduced-motion contract. Use when adding transitions, fixing janky animation, or deciding whether an animation should exist at all.
version: 1.0
applies_to: ["web", "mobile app", "desktop"]
pairs_with: ["cenzo-interaction-states", "cenzo-performance-perceived", "cenzo-accessibility", "cenzo-perceptual-foundations"]
---

# Motion

Motion does four legitimate jobs: **explain a change, show a relationship, confirm an action, or direct attention.** Anything else is decoration that costs frames and, for some users, makes the interface unusable.

---

## 1. Duration Bands

| What moves | Duration | Easing |
|---|---|---|
| Colour / opacity on hover, focus | **100–150ms** | linear or ease-out |
| Button press, toggle, checkbox | **100–200ms** | ease-out |
| Tooltip / small popover in | **120–180ms** | ease-out |
| Dropdown / menu | **150–200ms** | ease-out in, 100ms ease-in out |
| Modal / dialog in | **200–300ms** | ease-out (decelerate) |
| Drawer / sheet | **250–350ms** | ease-out |
| Page / route transition | **200–400ms** | ease-in-out |
| Large surface / full-screen | **300–500ms** | ease-in-out |
| Loading/loop animations | 800–1500ms loop | linear / sine |

Rules:

- **Smaller and closer = faster.** A 120px chip at 400ms feels broken; a full-bleed panel at 120ms feels cut off.
- **Exit animations are ~30% faster** than entrance. Users leaving are not waiting for choreography.
- **Never exceed 500ms** for anything blocking the next action. Above that, use a skeleton or progress instead.
- Distance scales duration: a 4px shift and a 600px slide should not share a timing token.

---

## 2. Easing

```
--ease-out:    cubic-bezier(0.16, 1, 0.3, 1);     /* entrances, decelerate */
--ease-in:     cubic-bezier(0.7, 0, 0.84, 0);      /* exits, accelerate */
--ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);     /* moving within view */
--ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);  /* playful confirmation, use ≤1/view */
```

- Default to **ease-out** for anything appearing (fast start, soft landing reads as responsive).
- `linear` only for continuous loops (spinners, marquee, progress) and colour transitions.
- **Springs** for direct manipulation (drag release, reorder settle) — never for delays the user is waiting on.
- Avoid `ease-in-out` on short duration (<150ms); it reads as sluggish because the start is slow.

---

## 3. What Should Animate

| Animate | Don't animate |
|---|---|
| Position/size of a container that is changing state | Layout of a list that is merely loading |
| Continuity between two views (shared element) | Every row in a table on mount (stagger without cause) |
| Confirmation of a direct action (press, toggle, send) | Decorative background loops |
| Reveal of required context (drawer, expanded row) | Content that shifts the user's reading position |
| Progress toward a goal | Numbers counting up in a dashboard without meaning |

- **One meaningful animation per view interaction.** Multiple simultaneous animations split attention and hide the one that matters.
- **Never animate the only copy of critical information** — if it's mid-transition when the user looks, they read nothing.
- **Stagger only when sequence carries meaning** (a list ordered by priority); stagger ≤40ms per item and ≤6 items.

---

## 4. Choreography & Continuity

- **Shared element transitions** are the strongest motion tool: the thumbnail *becomes* the detail view. Preserve identity, don't cross-fade unrelated things.
- **Parent moves first, children follow** (or fade in as the parent settles), not the reverse.
- **Direction encodes hierarchy:** forward = slide in from the right (or up), back = reverse. Keep the axis consistent or users lose the model.
- **Motion must not cross the focal boundary.** A moving element in the periphery pulls attention from the focal target.
- Transform + opacity only — `width`, `height`, `top`, `left`, and `box-shadow` cause layout/paint storms. Use `transform` and `will-change` sparingly (it has a memory cost).
- Use `@starting-style` / `transition-behavior: allow-discrete` for entrance and exit of `display: none` elements without JS.

---

## 5. Micro-Interaction Recipes

| Interaction | Motion |
|---|---|
| Button press | scale 0.97 over 100ms ease-out, release 150ms |
| Toggle | thumb translate 200ms ease-out, track colour 150ms |
| Checkbox | check draws 150ms (stroke-dashoffset), box fills 100ms |
| Success | single 250ms scale 1→1.06→1 on the icon, then nothing |
| Copy-to-clipboard | icon morph + inline "Copied" 1.5s, no toast |
| Reorder | 200ms spring settle, siblings shift 150ms |
| Modal open | backdrop fade 150ms, panel 220ms ease-out + 8px rise |
| Toast in/out | 200ms rise + fade; 150ms out |
| Skeleton | shimmer 1.2–1.5s loop, low contrast — never a pulse beat |

---

## 6. Reduced Motion

The contract, not an option:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

- Killing duration is the floor. **Preserve meaning**: replace a slide with a cross-fade, a parallax with a static offset, shimmer with a static surface, and an autoplay with a poster + play.
- Also honor `prefers-reduced-transparency`, `prefers-contrast`, and (mobile) reduced motion at the OS level, which maps to the same query.
- Never gate a state change behind an animation that is removed — the end state must be reached without it.
- Parallax, autoplaying loops, and large zoom transitions are the highest-risk patterns for vestibular users. Default them off under reduced motion.

---

## 7. Loading and Transition Motion

- **Skeletons** over spinners over blank screens (see `cenzo-performance-perceived`).
- **Optimistic UI** plus a 150ms settle animation reads as instant; the same action with a 600ms spinner reads as slow even when it's the same 200ms.
- **Keep existing content visible** during refresh; animate only the changed region.
- **Avoid layout shift as a transition** — content jumping because a placeholder was the wrong size is a bug, not motion.
- View transitions (`document.startViewTransition`) are a clean way to get continuity; wrap in a feature check and respect reduced motion.

---

## 8. Motion Audit

1. Does every animation answer "what changed / what relates to what / did it work"?
2. Durations inside the bands by element size; ≤400ms for anything blocking?
3. Exits ~30% faster than entrances?
4. One meaningful animation per interaction; no decoration loops in the periphery?
5. Transform/opacity only; no animated layout properties?
6. Direction consistent with hierarchy (forward/back)?
7. `prefers-reduced-motion` handled with a meaning-preserving substitute?
8. No critical information conveyed only mid-animation?
9. No scroll-jacking, no locked scroll during autoplay, no parallax over text?
10. 60fps on a mid-range device (checked in DevTools, not assumed)?
