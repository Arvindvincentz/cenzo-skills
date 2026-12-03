---
name: cenzo-color-systems
description: Colour for interfaces — palette construction, 60-30-10, semantic/alias token layers, contrast maths (WCAG 2.2 ratios and APCA), dark mode ramps, colourblind-safe encoding, focus and state colour, and elevation by value. Use when building a palette, fixing contrast failures, adding dark mode, or choosing colour for meaning.
version: 1.0
applies_to: ["web", "mobile app", "desktop", "design system"]
pairs_with: ["cenzo-typography", "cenzo-accessibility", "cenzo-dataviz", "cenzo-design-systems-tokens"]
---

# Colour Systems

Colour is a **meaning channel and a salience channel at the same time**. Every colour decision is two decisions: *what it points at* and *how loud it is*. Systems that work separate those two concerns into tokens.

---

## 1. Structure

Three layers — never skip the middle one:

```
1. PRIMITIVE (raw)      --blue-500: #3b6ef5;   --grey-900: #0f1115;
2. SEMANTIC (role)      --color-action: var(--blue-500);
                        --color-text: var(--grey-900);
                        --color-surface: #fff;
3. COMPONENT (local)    --btn-bg: var(--color-action);
```

- **Components reference semantic, not primitive.** A component bound to `--blue-500` cannot be themed.
- Semantic names describe **role, not appearance**: `--color-danger`, not `--color-red`. `--color-red` lies the moment dark mode or a rebrand arrives.
- Minimum semantic set:

```
surface, surface-raised, surface-sunken, overlay
text, text-muted, text-subtle, text-inverse, text-on-accent
border, border-strong, divider
action, action-hover, action-pressed, action-subtle
danger, danger-subtle, warning, warning-subtle
success, success-subtle, info, info-subtle
focus-ring, selection
```

---

## 2. Palette Construction

- **Neutral ramp first.** 9–11 steps from `50` (near-white) to `950` (near-black). Most of any UI is neutral; a bad neutral ramp reads as "cheap" before anything else is noticed.
- **Avoid pure greys** — add 2–6% of the brand hue to neutrals so the page coheres.
- **Accent ramp:** 5–9 steps. You need at least: subtle background, border, base, hover, pressed, and text-on-accent.
- **Semantic hues:** red (danger), amber (warning), green (success), blue (info) — with a **subtle** variant for backgrounds at ~8–12% opacity and a **strong** variant for text (darkened for 4.5:1 on the subtle background).
- **60-30-10:** roughly 60% neutral surface, 30% secondary/structural, 10% accent. When accent exceeds ~15% of pixels, the accent stops meaning "act here".
- **Two accents maximum.** A "primary" and a "brand/emphasis". Three competing accents produce no hierarchy (see pre-attentive priority).

---

## 3. Contrast — the numbers

| Requirement | Ratio | Applies to |
|---|---|---|
| Body text | **4.5:1** | <24px regular, <18.66px bold |
| Large text | **3:1** | ≥24px regular or ≥18.66px bold |
| UI component boundaries | **3:1** | input borders, icons carrying meaning, toggles, checkbox outlines |
| Focus indicator | **3:1** | against *both* adjacent colours |
| Disabled text | exempt | but keep ≥2.5:1 so it's still identifiable as text |
| Placeholder | 4.5:1 | WCAG applies; "it's only a hint" is not an exemption |
| Non-text graphic needed to understand | **3:1** | chart lines, error icons |

**APCA (perceptual) guidance** — use it as a refinement, not a replacement, WCAG 2.2 AA is the legal floor:

| Content | APCA Lc target |
|---|---|
| Body text | ≥ 75 (Lc 90 for long-form) |
| Large/bold text | ≥ 60 |
| Placeholder / hint | ≥ 45 |
| Non-text / UI | ≥ 30 |

**Practical rules**

