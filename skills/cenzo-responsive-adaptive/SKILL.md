---
name: cenzo-responsive-adaptive
description: Responsive and adaptive design — breakpoint tables, fluid type and space with clamp(), container queries, touch targets, thumb zones and safe areas, density and pointer/hover capability, orientation, and the 320px-to-4K range. Use when building layouts that must hold across devices, or fixing overflow, tiny taps, and desktop-only assumptions.
version: 1.0
applies_to: ["web", "mobile app", "desktop"]
pairs_with: ["cenzo-layout-grid-spacing", "cenzo-typography", "cenzo-platform-conventions", "cenzo-accessibility"]
---

# Responsive & Adaptive

Responsive design is not "three breakpoints". It is a set of **capability** decisions: how wide, how coarse the pointer, whether hover exists, how much viewport is chrome, and whether the user is standing up.

---

## 1. Breakpoints

| Name | Width | Typical layout |
|---|---|---|
| **xs** | 320–479 | single column, bottom nav, sticky CTA |
| **sm** | 480–767 | single column, larger type, 2-up cards begin |
| **md** | 768–1023 | 8-col grid, sidebar collapses to icons or drawer |
| **lg** | 1024–1279 | 12-col, persistent sidebar, tables |
| **xl** | 1280–1535 | app shell max 1280, optional right rail |
| **2xl** | 1536+ | cap content, add whitespace — never stretch prose |

- **Design from 320 up.** The smallest breakpoint exposes every overflow bug; desktop-first hides them.
- **Breakpoints belong to content, not devices.** Set one where *your* layout breaks, not where an iPhone is 390px wide.
- **≤5 breakpoints.** More means the layout is too rigid.
- Use `min-width` queries in ascending order; avoid mixing min/max in one codebase (order-dependent bugs).

---

## 2. Fluid Type & Space

```css
:root {
  --step-0: clamp(1rem, 0.95rem + 0.25vw, 1.125rem);       /* body */
  --step-1: clamp(1.25rem, 1.1rem + 0.75vw, 1.75rem);      /* h3 */
  --step-2: clamp(1.5rem, 1.2rem + 1.5vw, 2.5rem);         /* h2 */
  --step-3: clamp(2rem, 1.4rem + 3vw, 4rem);               /* display */
  --gutter: clamp(1rem, 0.5rem + 2vw, 2.5rem);
}
```

- One `clamp()` per type step beats three media-query overrides.
- Cap the maximum: `clamp(1rem, 1vw + .9rem, 1.5rem)` — unbounded `vw` type is unreadable at 2560px.
- **Never** fluid-scale line-height below 1.15 or the caps break at small sizes.
- Space should scale less aggressively than type — a 40px section gap at 320px is a screen of air.

---

## 3. Container Queries

Use them for components that appear in multiple contexts (card in a 3-up grid vs a wide detail panel):

```css
.card { container-type: inline-size; }
@container (min-width: 30rem) {
  .card__body { display: grid; grid-template-columns: 96px 1fr; }
}
```

- **Media queries = page layout. Container queries = component layout.** Mixing them is the usual source of "the card breaks in the sidebar".
- Name containers when nesting: `container: card / inline-size;`
- Always provide the narrow default; the query only widens.

---

## 4. Pointer, Hover, Density

| Query | Use |
|---|---|
| `(hover: hover) and (pointer: fine)` | hover-only affordances, tooltips |
| `(pointer: coarse)` | ≥48px targets, larger hit padding, no hover dependence |
| `(any-pointer: coarse)` | touch laptop — keep targets generous |
| `(prefers-reduced-motion)` | see motion skill |
| `(prefers-color-scheme)` | theme default |
| `(prefers-contrast: more)` | stronger borders, remove subtle greys |
| `(update: slow)` | drop shimmer/parallax |
| `(display-mode: standalone)` | PWA: hide install chrome, handle safe areas |

- **Never make hover the only affordance.** Mobile has none, and keyboard users skip it.
- Hover-revealed actions must also be reachable via focus (`:focus-within`) and via an always-visible menu on touch.

---

## 5. Touch, Thumb & Safe Areas

- **Targets ≥44×44px** (Apple), **≥48×48dp** (Android/Material). Spacing between targets ≥8px; ≥24px between destructive and adjacent controls.
- **Thumb zones:** the bottom third is easy, the middle is reachable, the top corners are a stretch. Primary actions go bottom or middle; destructive/rare actions can live at the top.
- Reachability beats symmetry: a bottom-right FAB is right because of the hand, not the grid.
- Sticky bottom bars: `padding-bottom: max(16px, env(safe-area-inset-bottom))`; never let the last row hide behind it — reserve matching `padding-bottom` on the scroll container.
- Full-bleed content must respect `env(safe-area-inset-left/right)` in landscape on notched devices.
- **iOS Safari:** inputs ≥16px to prevent zoom-on-focus; `100vh` is wrong — use `100dvh`; `position: fixed` breaks with the keyboard, prefer sticky.

---

## 6. Layout Behaviour Rules

| Element | Small | Large |
|---|---|---|
| Nav | bottom tabs / drawer | sidebar / top nav |
| Table | horizontal scroll with sticky first column, or card list | full table, columns visible |
| Filters | bottom sheet / drawer | inline rail |
| Modal | full-screen sheet | centred dialog, max 560–720px |
| Cards | 1-up | 2–4-up via `auto-fit minmax(240px,1fr)` |
| Form | 1 column | still 1 column (max 480px), pairs only if short |
| Sidebar | off-canvas | persistent, collapsible |
| Prose | 100% − 32px | `max-width: 68ch`, centred or left in a 12-col span |

- **Never scale a desktop table down** to mobile. Re-compose as a list of key/value rows.
- Avoid horizontal scroll on the page itself. Horizontal scroll *inside a table* is fine with a sticky identifier column and a visible scroll affordance (fade/gradient edge).
- Test at **320px, 375px, 768px, 1024px, 1440px, 1920px, 2560px**, and at **200% zoom** (which is a 640px-effective viewport on a 1280 screen — the same bug as 320px).

---

## 7. Orientation & Viewport

- Don't lock orientation unless the content genuinely requires it (games, camera).
- Landscape mobile: reduce vertical chrome, use side-by-side for form + preview, respect side safe areas.
- `dvh` over `vh` for full-height layouts (mobile browser chrome).
- `overscroll-behavior: contain` on sheets/modals to prevent scroll chaining.
- Prevent the "scroll trap" of nested scroll containers on both axes.

---

## 8. Images & Media

- `srcset` + `sizes` for responsive images; modern formats (AVIF/WebP) with fallbacks.
- Reserve space with `aspect-ratio` or `width`/`height` to prevent CLS.
- Art direction with `<picture>` when the crop must change (a wide hero cannot just shrink).
- Lazy-load below the fold; never lazy-load the LCP image.

---

## 9. Responsive Audit

1. Holds at 320px with no horizontal page scroll?
2. Breakpoints set where the content breaks; ≤5?
3. Fluid type capped; line-height not scaled below 1.15?
4. Container queries used for reusable components?
5. Targets ≥44/48px; spacing between them ≥8px?
6. Hover-only actions have focus and touch paths?
7. Safe-area insets on all fixed bars; `100dvh` not `100vh`?
8. Inputs ≥16px on mobile (no iOS zoom)?
9. Tables re-composed, not squeezed?
10. 200% zoom usable; text reflows without loss?
11. `srcset`/`aspect-ratio` present; LCP image not lazy?
12. Desktop max-width caps prose and app shell?
