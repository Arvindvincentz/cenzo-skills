---
name: cenzo-components-patterns
description: Component selection and anatomy — buttons and their hierarchy, cards vs rows, modals vs drawers vs popovers vs sheets, toasts vs banners vs alerts, tooltips, accordions, tabs, menus, steppers, pickers, empty containers — with limits, sizes, and when each is the wrong choice. Use when choosing a control or auditing a screen full of inconsistent ones.
version: 1.0
applies_to: ["web", "mobile app", "desktop", "design system"]
pairs_with: ["cenzo-interaction-states", "cenzo-layout-grid-spacing", "cenzo-navigation-ia", "cenzo-design-systems-tokens"]
---

# Components & Patterns

Most interface inconsistency is **pattern misuse**, not styling drift: a popover where a dialog belongs, a toast carrying an error the user must fix, five button styles for four jobs.

---

## 1. Button Hierarchy

| Level | Look | Count per region | Example |
|---|---|---|---|
| **Primary** | solid accent fill | **1** | "Publish" |
| **Secondary** | outline / tonal | 1–2 | "Save draft" |
| **Tertiary / ghost** | text + optional icon | several | "Cancel", "Learn more" |
| **Destructive** | danger fill or danger text, separated | 1, isolated | "Delete project" |
| **Icon-only** | 40–44px square, tooltipped | toolbar only | "More" |

- Height: 32 (compact) / 36 (default) / 44 (comfortable & mobile min). Radius consistent across all.
- Min width ~64px, padding 12–16px horizontal. Icon+label gap 6–8px.
- **Never** two primary buttons in one region. **Never** a filled button for a destructive action adjacent to primary without separation.
- Loading state keeps width and label, adds an inline spinner in place of the leading icon.
- Disabled must explain itself; prefer enabled-with-validation.
- Link vs button: link navigates (has `href`), button acts. Style does not change semantics.

---

## 2. Overlays

| Pattern | Use | Rules |
|---|---|---|
| **Modal dialog** | blocking decision, short form, confirmation | max 560–720px wide; focus trap; `Escape`; backdrop; never stack >2 |
| **Drawer / side panel** | detail or edit of the current item, form beside context | 320–480px; non-modal version must not steal focus |
| **Sheet (mobile)** | actions, filters, pickers | bottom, detents (peek/half/full), drag-to-dismiss, safe area |
| **Popover** | small contextual actions, menus | anchored, dismiss on outside click + `Escape`, max ~320px |
| **Tooltip** | label for an icon, one-line hint | hover **and** focus, ≤80 chars, 400ms delay, never interactive content |
| **Toast / snackbar** | transient confirmation, non-blocking | 4–8s, max 1–2 stacked, action-optional (Undo), `aria-live=polite` |
| **Inline banner** | persistent state, dismissible | stays until resolved; scope the page or region |

Rules:

- **Overlays ≤2 levels deep.** Dialog → dialog is the ceiling; a third means a flow problem.
- Toasts never carry errors that require action, and never carry money/legal information.
- `Escape` closes the topmost overlay only; clicking the backdrop closes unless work would be lost (then confirm once).
- Dialogs get a title, an optional description, and an action row: cancel left, confirm right (LTR).
- Never a full-screen modal on desktop for a one-line confirmation.
- Return focus to the trigger on close; restore scroll position.

---

## 3. Containers

| Pattern | Use | Never |
|---|---|---|
| **Card** | heterogeneous items with media and 2–4 facts | as the default wrapper for everything |
| **Row / list item** | homogeneous scannable records | when each item needs rich media |
| **Table** | comparison across many attributes | for 2 attributes |
| **Accordion / disclosure** | optional detail, ≤5 items | for primary content that everyone needs |
| **Tabs** | peer views of one object | navigation between objects |
| **Segmented control** | 2–4 exclusive filters/views | >4 options |
| **Stepper** | ordered linear flow | exploration |
| **Breadcrumb** | depth ≥3 | flat apps |

