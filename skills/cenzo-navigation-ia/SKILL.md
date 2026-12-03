---
name: cenzo-navigation-ia
description: Navigation and information architecture — shell patterns (tabs, sidebar, top bar, bottom bar), when to use which, depth and breadth limits, wayfinding (breadcrumbs, titles, active state), search vs browse, command palettes, back behaviour and deep links. Use when structuring an app, adding a section, or fixing "I can't tell where I am".
version: 1.0
applies_to: ["web", "mobile app", "desktop"]
pairs_with: ["cenzo-components-patterns", "cenzo-responsive-adaptive", "cenzo-platform-conventions", "cenzo-content-ux-writing"]
---

# Navigation & Information Architecture

Navigation answers three questions in under a second: **where am I, where can I go, how do I get back.** Every nav decision is a bet on structure; the visual treatment is secondary.

---

## 1. Structure Limits

| Dimension | Limit | Reason |
|---|---|---|
| Primary nav items | **5 ± 2** | Hick's law on equally-weighted choices |
| Depth | **≤ 3 levels** | deeper = lost users, broken back |
| Tabs | **≤ 7** (5 on mobile) | overflow becomes a scroller nobody swipes |
| Breadcrumb | full path ≤ 4, middle collapsed to "…" | |
| Sidebar groups | ≤ 5 groups, ≤ 8 items each | |
| Items per settings page | ≤ 12, else sub-sections | |

**Two-axis rule for apps:** one *global* axis (the shell: home, search, inbox, profile) and one *local* axis (within a section: tabs or sub-nav). A third simultaneous axis is where products become unnavigable. If you need a third, you have a hierarchy problem — promote a level into the global axis.

---

## 2. Pattern Selection

| Pattern | Use when | Never when |
|---|---|---|
| **Bottom tab bar** (mobile) | 3–5 top-level destinations, always-available | >5 items, or deep hierarchies |
| **Top nav bar** (web) | ≤7 top destinations, marketing + app hybrid | long labels, many sections |
| **Sidebar rail** | ≥8 sections, app with persistent context | consumer mobile |
| **Collapsible sidebar** | desktop app needing canvas width | unclear icons-only mode |
| **Tabs** | peer views of the *same object* | navigation between different objects |
| **Segmented control** | 2–4 mutually exclusive views of one dataset | more than 4, or different content types |
| **Breadcrumb** | hierarchy depth ≥3 with parent context useful | flat apps (adds noise) |
| **Command palette** | power users, ≥20 destinations, keyboard-first | as the *only* route to anything |
| **Hamburger / drawer** | secondary or overflow nav, mobile | hiding the primary axis behind a tap |
| **Stepper/wizard** | linear, ordered, 3–7 steps | exploration, or editable non-linear work |

- **Tabs change content; nav changes context.** If switching a tab loses the page title, it should have been nav.
- **A drawer as the primary mobile nav** costs a tap on every move and hides the model. Bottom tabs win when there are ≤5 destinations.
- **Icon-only nav** needs labels at least on the active item, and a tooltip on hover — icon comprehension is ~60% at best.

---

## 3. Wayfinding

- **Active state** must be persistent, distinct from hover and focus, and never colour-only (add weight, an indicator bar, or a filled surface).
- **Page title** present, matching the nav label exactly (mismatched labels make users think they left).
- **Browser/app title** reflects location: `Project — Invoices · App`.
- **Breadcrumbs** use `>` or `/` separators, truncate the middle, and are links except the last (which is text).
- **Progress in wizards** shows "Step 2 of 4" with labels, not just dots.
- **Empty context** ("You're viewing a saved filter") must be stated, not implied by a chip alone.

---

## 4. Search vs Browse

- **Search when the user knows the target; browse when they don't.** A product whose core job is finding a specific item must give search top-level placement.
- **Persistent search** in the shell for any product with >50 objects.
- Search affordances: visible input (not icon-only) on desktop; icon + full-screen sheet on mobile.
- **Show the query that produced the results**, allow editing in place, and keep filters as removable chips.
- **Zero-result state**: quote the query, offer spelling/stem suggestions, offer browse, offer "search everything" scope widening.
- **Search results are ranked** — expose *why* (section grouping) rather than a flat undifferentiated list.
- **Command palette** (`⌘K`): fuzzy match, sections (actions, pages, recents), keyboard-navigable, shows shortcuts, and never the sole path to a setting.
- **Filters**: apply immediately (no "Apply" button) except for expensive queries; show the count; keep "Clear all" reachable.

---

## 5. Back, Forward, Deep Links

- **Back must undo navigation, not the app.** In a web app, `history.pushState` on every view change so the hardware/browser back button works.
- **Never intercept back** to show a confirm dialog except for genuinely lost work, and then only once.
- **Back from a detail view returns to the same scroll position and filter state** — losing it is one of the most-cited mobile complaints.
- Tab switches should **not** push history (they're within-object).
- Deep links resolve **mid-flow**, not to home. A link to an invoice opens the invoice, signed out state included (auth then continue).
- **Restore on cold start:** deep link + auth + resume must preserve the destination.
- Desktop apps: `Alt+←`, `⌘[`, and `Escape` from modals should all behave predictably; `Escape` closes the topmost transient surface only.

---

## 6. Cross-Platform Conventions

| Surface | Convention |
|---|---|
| iOS | bottom tab bar, back chevron top-left, swipe-from-edge back (never override) |
| Android | Material: navigation bar / rail / drawer, back = system gesture (never override), top app bar |
| Web app | top nav or sidebar, `/` or `⌘K` focus search, `Escape` closes |
| Windows desktop | menu bar / ribbon, no hamburger as primary, `F5` refresh, `Ctrl+F` find |
| Cross-platform app | platform-native shell, shared content — never one shell everywhere |

Full detail in `cenzo-platform-conventions`.

---

## 7. Information Architecture Method

1. **Inventory** the objects and verbs the product actually has (not the pages).
2. **Group by user goal**, not by team or data model. "Billing" (goal) beats "Statements + Invoices + Payment methods" (schema).
3. **Name in the user's words**, test with the 5-second test on labels alone; a label nobody parses is a dead link.
4. **Limit breadth, then depth.** Breadth ≤7 at each level; depth ≤3.
5. **Card-sort** (or a quick 5-user tree test) on the proposed structure before building it.
6. **Write the routes/URLs as the model** — if the URL tree looks wrong, the IA is wrong.
7. **Design the 404 and the permission-denied** as navigation surfaces with a way out.

---

## 8. Navigation Audit

1. Primary axis ≤5–7 items; depth ≤3?
2. One global + one local axis only; no third competing nav?
3. Active state persistent, non-colour-only, distinct from hover/focus?
4. Page title matches the nav label; document title reflects location?
5. Back works (browser, gesture, in-app), restores scroll + filters, and is never hijacked for marketing?
6. Deep links resolve mid-flow including auth; cold start restores destination?
7. Search visible for >50 objects; zero-result state has escape routes?
8. Command palette (if present) mirrors, not replaces, the visible nav?
9. Mobile: bottom tabs for ≤5 destinations; drawer only for secondary?
10. Icons labelled or tooltipped; no icon-only primary nav?
11. 404 / permission-denied designed with a route forward?
12. Keyboard: nav reachable, skip-link present on web, focus order matches visual order?
