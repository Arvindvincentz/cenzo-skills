---
name: cenzo-forms-validation
description: Forms end to end — labels, required/optional signalling, input types and autofill tokens, validation timing, error placement, multi-step structure, destructive confirms, and mobile keyboard behaviour. Includes the field anatomy, table of input-type/autocomplete pairings, and the form audit. Use whenever building or reviewing any form, checkout, settings page, or wizard.
version: 1.0
applies_to: ["web", "mobile app", "desktop"]
pairs_with: ["cenzo-content-ux-writing", "cenzo-accessibility", "cenzo-interaction-states", "cenzo-flows-onboarding"]
---

# Forms & Validation

Forms are where intent is most fragile. Every unnecessary field, ambiguous label, and mistimed error costs completion. Principles: **ask once, ask late, ask in the user's units, and never make them guess what went wrong.**

---

## 1. Field Anatomy

```
┌ Label (always visible, above the field) ──────────┐
│ [optional badge]                     (Optional)  │
│ ┌──────────────────────────────────────────────┐ │
│ │ icon?  value / placeholder            unit   │ │
│ └──────────────────────────────────────────────┘ │
│ Helper text (what it's for, format, constraints)  │
│ ⚠ Error message (replaces helper when present)    │
│ remaining count / strength meter (if applicable)  │
└───────────────────────────────────────────────────┘
```

- **Label above the field**, left-aligned, sentence case, ≤ 40–60 chars. Above beats left-aligned for mixed field widths and for mobile.
- **Placeholders are not labels.** They vanish on typing, fail contrast often, and confuse screen readers. Use them only for format examples.
- **Required marking:** mark the **optional** field, not the required one, when most fields are required. Otherwise an asterisk + a legend. Never colour-only.
- **Helper text always visible** for anything with a format rule; do not hide it in a tooltip.
- Field width should signal expected input length (ZIP narrow, address wide). Uniform-width fields are a wasted cue.
- Group related fields with a `fieldset` + `legend`, and keep groups ≤5 fields.

---

## 2. Input Types and Autofill

| Data | `type` | `autocomplete` | Notes |
|---|---|---|---|
| Email | `email` | `email` | `inputmode="email"`, no autocapitalise |
| Phone | `tel` | `tel` (+`tel-national`) | `inputmode="tel"` |
| Name | `text` | `given-name` / `family-name` | never one field if you need them apart |
| Address | `text` | `address-line1`, `postal-code`, `country` | use autofill, order per locale |
| Password (new) | `password` | `new-password` | show/hide toggle, strength meter |
| Password (login) | `password` | `current-password` | never block paste |
| Card | `text` | `cc-number`, `cc-exp`, `cc-csc` | `inputmode="numeric"`, spaces grouped |
| OTP | `text` | `one-time-code` | single input with `inputmode="numeric"`, or auto-advance group |
| Search | `search` | — | `enterkeyhint="search"` |
| Number | `number` **or** `text` + `inputmode="numeric"` | | `number` on desktop shows spinners and permits `e`; prefer text+numeric for IDs |

- **Never block paste** anywhere. Password managers and card autofill are the highest-value convenience in the product.
- Set `enterkeyhint` (`done`, `next`, `send`, `search`) and `autocapitalize="none"` on emails/handles.
- Use the right `type` so the correct mobile keyboard appears — the single cheapest mobile win.
- Format as they type (card groups of 4, phone groups) but **store unformatted**.

---

## 3. Validation Timing

| Moment | What to do |
|---|---|
| **Before input** | validate nothing; you have no data |
| **While typing (first time)** | only show *positive* affordances (strength, remaining chars) |
| **On blur** | validate that field; show its error inline |
| **On submit** | validate all; show a summary at the top + inline errors |
| **After a field has errored** | re-validate live as they fix it (so the error clears immediately) |

- **Never error on the first keystroke** of a field the user just touched — it is the single most common form bug.
- Errors appear **next to the field**, above the input or below it (pick one, stay consistent), never only at the top.
- Move focus to the first invalid field on submit, and scroll it into view.
- Preserve all valid input on failure. Clearing a form on error is unforgivable.
- Server errors map back to the exact field where possible, with a field-agnostic fallback at the top.

---

## 4. Error Message Rules

- State **what happened**, **why**, and **how to fix** — in that order, ≤2 sentences.
- No blame ("You entered an invalid date" → "Use the format DD/MM/YYYY").
- No jargon or error codes as the only text; keep the code for support.
- Be specific: "Password must be at least 12 characters" beats "Password too weak".
- Neutral, present tense, no exclamation marks, no "Oops".
- Never a modal for a field error.
- Include the constraint **before** the error where possible (helper text), so the error is a reminder, not a surprise.

---

## 5. Structure & Flow

- **One column.** Multi-column forms increase error rate and break at 320px. Exceptions: paired short fields (city/ZIP, expiry/CVC), and only at ≥768px.
- **Order by user's mental model**, not by database schema.
- **Progressive disclosure:** show only what's needed now; reveal conditionals on the answer that creates them.
- **Group into steps when > ~7 fields** or when there are logical stages. Show step count ("Step 2 of 4") and allow back without losing data.
- **Save progress** for anything longer than one screen; state where it's saved.
- **Defer account creation** until after value is delivered where the business allows (and say what happens next).
- Mobile: single column, labels above, inputs ≥44px tall, primary CTA full-width and sticky at the bottom with safe-area padding.
- Never put a second primary (newsletter signup, upsell) inside the submit region of the main form.

---

## 6. Destructive & Consequential Actions

- **Confirm** only irreversible or high-cost actions. Confirming everything trains click-through.
- The confirm names the object and the consequence: "Delete *Q3 Report*? This cannot be undone."
- The destructive button is labelled with the verb ("Delete"), styled danger, and **not** the default focus.
- Prefer **undo** over confirmation when the action is reversible (5–10s toast with Undo).
- For bulk/irreversible loss, require typing the object name — sparingly, or it becomes ritual.
- Never pre-check consent, never pre-select the paid plan, never default to "keep my subscription".

---

## 7. Special Cases

| Case | Rule |
|---|---|
| **Date** | three separate fields or a picker with a typed fallback; label the format |
| **File upload** | show accepted types/size before the click; progress per file; retry per file |
| **Multi-select** | show selected as removable chips; never a scroll box of 200 options |
| **Search/filter** | debounce 200–300ms; keep filters visible as chips; show result count |
| **Currency** | symbol in-field, `inputmode="decimal"`, tabular numerals, no rounding surprise on submit |
| **Long text** | character count when there's a limit, and enforce at paste not just typing |
| **Amounts/quantities** | stepper with direct entry; never a spinner-only quantity |
| **Login** | one "email or username" field is fine; no forced case; show/hide password; no "forgot" hidden link |

---

## 8. Form Audit

1. Label above, visible, sentence case, no placeholder-as-label?
2. Required vs optional signalled non-colour-only?
3. Correct `type` + `autocomplete` + `inputmode` on every field?
4. Paste allowed everywhere; password managers work?
5. Validation on blur and submit, never on first keystroke; live re-validation after an error?
6. Errors inline, specific, blameless; focus moves to first invalid; inputs preserved?
7. One column ≤768px; paired fields only when short; no horizontal scroll at 320px?
8. Steps ≤4 with count and back-without-loss for long forms?
9. Destructive actions name the object; undo preferred over confirm where reversible?
10. Submit reachable, ≥44px, full-width on mobile, sticky with safe-area padding?
11. Screen reader: label association, `aria-describedby` on helper + error, invalid state exposed?
12. Success state designed and announced (not just a redirect)?
