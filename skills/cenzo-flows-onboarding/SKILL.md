---
name: cenzo-flows-onboarding
description: Flow design — first run and activation, time-to-first-value, progressive disclosure, empty-to-populated transitions, upgrade/paywall placement, checkout flows, and recovery paths. Includes flow diagramming, interruption budget, and the flow audit. Use when designing onboarding, activation, upgrade, checkout, or any multi-step journey.
version: 1.0
applies_to: ["web", "mobile app", "desktop"]
pairs_with: ["cenzo-forms-validation", "cenzo-persuasion-ethics", "cenzo-content-ux-writing", "cenzo-navigation-ia"]
---

# Flows & Onboarding

A screen is a decision; a flow is a **narrative**. Most churn happens not because a screen is ugly but because the sequence asked for the wrong thing at the wrong moment.

---

## 1. Flow Model

Every flow has five beats:

```
1. ENTRY      what brought them here (intent, context, expectation)
2. ORIENT     what this is, what it will cost, how long it takes
3. COMMIT     the minimum information needed to deliver value
4. VALUE      the first moment the product does its job
5. RETURN     what persists, what comes next, how to resume
```

- **Entry intent is sacred.** A flow entered from "reset password" must not detour into a product tour.
- **Orient before commit.** State the time ("2 minutes"), the cost ("free, no card"), and the number of steps up front. Surprise is churn.
- **Interruption budget: ≤2 per flow.** Every modal, permission prompt, upsell, and confirmation spends from it.
- **One primary action per screen** in a flow. Choices slow progression geometrically.

---

## 2. Onboarding

| Approach | Use when | Risk |
|---|---|---|
| **No onboarding (product-led)** | the product is self-evident, value is instant | unclear first move |
| **Progressive / contextual** | most SaaS, most tools | needs good empty states (it does) |
| **Guided setup (3–5 steps)** | configuration required for value | abandonment mid-setup |
| **Tour / coach marks** | one or two non-obvious interactions | skipped instantly, forgotten |
| **Interactive sample data** | the product needs data to make sense | can confuse real vs sample |

Rules:

- **Time to first value < 60 seconds** for consumer; < 5 minutes for B2B tools. Anything longer needs a compelling reason stated up front.
- **≤3 steps before value.** Every step before value must earn itself: "we need this to render your dashboard" is earning it; "what's your role?" is not.
- **Ask for the minimum.** Defer profile fields, avatars, team invites, and preferences until after value (or into settings).
- **Sample data beats an empty state** for products whose value is only visible with content — clearly label it and make removing it one click.
- **Coach marks:** max 3, each ≤2 sentences, dismissible, never blocking, and never repeated after dismissal.
- **Skip must be honest:** if skipping means the product won't work, say so and offer a default instead of a dead end.
- **Account creation last** where possible; if it must come first, say what happens after.
- **Permissions on use, not on launch** — ask for notifications when the user has a reason to want one.

---

## 3. Activation

- Define the **activation event**: the single action correlated with retention (not "signed up"). Name it and instrument it.
- Build the shortest path from entry to that event; remove every step that is not on it.
- **Progress indicators:** show steps, not percentages ("Step 2 of 4"); if progress is shown as 0%, users feel no momentum — start at 15–20% or use named stages.
- **Checklists** (setup guides) work when: ≤5 items, each ≤1 action, each with a visible payoff, dismissible, and progress persisted. They fail when they're a second onboarding.
- Measure **step drop-off** per step, not just overall completion. Find the worst step; that's the fix.

---

## 4. Empty → Populated

- First-run empty state teaches and offers one path to populate.
- After the first item, the state should already demonstrate the product's value (a "good" default, an example row the user can edit or delete).
- **Import path** is often the fastest route to value: file import, CSV, "copy from URL", templates.
- Never leave the user with a genuinely blank canvas and no starting structure — that is a design debt paid by every new user.

---

## 5. Upgrade, Paywall, Trial

- **Paywall at value, not at curiosity.** Show what the paid tier does, on the object the user already cares about.
- **Never truncate content the user has already started** as the only conversion lever; it converts once and costs trust permanently (see `cenzo-persuasion-ethics`).
- **Pricing surface:** plan differences in a comparable table, the recommended plan marked (once), annual/monthly toggle honest about savings, and the exact billed total (fees included) before commitment.
- **Trial:** state the date, the amount, and how to cancel on the same screen that starts it. Reminder email before conversion. No silent conversion.
- **Cancel:** as easy as subscribe (EU DMA Art. 6(6) — same channel, same step count). Offer a pause or downgrade as a real alternative, not a maze.
- **Upgrade should preserve state**: after paying, land exactly where they were, with the thing they wanted unlocked.

---

## 6. Checkout

- One page preferred; if multi-step, ≤3 (details → payment → confirm).
- **Guest checkout available.** Account creation after purchase, not before.
- Show total cost (tax, shipping, fees) **on the first screen**, not at the end.
- Accept the payment methods the audience actually uses; wallet buttons (Apple/Google Pay) at the top for mobile.
- Autofill everywhere: address, card, email. Never block paste.
- **Never** pre-tick add-ons, insurance, or newsletters; never add items to the cart silently.
- Errors inline and specific; preserve entered data on failure; timeout handling with a retry that doesn't double-charge.
- Confirmation page: order number, what happens next, expected timing, and a way to reach support.

---

## 7. Recovery Paths

- **Abandoned flow** resumes at the right step, with saved data (see "redundant entry" in accessibility).
- **Error mid-flow** keeps the user's place; never resets to step 1.
- **Offline / slow network:** queue the action, show pending, retry, and never show a success that didn't happen.
- **Payment failure:** retry with the same details, name the reason ("card declined — try another method"), don't dump to an empty cart.
- **Timeout:** explain, offer session extension where possible.

---

## 8. Flow Audit

1. Entry intent preserved; no detours (tour, upsell) before value?
2. Value delivered in <60s (consumer) / <5min (B2B), or a reason stated?
3. ≤3 steps before value; every pre-value step justified?
4. Interruptions ≤2 (modals, permissions, upsells)?
5. Activation event defined and instrumented; per-step drop-off measured?
6. Empty state teaches; sample/import path exists?
7. Paywall at value with full price and fees; cancel as easy as subscribe?
8. Checkout: guest path, total cost early, no pre-ticked extras, data preserved on error?
9. Resume-after-abandon and error-mid-flow both keep position and data?
10. Every failure has a recovery path with a named cause and a next action?
11. Progress shown as steps or named stages, never a stalling percentage?
12. Success/return beat designed: what persists, what's next, how to get back?
