---
name: cenzo-content-ux-writing
description: Interface copy and UX writing — voice and tone by moment, label rules, error and empty-state copy, button verbs, microcopy patterns with before/after, numbers/dates/units, reading level, and localisation constraints. Use when writing any user-facing string, or when a flow is clear in layout but confusing in words.
version: 1.0
applies_to: ["web", "mobile app", "desktop"]
pairs_with: ["cenzo-forms-validation", "cenzo-typography", "cenzo-flows-onboarding", "cenzo-accessibility"]
---

# Content & UX Writing

Copy is interface. In most products the words are the UI: labels, states, errors, and confirmations carry more meaning than any icon.

Voice is constant; **tone flexes by moment**. A destructive confirmation is not the place for the same chirp as an onboarding greeting.

---

## 1. Rules That Always Apply

- **Second person, present tense.** "Your files are saved", not "The files have been saved by the system".
- **Specific counts beat vague reassurance.** "2 steps left" beats "Almost done!".
- **Front-load the information.** Users scan the first 2–3 words of every string.
- **Sentence case** for labels, buttons, headings, and menu items. Title Case reads as marketing and breaks in translation.
- **No filler.** Delete "please", "just", "simply", "in order to", "note that". Keep "please" only where refusal is genuinely harmful.
- **One exclamation mark per view, maximum.** Zero is a valid choice.
- **No internal vocabulary.** "Workspace manifest" and "entity" are yours, not the user's. Say "project" and "item".
- **Reading level ≤ grade 8** for consumer copy; the shortest word that is accurate wins.
- **Active voice, one idea per sentence.** Under ~20 words for UI strings.
- **Never blame the user.** No "You failed", "Invalid input", "Oops".
- **Name the artifact possessively.** "Your draft", "your streak" — possessive determiners manufacture endowment for free and orient the user.
- **Cap label length:** nav ≤ 16 chars, buttons ≤ 24, tabs ≤ 20, table headers ≤ 20, field labels ≤ 60.

---

## 2. Buttons and Actions

- **Verb + object:** "Create project", "Send invite", "Delete 3 files". Never "OK", "Submit", "Yes".
- The label must survive being read alone, out of context, and in a list of 5 buttons.
- **Never "Click here"** or "Learn more" without context — screen-reader users hear link lists.
- Confirmation buttons **repeat the verb from the dialog title**: "Delete project" / "Delete".
- Cancel is "Cancel" (never "No" — the question may be negative).
- Decline copy must be **neutral and specific**: "No thanks, I'll stay on the free plan".

---

## 3. Errors

Order: **what happened → why → what to do.**

| Bad | Good |
|---|---|
| "Error 422" | "That email is already registered. Sign in instead?" |
| "Invalid input" | "Card numbers are 16 digits — check the last four." |
| "You entered a bad date" | "Use the format DD/MM/YYYY, for example 04/07/2026." |
| "Something went wrong" | "We couldn't save your changes. Retry, or copy your text before leaving." |

- Keep a support code **alongside** human copy, never as a substitute.
- Never show a stack trace, a driver name, or an HTTP status to a consumer.
- Errors that require action are **persistent**, not toasts.
- Systemic outage copy: what's affected, what still works, what to do, when it was last updated.

---

## 4. Empty States

Three distinct messages — never one:

| Type | Structure |
|---|---|
| **First-run** | what this space is for → one primary action → an example or template |
| **Filtered empty** | the query quoted back → clear/adjust filters → count of what exists |
| **Error empty** | what failed → retry → support route |

Examples:

- First run: "No projects yet. Projects keep your files and teammates in one place." → *Create project*
- Filtered: "No projects match 'atlas'. Clear the filter to see all 12."
- Error: "We couldn't load your projects. Retry — or check the status page."

Empty states are the cheapest teaching moment in the product; they are shown exactly when the user has zero information.

---

## 5. Success, Progress, Confirmation

| Slot | Weak | Strong |
|---|---|---|
| Save | "Saved!" | "Draft saved · just now" |
| Progress | "Almost done!" | "2 of 4 steps left" |
| Waiting | "Loading…" | "Importing 128 of 400 rows…" |
| Success (destructive) | "Done" | "3 files deleted · Undo" |
| Copy | "Copied" | inline "Copied" on the component, 1.5s, no toast |
| Invite sent | "Success" | "Invite sent to sam@… — they'll get an email in a minute" |

- **Undo beats confirmation** wherever the action is reversible: toast with Undo for 5–10s.
- Confirmations state **the object and the consequence**: "Delete *Q3 Report*? Links to it will break."
- Never fake progress numbers — a bar that stalls at 87% is worse than no bar.

---

## 6. Numbers, Dates, Units

- Format with `Intl.*` per locale: dates, currency, plurals, lists.
- **Relative for recency, absolute for records:** "2 minutes ago" in a feed, "3 Dec 2026, 14:05" in an audit log. Never relative-only in a log.
- Abbreviate large counts only above ~10,000, and never in a place where the exact number matters (billing).
- **Tabular numerals** anywhere numbers align or update.
- Units after the number with a space except `%` and `°`: "12 kg", "24 %"→"24%" per locale convention. Use non-breaking spaces so a value never breaks from its unit.
- Ranges use en dashes; minus signs use `−`; never `--`.
- Plurals: use ICU messages, not `"{n} item(s)"`. One item, two items, 0 items.

---

## 7. Tone by Moment

| Moment | Tone | Avoid |
|---|---|---|
| First run | warm, brief, orienting | jokes, feature lists |
| Routine action | invisible, factual | celebration |
| Error | calm, specific, fix-forward | blame, apology loops |
| Destructive | plain, precise, no euphemism | "Are you sure?" ambiguity |
| Payment | plain, exact, no urgency theatre | scarcity, countdowns |
| Returning / re-engagement | specific, referencing their state | guilt, "we miss you" |
| Success (rare/milestone) | one beat of warmth, then stop | confetti in a work tool |

**Loss framing on the return path, gain framing on entry.** "You'll lose 41 days of streak" belongs on the cancel screen; "Start your first session" belongs on the empty state.

---

## 8. Localisation Constraints

- **+40% length headroom** in every button, tab, badge, and nav item (German/Russian +30–35%, Finnish can hit +50%).
- No text baked into images; no concatenated sentences (word order differs).
- Never build a string from fragments — use full ICU messages with placeholders.
- Avoid idioms, sports metaphors, and "e.g." abbreviations — they do not travel.
- Keep gendered nouns out of UI; prefer neutral constructions.
- Currency, decimal separators, and address order are locale data, not design choices.
- Punctuation: locale quotes («», „", “”), no Oxford comma assumptions.
- Right-to-left: mirrored layout, unchanged numerals (unless locale uses Arabic-Indic), icons with direction checked.

---

## 9. Copy Audit

1. Second person, present tense, sentence case?
2. Buttons are verb + object, unique out of context?
3. Errors say what/why/fix, blameless, persistent where actionable?
4. Three empty states distinct (first-run / filtered / error), each with an action?
5. Counts specific; progress real; no fake numbers?
6. Success copy names the object and the next step?
7. Numbers/dates/currency localised via `Intl`; plurals via ICU?
8. No filler words, no internal vocabulary, no exclamation spam?
9. +40% expansion tested in the tightest control?
10. No critical string inside an image; no concatenated sentences?
11. Loss framing only on exit paths, gain framing on entry?
12. Every string has a reason to exist — could it be cut?
