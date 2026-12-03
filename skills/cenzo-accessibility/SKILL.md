---
name: cenzo-accessibility
description: Accessibility as a merge blocker — WCAG 2.2 AA/AAA targets, focus management, keyboard and screen-reader semantics, ARIA rules and anti-patterns, target sizes, forms and error exposure, motion and zoom, and a practical test protocol. Use on every surface, and when auditing, fixing screen-reader or keyboard failures.
version: 1.0
applies_to: ["web", "mobile app", "desktop"]
pairs_with: ["cenzo-color-systems", "cenzo-forms-validation", "cenzo-motion", "cenzo-responsive-adaptive"]
---

# Accessibility

Accessibility is not a mode; it is the same interface working with different input and output. **AA is the floor, not the goal.** Roughly 1 in 6 people has a disability, and everyone is temporarily disabled by sunlight, a broken wrist, or a loud room.

---

## 1. Targets

| Area | AA (required) | AAA (aim where cheap) |
|---|---|---|
| Body text contrast | 4.5:1 | 7:1 |
| Large text | 3:1 | 4.5:1 |
| UI components / graphics | 3:1 | — |
| Focus indicator | visible, 3:1 | 2px + offset, high contrast |
| Target size (2.5.8, AA) | **24×24px** | 44×44 |
| Target size (best practice) | **44×44** | 48×48 |
| Text resize | 200% without loss | — |
| Reflow (1.4.10) | usable at 320px width | — |
| Line height | 1.5× text size | |
| Paragraph spacing | 2× text size | |
| Letter spacing | 0.12× text size | |
| Word spacing | 0.16× text size | |
| Motion | `prefers-reduced-motion` | no autoplay >5s |
| Timing | extendable / stoppable | no limit at all |
| Dragging | must have single-pointer alternative (2.5.7) | |
| Redundant entry | don't re-ask info already given (3.3.7) | |

WCAG 2.2 additions worth knowing: **2.4.11 Focus Not Obscured** (sticky headers must not cover the focused element), **3.2.6 Consistent Help**, **3.3.8 Accessible Authentication** (no cognitive test as the only login path — allow paste and password managers).

---

## 2. Semantics First

- Use the right element: `<button>` for actions, `<a href>` for navigation, `<label>` for labels, `<ul>` for lists, `<table>` for tabular data with `<th scope>`.
- **A div with `onclick` is not a button.** It has no role, no keyboard, no focus. If you must, add `role="button"`, `tabindex="0"`, and Enter/Space handling — but prefer the element.
- One `<h1>` per page; heading levels in order (no `h2` → `h4`). Headings are the screen-reader table of contents.
- Landmarks: `<header> <nav> <main> <aside> <footer>` — one `<main>`, and a skip link to it.
- **Accessible name for every control.** Icon-only buttons need `aria-label`. Visible text beats `aria-label` always (label-in-name).
- `<html lang>` set and updated on locale change; `dir` on RTL blocks.
- Decorative images `alt=""`; informative images describe the *function* or the data, not the pixels.

---

## 3. ARIA Rules

1. **No ARIA is better than bad ARIA.** Use native semantics first.
2. **Don't change native semantics** unless you fully reimplement behaviour (`role="button"` on a `<button>` is noise).
3. **All interactive ARIA controls must be keyboard operable.**
4. **Never** put `role="presentation"`/`aria-hidden="true"` on a focusable element.
5. `aria-label`/`aria-labelledby` for names, `aria-describedby` for help/errors, `aria-live` for changes.
6. **Live regions:** `polite` for counts, saves, appended items; `assertive`/`role="alert"` for errors only. Throttle — never on every keystroke.
7. State must be exposed: `aria-expanded`, `aria-selected`, `aria-checked`, `aria-current="page"`, `aria-pressed`, `aria-invalid`, `aria-busy`.
8. **Never** `aria-hidden` on an ancestor of the focused element (causes "ghost focus").
9. Custom widgets follow APG patterns (combobox, listbox, menu, tabs, dialog, disclosure, tree). Don't invent keyboard models.

---

## 4. Focus Management

