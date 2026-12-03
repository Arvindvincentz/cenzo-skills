---
name: cenzo-layout-grid-spacing
description: Grids, spacing scales, vertical rhythm, density modes, containers, and responsive structure. Concrete token scales, column maths, the layout primitives (stack/cluster/sidebar/switcher), spacing-to-proximity ratios, row heights, breakpoint tables, z-index and safe-area rules. Use when composing screens or fixing alignment, rhythm, and cramped/loose layout.
version: 1.0
applies_to: ["web", "mobile app", "desktop", "design system"]
pairs_with: ["cenzo-typography", "cenzo-perceptual-foundations", "cenzo-responsive-adaptive", "cenzo-design-systems-tokens"]
---

# Layout, Grid & Spacing

Layout is the cheapest hierarchy tool and the first thing that breaks at scale. One scale, one grid, one rhythm — then exceptions are visible.

---

## 1. Spacing Scale

Pick one base unit and never invent values. Two viable options:

**4pt base (recommended for dense/product UI)**

```
2  4  6  8  12  16  20  24  32  40  48  56  64  80  96  128
```

**8pt base (marketing, sparse surfaces)**

```
8  16  24  32  40  48  64  80  96  128  160
```

Rules:

- **Every** margin, padding, and gap comes from the scale. A `13px` in a diff is a bug.
- Naming: `space-1 … space-13` or t-shirt (`xs/sm/md/lg/xl`) — pick one and never mix (a mixed `--space-md` + `--space-4` system is unmaintainable).
- **Tight inside, loose outside.** Component internal padding < component gap < section gap. If a card's inner padding equals the gap between cards, the grouping is ambiguous.
- **Grouping ratio:** `inter_group_gap ≥ 1.5 × intra_group_gap` (from Gestalt proximity). Encode it as two tokens: `gap-related` and `gap-unrelated`.
- **Density scales multiplicatively:** compact = ×0.75, comfortable = ×1.0, spacious = ×1.25. Do not hand-tune per component.

---

## 2. Vertical Rhythm

- Choose a **baseline unit** (4px or 8px, matching your text line-height).
- Text blocks snap their *line-height*, not their font size, to the baseline: `line-height: 24px` inside an 8px rhythm beats `1.5` when the rhythm matters.
- Space *between* paragraphs > space *within* a paragraph. Default: paragraph gap = 0.75–1× line-height.
- Headings: space **above** ≈ 1.5–2× space **below**. A heading floats between sections equally on both sides — that is the most common rhythm bug on the web.
- One rhythm per page. Sidebar, main, and footer sharing the same unit is what makes it feel engineered.

---

## 3. Column Grids

| Context | Columns | Gutter | Margin | Content max |
|---|---|---|---|---|
| Desktop marketing | 12 | 24–32px | 48–80px | 1200–1440px |
| Desktop app | 12 or 16 | 16–24px | 24–32px | fluid, often no max |
| Dashboard | 12 | 16px | 16–24px | fluid |
| Tablet | 8 | 16–24px | 24px | 768–1024px |
| Mobile | 4 | 16px | 16px | 320–430px |
| Long-form article | 1 | — | auto | 640–760px (≈65–75ch) |

- **12 is divisible by 2, 3, 4, 6** — that is the whole reason it dominates. Use 16 only if you need 4-up and 8-up splits.
- Column count is a contract for *spans*, not for content: define `span-3/4/6/8/12` and keep components on them.
- **Gutters belong to the grid, not the component.** A card that adds its own margin breaks every alignment below it.
- Never centre body copy wider than 75ch. Never left-align a single narrow column on a wide screen without a reason.

---

## 4. Container Widths

```
--w-prose:    68ch      /* 640–760px: articles, settings copy */
--w-form:     480px     /* single-column forms */
--w-app:      1280px    /* app shell, sidebar excluded */
--w-wide:     1440px    /* dashboards, tables */
--w-full:     100%      /* media, canvas */
```

- Constrain by **content type**, not by page. A dashboard table wants wide; its settings dialog wants `--w-form`.
- **Full-bleed exceptions must be explicit** (`data-bleed` or a wrapper), or they will be broken by the next refactor.

---

## 5. Density Modes

| Mode | Row height | Control height | Padding (x/y) | Use |
|---|---|---|---|---|
| Compact | 32px | 28px | 12/6px | data tables, pro tools, power users |
| Default | 40px | 36px | 16/10px | most product UI |
| Comfortable | 48px | 44px | 20/14px | consumer, touch-first, low-frequency |

