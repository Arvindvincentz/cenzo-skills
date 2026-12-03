---
name: cenzo-typography
description: UI typography with usable numbers — modular type scales by context, size/line-height tables, measure, tracking by size, weight discipline, pairing, variable fonts and OpenType features, truncation, font loading, dark-mode compensation, and internationalisation (expansion, CJK, RTL). Use when choosing type, fixing readability, or building type tokens.
version: 1.0
applies_to: ["web", "mobile app", "desktop", "design system"]
pairs_with: ["cenzo-color-systems", "cenzo-layout-grid-spacing", "cenzo-accessibility", "cenzo-content-ux-writing"]
---

# Typography

Typography carries ~90% of interface content. Most interface type problems are four numbers: **size, line-height, measure, and weight jumps.** Get those right and pairing is a detail.

---

## 1. Size Systems

Use a **modular scale** with a small ratio for product UI and a larger one for marketing.

| Ratio | Name | Feel |
|---|---|---|
| 1.125 | major second | very tight, dense UI |
| 1.2 | minor third | **default for product UI** |
| 1.25 | major third | comfortable app / marketing |
| 1.333 | perfect fourth | editorial, landing pages |
| 1.5 | perfect fifth | dramatic, few steps only |

**Product UI scale (1.2 from 16px, snapped to whole px):**

```
12 · 14 · 16 · 19 · 23 · 28 · 33 · 40
```

**Marketing scale (1.333 from 18px):**

```
14 · 16 · 18 · 24 · 32 · 42 · 56 · 75
```

Rules:

- **≤6 sizes** in a product UI. Seven or more means the scale is not a scale.
- Sizes must be **named by role**, not by number: `caption / body / body-lg / heading-sm / heading / display`.
- **Absolute floor: 12px** for any real text; 11px only for non-essential legal text; 10px is unreadable on non-retina.
- **Minimum mobile body: 16px.** Below that, iOS Safari zooms form fields on focus and the whole page reads as cramped.
- Never scale text with viewport width alone (`vw` without `clamp`) — it breaks zoom and read-ability at 320px.

---

## 2. Line-height

| Text role | Size | Line-height | Ratio |
|---|---|---|---|
| Display / hero | 40–75px | 1.05–1.15 | tight |
| Heading | 23–33px | 1.2–1.3 | |
| Body (UI) | 14–16px | 1.4–1.5 | |
| Body (long prose) | 16–19px | 1.55–1.65 | |
| Caption / meta | 12–13px | 1.35–1.45 | |
| Button / control label | 14–16px | 1.0–1.2 (fixed height) | |
| CJK body | 15–17px | 1.7–1.8 | needs more air |

- **Inverse relationship:** the larger the type, the tighter the line-height. A 56px headline at 1.5 has holes in it.
- Body text below 1.35 leading reads as a wall; above 1.75 the lines stop grouping.
- Set line-height in **unitless** values for text (`1.5`), fixed px for controls.

---

## 3. Measure

- **45–75 characters per line**, ideal ≈ **65ch**. Mobile ≈ 35–45ch.
- Above 90ch the eye loses the return sweep; below 30ch the rhythm breaks into confetti.
- Implement with `max-width: 68ch` (=68 × width of "0"), never `max-width: 800px` for prose.
- Hyphenation: enable only with `lang` set and measure < 45ch; otherwise it creates ugly breaks in short measures.
- Widows/orphans: `text-wrap: pretty` where supported; otherwise accept at small scale rather than hand-nudging.

---

## 4. Tracking (letter-spacing)

| Situation | Tracking |
|---|---|
| 40px+ display | `-0.02em` to `-0.01em` |
| 23–33px heading | `-0.01em` to `0` |
| 14–16px body | `0` |
| **All-caps / small caps** | `+0.05em` to `+0.08em` |
| 12px caption | `+0.01em` |
| Buttons (uppercase) | `+0.04em` |

Large type looks loose because spacing is absolute, not relative — optical tracking is the fix, and it is nearly free.

---

## 5. Weight & Emphasis

- **2–3 weights max** per product: 400 body, 600 emphasis/heading, optionally 500 for controls.
- **Bold beats italic** for UI emphasis. Italics are for titles of works, variables, and inline asides — and they degrade in many UI sans-serifs.
- **Bold as emphasis competes with bold as hierarchy.** If every heading is 700, emphasis inside body text loses meaning. Keep one bold job per context.
- **Never use caps for long strings.** Caps kill word-shape recognition; reserve them for ≤3-word labels and add tracking.
- Underline is reserved for **links in body copy**. Do not underline non-links and do not remove underlines from inline links inside prose.
- Colour is the **third** emphasis channel — a link must remain distinguishable in greyscale (underline or weight), which is also a WCAG requirement (not colour alone).

---

## 6. Hierarchy in Type (the reliable ladder)

Adjustment order, cheapest and most legible first:

1. **Size** — one step keeps relationships clear; two steps and it becomes a section.
2. **Weight** — 400 → 600 for the same size reads as hierarchy without layout cost.
3. **Colour/value** — muted for secondary, full-contrast for primary.
4. **Space** — space above a block makes it a heading more reliably than size does.
5. **Case / tracking** — last resort for small labels.

Three levels is usually enough: **primary (heading/body) → secondary (muted meta) → tertiary (caption/hint)**. Four+ levels in a card are almost always an information-architecture problem.