- **Visible focus everywhere**, `:focus-visible` styling, 2px ring + 2px offset, 3:1 against both adjacent colours. `outline: none` without a replacement is a hard fail.
- Focus order = DOM order = visual order. Fix with DOM order, not `tabindex` > 0.
- `tabindex="0"` to include custom elements; `tabindex="-1"` for programmatic focus targets (headings after navigation, first invalid field after submit).
- **Modal dialogs:** focus moves in, focus is trapped, `Escape` closes, focus returns to the trigger.
- **Route change (SPA):** move focus to the `<h1>` or main container, and announce the new page.
- **Skip link** as the first focusable element on web.
- **Focus not obscured** by sticky headers/footers (WCAG 2.4.11) — add `scroll-margin-top` equal to the sticky height.

---

## 5. Keyboard

- Every action reachable without a pointer; no keyboard traps (except intentional modal traps).
- Standard keys: `Tab`/`Shift+Tab` move, `Enter` activates, `Space` toggles, arrows move within a composite widget, `Escape` dismisses, `Home`/`End` jump.
- Single-key shortcuts must be remappable or only active on focus (WCAG 2.1.4).
- Drag interactions need a keyboard/pointer alternative (move up/down buttons).
- Hover-only menus must open on focus too.

---

## 6. Forms and Errors

- Programmatic label association; visible label text.
- `aria-describedby` pointing at helper text **and** the error message.
- `aria-invalid="true"` on the offending field; error text in the DOM next to it, not colour-only.
- On submit failure: focus the first invalid field and announce a summary.
- Autocomplete tokens present so assistive tech and password managers work.
- No cognitive tests as the only auth path (3.3.8): allow paste, allow password managers, offer an alternative.

---

## 7. Motion, Zoom, Media

- `prefers-reduced-motion` honoured with meaning preserved; no parallax/autoplay loops by default.
- No content that flashes >3 times per second.
- Autoplaying media >5s: pause control, stops on focus (not just hover).
- Video: captions (required), transcript (recommended), audio description for visual-only information.
- Text zoom 200% and reflow at 320px without horizontal scroll or clipping (`overflow: hidden` on text is a fail).
- Support `forced-colors` (Windows High Contrast) and `prefers-contrast: more`; never rely on `background-image` for meaning.
- Respect reduced transparency on iOS/macOS for glass surfaces.

---

## 8. Testing Protocol (cheap → thorough)

1. **Keyboard only:** unplug the mouse. Complete the primary task. Note every place you get lost or trapped.
2. **Zoom 200%** at 1280px wide. Anything clipped or overlapping.
3. **Grayscale / colourblind simulation.** Any meaning lost.
4. **Screen reader:** VoiceOver (⌘F5 on macOS), NVDA (Windows), TalkBack (Android). Check: page title, heading order, every control's name, form errors, live updates, dialog behaviour.
5. **Reduced motion** enabled. Nothing breaks, no meaning lost.
6. **Automated pass:** axe / Lighthouse for the cheap 30–40% — never as the whole test (it cannot judge names, order, or meaning).
7. **Contrast spot-check** on the muted tokens and any text over imagery.

---

## 9. Accessibility Audit (blocks merge)

1. Contrast: text 4.5:1, large 3:1, UI 3:1, focus 3:1 both sides?
2. Focus visible everywhere; order logical; not obscured by sticky chrome?
3. Keyboard path complete; no traps; standard keys; shortcuts remappable?
4. Native elements used; names present; states exposed via ARIA?
5. Headings in order, one `h1`; landmarks present; skip link first?
6. Modals: trap, `Escape`, restore focus, `aria-modal`?
7. Live regions throttled and correct politeness; nothing updates silently?
8. Forms: labels, `aria-describedby`, `aria-invalid`, focus on first error, autocomplete tokens?
9. Targets ≥24×24 (AA) / ≥44 preferred, spacing adequate?
10. Reduced motion, no flashing, media controls, captions?
11. 200% zoom and 320px reflow without loss?
12. `forced-colors` and `prefers-contrast` functional?
13. Screen-reader pass done and issues closed — not "planned"?