- **Card limit:** keep card nesting at ≤2 and only when the outer is a genuine grouping (a lane, a panel). Cards inside cards flatten hierarchy.
- Card anatomy: media (optional) → title (1 line clamp) → 1–2 facts → meta/muted → action. No more than 3 type styles.
- Whole-card clickability: make the whole surface a link/button and keep inner actions (`:focus-within`) reachable.

---

## 4. Selection Controls

| Control | Use | Rule |
|---|---|---|
| **Checkbox** | 0..n independent options | label clickable, 44px row |
| **Radio** | exactly 1 of 3–5 | never unselectable-selected; group with `fieldset` |
| **Switch / toggle** | immediate on/off effect | applies instantly, no Save; label states what ON means |
| **Select / dropdown** | 5–15 options | >15 → searchable combobox |
| **Combobox** | many options, typed filter | debounce, keyboard nav, "no results" state |
| **Slider** | approximate value with visible range | always show the value; add a numeric input |
| **Segmented** | 2–4 exclusive, immediate | not for form submission |
| **Chips** | applied filters, multi-select tags | removable, `aria-pressed`/`aria-selected` |

- Switch vs checkbox: **switch = instant effect**; **checkbox = part of a submit**. Mixing them is the most common settings bug.
- Never use a switch inside a form that requires Save.
- Dropdowns hide state; if the user must compare options, use radios or segmented.

---

## 5. Feedback Components

| Component | Lifetime | Blocking | Use |
|---|---|---|---|
| Inline message (under field) | until fixed | no | validation |
| Banner (page/region) | until resolved/dismissed | no | system state, partial outage |
| Toast | 4–8s | no | confirmation + Undo |
| Alert dialog | until answered | yes | destructive/irreversible |
| Progress | duration of work | region | >1s work |
| Skeleton | until content | region | known layout loading |
| Badge / dot | persistent | no | counts, unread |
| Tooltip | on hover/focus | no | naming, hint |

- **One channel per message.** A toast + banner + inline error for one failure is noise and looks panicked.
- Toasts appear bottom-right (bottom-centre on mobile above the safe area), stack max 2, never cover the primary action.
- Badges must expire; an unread badge that never clears trains blindness.

---

## 6. Menus and Navigation Components

- **Dropdown menu:** actions on the current object; keyboard navigable; groups with separators; destructive items last and coloured; max ~10 items.
- **Context menu:** right-click/long-press; must duplicate every item in a visible menu (discoverability).
- **Command palette:** fuzzy search over actions and destinations, shows shortcuts, never the only path.
- **Tabs:** active indicator persistent, not hover-transient; ≤7; label + optional count, no icons-only.
- **Pagination vs load-more vs infinite:** pagination for findability and citable position; load-more for browsable lists; infinite only for chronologically-ordered feeds.
- **Breadcrumbs:** separator consistent, middle truncated, last item is text not a link.

---

## 7. Data Entry Extras

- **Autocomplete** with debounce 200–300ms, min 1–2 chars, keyboard nav, results announced, no results message.
- **Date picker** always with typed fallback; ranges need a "clear" and preset shortcuts.
- **File drop zone** states: idle, hover, uploading (per-file progress), error (per-file retry), success. Accepted types stated upfront.
- **Stepper/number:** direct entry + increment; never spinner-only.
- **Tag input:** chips with remove, backspace to delete last, paste splits on commas.

---

## 8. Component Audit

1. One primary button per region; destructive separated and labelled with the verb?
2. Correct overlay: dialog vs drawer vs sheet vs popover vs toast — chosen by blocking/scope, not fashion?
3. Overlays ≤2 deep; `Escape`, focus trap, focus return, scroll lock handled?
4. Toasts transient and non-critical; errors persistent?
5. Cards only where enclosure is meaningful; nesting ≤2?
6. Switch used only for instant effects; checkbox inside Save-forms?
7. Selects have ≤15 options or a combobox; >4 comparisons use radios/segmented?
8. Tabs are peer views of one object, not navigation?
9. Every control has 6 states + focus ring (see interaction states)?
10. Tooltips on all icon-only controls, and reachable by keyboard?
11. Feedback uses **one** channel per message; badges expire?
12. Component names, sizes, radii, and spacing come from tokens (see design systems)?