---

## 7. Pairing

- **One family for UI is nearly always right.** Two families earn their place only when one carries a distinct voice (display/brand) and the other carries data and UI.
- Pair by **contrast in one axis only**: serif display + sans body, or geometric display + neutral text sans. Pairing two similar sans-serifs looks like a mistake, not a choice.
- Match **x-height** and apparent weight, not nominal weight. A 400 in one family often matches a 500 in another.
- Keep the pairing decision in **two variables** (`--font-display`, `--font-ui`) so a rebrand is one edit.
- Verify the pairing at **14px in a table cell** — that is where personality dies and legibility matters.

---

## 8. Numerals and Data

- **`font-variant-numeric: tabular-nums`** for anything that updates or aligns in a column: prices, timers, table figures, counters.
- Proportional numerals for prose ("3 items" reads better proportional, but consistency in a list matters more).
- **Never** let a live-updating number shift width — tabular nums or a fixed min-width prevents layout jitter.
- Monospace only for code, IDs, tokens, and aligning character columns. Monospace body copy is a style choice with a legibility cost.
- Currency and units: keep the symbol smaller or muted rather than tiny, and never break `$1,299.00` across lines (`white-space: nowrap` on amounts).

---

## 9. Truncation and Overflow

| Method | Use | Rule |
|---|---|---|
| Single-line ellipsis | names, labels, breadcrumbs | `text-overflow: ellipsis` + `min-width: 0` on flex parents |
| Multi-line clamp | descriptions, cards | `-webkit-line-clamp: 2–3` |
| Fade mask | previews where cut text is intentional | `mask-image: linear-gradient()`; see closure in perception |
| Mid-string ellipsis | file names, emails, paths | keep the tail: `report…final.pdf` |

- Always give the full value on hover/focus (`title` or a tooltip is the floor; long-press on mobile).
- Truncation must never remove the differentiating part: `Invoice_2024…` for twelve files is a bug.
- **Never truncate a primary CTA label.** Shorten the copy instead.
- Allow 2 lines of button label on mobile before truncating; translate-blowup is predictable (+30%).

---

## 10. Font Loading

```css
@font-face {
  font-family: "Inter";
  src: url("/inter.woff2") format("woff2-variations");
  font-weight: 100 900;              /* variable range */
  font-display: swap;                /* or optional for display type */
  unicode-range: U+0000-00FF;        /* don't download what you don't render */
  size-adjust: 100%;                 /* match fallback metrics */
}
:root {
  --font-ui: "Inter", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --font-display: "Fraunces", Georgia, serif;
  --font-mono: ui-monospace, "SF Mono", Menlo, monospace;
}
```

- `swap` for body (FOUC beats FOIT), `optional` for display type (no late swap).
- **Metric-matched fallbacks** via `size-adjust` / `ascent-override` cut CLS to near zero.
- 1 variable file beats 4 static weights. Subset with `unicode-range` for multi-script sites.
- Preload only the font used above the fold, and only one.
- A system-font stack is a legitimate design decision for tools — zero shift, zero cost.

---

## 11. Dark Mode Type

- Dark mode text appears **bolder and tighter** than on light. Compensate: reduce weight by ~100 (700 → 600), increase line-height by ~0.05, and lower pure-white to ~85–92% lightness (`#e6e6e6` range) to cut halation.
- **Never** pure `#fff` body text on pure `#000` — glare and astigmatism bloom. Use `#0f1115`–`#16181d` backgrounds.
- Serif and very light weights (100–300) fail on dark: they thin to moiré.

---

## 12. Internationalisation

- **Text expansion:** German/Russian +30–35%, Finnish +50% for short strings, CJK −20–50%. Design every button, tab, and badge with **+40% headroom** or wrap gracefully.
- Never fix a container's width to the English string. Use padding + `max-width` + wrap.
- **CJK:** no italics (use emphasis dots/weight), line-height 1.7+, avoid letter-spacing on Han characters, break anywhere with `line-break: strict`.
- **RTL:** mirror layout, but not icons that encode direction in the physical world (clocks, play buttons, logos). Logical properties (`margin-inline-start`, `padding-inline`) make this free.
- Use `lang` on every localised block so hyphenation, quotes, and screen-reader pronunciation work.
- Format numbers/dates/currency per locale (`Intl.NumberFormat`), never by string concatenation.
- Avoid text-in-image entirely; it is untranslatable, unzoomable, and inaccessible.

---

## 13. Type Audit

1. Sizes from one scale, ≤6 in the UI? Any value under 12px?
2. Mobile body ≥16px, and inputs ≥16px (no iOS zoom)?
3. Line-height inverse to size; body 1.4–1.55, prose 1.55–1.65?
4. Measure 45–75ch, enforced with `ch`?
5. Tracking adjusted for display and caps?
6. ≤3 weights; one bold job per context; emphasis via bold not italic?
7. Inline links underlined (or otherwise non-colour-distinguishable)?
8. Numbers tabular where they align or update?
9. Truncation preserves the identifying part; full value reachable?
10. Metrics-matched fallback + `font-display` set; CLS from font near 0?
11. Dark mode weight/line-height compensated?
12. +40% expansion room verified in buttons, tabs, nav, table headers?
13. Screenshot at 200% zoom still legible and unwrapped wrongly?