- Row height must be a multiple of the baseline (4 or 8).
- **Touch minimum is independent of density:** interactive targets stay ≥44×44 (≥48 on Android/coarse pointers) even in compact mode — expand the hit area with padding/pseudo-element, not with visible size.
- Offer density as a user setting for tables only. Density toggles on consumer surfaces are clutter.

---

## 6. Layout Primitives (compose, don't hand-roll)

| Primitive | Job | Rule |
|---|---|---|
| **Stack** | vertical flow with one gap | one gap token, `> * + *` margin |
| **Cluster** | wrapping row of small items (chips, buttons) | `gap` + `align-center`, wraps naturally |
| **Sidebar** | fixed rail + fluid main | rail min-width + `flex:1` main; collapse at breakpoint |
| **Switcher** | N items side-by-side until they can't fit | `flex-basis: (threshold - 100%)`, wraps to stack |
| **Cover** | header/footer pinned, centre fills | used for empty states, dialogs, auth |
| **Grid** | auto-fit columns with min width | `repeat(auto-fit, minmax(240px,1fr))` |
| **Frame** | aspect-ratio box (media) | prevents CLS |

```css
.stack > * + * { margin-top: var(--gap, var(--space-4)); }
.cluster { display:flex; flex-wrap:wrap; gap:var(--space-2); align-items:center; }
.sidebar { display:flex; flex-wrap:wrap; gap:var(--space-4); }
.sidebar > :first-child { flex: 0 0 var(--rail, 240px); }
.sidebar > :last-child  { flex: 1 1 320px; }
.switcher > * { flex-grow:1; flex-basis: calc((var(--switch-at, 30rem) - 100%) * 999); }
.grid-auto { display:grid; gap:var(--space-4); grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); }
```

Alignment: build with flex/grid `gap`; avoid margins on children (they collapse and fight the parent gap).

---

## 7. Alignment Rules

- **Left-align** body text, labels, lists, and table headers (numerals right-aligned in numeric columns).
- **Centre** only: single-line hero copy, empty-state messages, dialog titles (optionally), and one-line CTAs under a centred block.
- **Optical alignment beats mathematical:** icons and text baselines, quotation marks, round shapes and `O` glyphs need 1–2px nudges.
- Limit a region to **≤2 alignment axes**. A third edge is noise.
- **Tabs and nav items** align their labels, not their containers.
- Icons in buttons: align on the cap-height centre, not the line-box centre.

---

## 8. Depth & Stacking

```
--z-base: 0; --z-sticky: 100; --z-dropdown: 200; --z-drawer: 300;
--z-modal: 400; --z-toast: 500; --z-tooltip: 600;
```

- Never invent a z-index. Escalating `z-index: 99999` is how dropdowns end up over modals.
- Prefer portals/`position: fixed` roots per layer (dialog layer, toast layer) over stacking context hacks.
- Elevation ≠ nesting. A shadow implies "this floats above the page", not "this group contains things".

---

## 9. Scroll, Sticky, and Chrome

- Sticky headers: **max 56–64px** on mobile, else they eat the viewport. Hide-on-scroll-down / show-on-scroll-up is acceptable if the exit and nav stay reachable.
- Sticky action bars on mobile: reserve bottom padding equal to the bar height + safe area, or content hides behind it forever.
- **One** scroll container per axis. Nested scroll areas (a scrollable card in a scrollable page) trap trackpads; use `overflow: visible` + internal pagination instead.
- Safe areas: `padding-bottom: max(16px, env(safe-area-inset-bottom))` on anything fixed to the bottom.
- Horizontal scroll on tables is fine **if** the first column (identifier) is sticky.

---

## 10. Structure Decisions

| Decision | Rule |
|---|---|
| Card vs list | cards for heterogeneous items with media; rows for homogeneous scannable data |
| Cards vs table | >4 comparable attributes → table; visual comparison → cards |
| Accordion vs page | <5 short items inline; otherwise a real page |
| Nesting depth | ≤2 common regions; ≤3 nav levels |
| Section count | group into 3–7 blocks with headings; beyond that, tabs or a new page |
| Empty space | whitespace is structure — removing it to "fit more" destroys grouping |

---

## 11. Grid Audit

1. Every spacing value on the scale? (grep for off-scale px)
2. `inter_group_gap ≥ 1.5 × intra_group_gap` at every level?
3. One column count per surface; all components on spans?
4. Heading space above ≈ 2× below?
5. Content max-width set per content type (prose ≤75ch, form ≈480px)?
6. Nesting ≤2; no card-in-card-in-card?
7. Touch targets ≥44px even in compact density?
8. Sticky elements ≤64px and content not hidden behind fixed bars?
9. One scroll container per axis; table first column sticky?
10. z-index from the scale only?
11. Does it hold at 320 / 768 / 1024 / 1440 / 1920?