- Mid-greys are where contrast dies: `#767676` on white is exactly 4.54:1 — anything lighter fails. Test the *muted* token, not the primary.
- Coloured text on coloured subtle backgrounds is the most common failure. Compute it; don't eyeball.
- White text on a mid-tone brand colour usually fails. Either darken the brand for the button, or use dark text on the brand fill.
- Over imagery: scrim ≥40% black, or a solid plate behind the text. Gradients must pass at their **lightest** point under the text.

---

## 4. Dark Mode

- Do not invert. Build a second ramp:
  - Background: `#0f1115`–`#16181d` (not pure black).
  - Raised surfaces get **lighter** with elevation (the opposite of light mode), ~+4–6% lightness per level.
  - Borders lighten to ~12–18% opacity white, not the light-mode grey.
  - Accent: desaturate ~10–15% and lighten ~8%; a light-mode accent at full saturation vibrates on dark.
  - Text: `#e8eaed`-range, muted at ~65% opacity (use explicit colours, not opacity, so contrast is computable).
- **Shadows barely work on dark.** Use a 1px light border (`rgba(255,255,255,.08)`) or a lighter surface for elevation.
- Reduce weight by ~100 in dark mode (see `cenzo-typography` §11).
- Images and illustrations: avoid pure-white plates; add `filter: brightness(.9)` as a cheap fix, or provide a dark asset.

---

## 5. Colour and Meaning

- **Never encode meaning in hue alone.** Pair with icon, label, position, or pattern. Red/green status must carry a label or shape; deuteranopia (~6% of men) collapses the distinction.
- Test with a simulated deuteranopia/protanopia filter and in greyscale. If the state is ambiguous, add a non-colour cue.
- Colour terms for series/state should be **3:1 apart** in lightness to remain distinguishable in greyscale.
- **Focus ring:** 2px ring + 2px offset (`outline: 2px solid var(--focus-ring); outline-offset: 2px`) — never remove it, never rely on `box-shadow` alone (it can be clipped by `overflow: hidden`).
- **Selection:** visibly distinct from focus and from accent fills.
- Link colour inside body text must differ from surrounding text by more than hue — underline or weight.

---

## 6. Gradients, Blur, Transparency

- Gradients: keep the endpoints close in lightness (<15%), or text placed on them will fail at one end.
- Glass/blur effects (`backdrop-filter`): always include a `@supports` fallback with a solid or 80%-opaque background, and verify contrast on the **darkest and lightest** backdrop, not a mock.
- Alpha tokens over unknown backgrounds are uncomputable — prefer opaque surfaces for anything with text.
- Gradients at low opacity are a cheap way to add depth without stealing salience; use for surfaces, never for the primary action.

---

## 7. Accessibility of Colour Choice

- Do not use colour as the **only** indicator of: required fields, errors, links, selected tabs, active nav, status, or data series.
- Error states need icon + text + colour; a red border alone fails for both colourblind users and screen readers.
- The contrast floor above is a minimum, not a target — aim 6:1+ for body copy on consumer surfaces read outdoors.
- Users can force colours (Windows High Contrast / `forced-colors`): respect `@media (forced-colors: active)`, use `system-color` keywords, and never communicate via `background-image` alone (it's removed).

---

## 8. Colour Audit

1. Three layers present; components bound to semantic tokens only?
2. Every text/background pair computed, including muted and placeholder?
3. UI borders and icons at 3:1?
4. Focus indicator 2px+, offset, 3:1 on both sides, never removed?
5. Accent under ~15% of pixels on the primary screen?
6. Meaning duplicated off-hue (icon/label/shape)?
7. Greyscale + protanopia simulation still readable?
8. Dark mode is a ramp, not an inversion; borders lighten; accent desaturated?
9. Gradients/glass have solid fallbacks and pass at their worst point?
10. `forced-colors` mode still functional?
11. Selection, hover, focus, and pressed states visually distinct from each other?
