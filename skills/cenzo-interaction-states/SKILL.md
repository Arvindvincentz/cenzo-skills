---
name: cenzo-interaction-states
description: Every state an interactive element and view must have — default, hover, focus, pressed, disabled, selected, loading, empty, error, partial, success, offline. Includes feedback timing bands, optimistic UI rules, skeletons vs spinners, disabled-state honesty, and the state matrix that makes a component complete. Use when a control "feels dead" or a screen has no designed empty/loading/error path.
version: 1.0
applies_to: ["web", "mobile app", "desktop", "design system"]
pairs_with: ["cenzo-components-patterns", "cenzo-performance-perceived", "cenzo-accessibility", "cenzo-forms-validation"]
---

# Interaction States

An interface is a state machine. Most "buggy feeling" products are not buggy — they are **missing states**. A component is complete when every state below exists, is visually distinct, and is announced.

---

## 1. The Component State Matrix

Every interactive control needs all six:

| State | Visual | Notes |
|---|---|---|
| **Default** | base token | must be distinguishable without hover (touch has none) |
| **Hover** | +6–10% lightness or a 1-step token shift | desktop only; never the only affordance |
| **Focus** | 2px ring + 2px offset, 3:1 both sides | never removed; `:focus-visible` for pointer users |
| **Pressed / active** | −6–10% lightness, 0.5–1px translate or none | must feel instantaneous (<100ms) |
| **Disabled** | reduced contrast, `cursor: not-allowed`, no hover | **must state why** (tooltip or helper text) |
| **Selected / current** | distinct from focus and from accent fill | persistent, not hover-transient |

Plus four that most teams skip:

| State | Rule |
|---|---|
| **Loading / pending** | keep the label, replace it with a spinner **or** disable + spinner inline; never blank the button |
| **Read-only** | looks like text with an affordance hint, not like a disabled input |
| **Invalid** | border + icon + message, not colour alone |
| **Skeleton / placeholder** | shape-matched to final content; no spinner where a layout is known |

**Distinctness rule:** a user must be able to tell **hover** from **selected** from **focus** in a screenshot. If two of those look the same, one of them is lying.

---

## 2. View-Level States

Every data view needs eight:

| State | Design |
|---|---|
| **Loading (first)** | skeleton matching the final layout; ≤3 shimmer bands |
| **Loading (refresh)** | subtle inline indicator; **never** blank the existing content |
| **Empty (first-run)** | explain the value, one primary action, an example |
| **Empty (filtered)** | "No results for *X*" + clear-filters action; different from first-run |
| **Empty (error)** | error copy + retry + support route |
| **Partial** | show what loaded; mark the rest as unavailable; keep the page usable |
| **Full** | the normal case; must handle 1 item and 10,000 items |
| **Offline / stale** | banner with last-sync time; read-only where writes would fail |

Rules:

- **Empty ≠ error ≠ loading.** Three different messages. Shipping one "Nothing here" for all three is the most common state bug in production.
- Empty states are **the** place for teaching, because they are the moment of zero information.
- Empty state must not be a dead end: one action, always.
- Loading state must not exceed ~1s without progress information; beyond 3s, show what is happening.

---

## 3. Feedback Timing Bands

| Latency | What the user perceives | What to do |
|---|---|---|
| **< 100ms** | instant | no feedback needed beyond the state change |
| **100–300ms** | slightly slow, still direct | pressed state; no spinner |
| **300–1000ms** | "it's working" | inline spinner in the control, keep the layout |
| **1–3s** | attention drifts | skeleton or determinate progress; keep content visible |
| **3–10s** | task-switch risk | progress + what stage + ability to leave and come back |
| **> 10s** | background job | notify on completion; do not hold the user |

- **Optimistic UI** for reversible writes under 1s (likes, toggles, reorder). Always pair with a rollback path and a toast on failure.
- **Never optimistic** for money, irreversible deletes, or anything that can fail in a way the user must know about immediately.
- Animation durations: **100–150ms** for state change, **150–250ms** micro-interaction, **200–400ms** surface transition. Above 400ms, it's decoration.

---

## 4. Disabled vs Hidden vs Read-only

| Choice | Use when |
|---|---|
| **Disabled** | the action is valid but currently unavailable; must explain why nearby |
| **Hidden** | the action is irrelevant in this context (permissions, mode) |
| **Read-only** | the value is visible and copyable but not editable here |

- A disabled primary with no explanation is a dead end. Show the missing prerequisite inline ("Add a payment method to publish").
- Disabled buttons are invisible to screen readers in the flow — use `aria-disabled` + a real explanation, or keep it enabled and validate on submit with a clear message.
- Never disable the submit button as the only validation strategy; users cannot discover what is wrong.

---

## 5. Focus and Keyboard Behaviour

- Focus order = DOM order = visual order. Any mismatch is a bug.
- Focus is **visible on every element** including `<button>`, `<a>`, `[tabindex]`, custom radios, cards, and drag handles.
- Custom widgets need roving tabindex (one tab stop per group; arrows move within).
- Focus returns to the trigger when a dialog/popover closes.
- Focus never gets trapped in a non-modal region; only modal dialogs trap it.
- `Escape` closes the topmost transient surface; `Enter` activates the primary; `Space` toggles.
- Never `outline: none` without a replacement. Never `:focus` alone when you mean `:focus-visible`.

---

## 6. Skeletons vs Spinners vs Progress

| Situation | Use |
|---|---|
| Known layout, <3s | skeleton matching the shape |
| Unknown layout | spinner (centred, in the region) |
| Determinable work >2s | determinate progress bar with % or step |
| Background/parallel | inline indicator per affected region |
| Initial app boot | static shell + skeletons, not a splash screen |

- Skeleton row counts should match the expected content (5–8 rows), and shimmer must stop under `prefers-reduced-motion`.
- Skeletons must not be used as a fake content filler on **empty** states — they imply data is coming when it isn't.
- A spinner that never resolves is worse than an error. Always have a timeout path.

---

## 7. Error Surfaces

| Level | Surface | Copy requirement |
|---|---|---|
| Field | inline under the field | what's wrong + how to fix |
| Form | summary above submit + inline | which fields, with anchors |
| Action | toast/inline banner | what failed, retry action |
| Page | full state | cause + retry + alternative route |
| System | banner | scope, impact, ETA or workaround |

- Never colour-only. Icon + text + colour.
- Errors are **persistent** until fixed; toasts are transient and must never be the only carrier of an error a user must act on.
- Announce with `role="alert"` / `aria-live="assertive"` for errors, `polite` for counts and confirmations.
- Never blame the user, never expose a raw stack trace or status code alone.

---

## 8. State Audit

1. All 6 control states designed, incl. focus ring and disabled reason?
2. Hover / selected / focus visually distinguishable from each other?
3. Loading, refresh-loading, empty, filtered-empty, error, partial, offline all designed?
4. Feedback latency band matches the action's real duration?
5. Optimistic writes reversible, with rollback on failure?
6. Disabled states explain themselves in place?
7. Focus visible everywhere, order matches visual order, returns on close, `Escape` works?
8. Skeletons shape-match and stop shimmering under reduced motion?
9. Errors persistent where they must be acted upon, announced to AT?
10. Read-only vs disabled vs hidden chosen deliberately?
