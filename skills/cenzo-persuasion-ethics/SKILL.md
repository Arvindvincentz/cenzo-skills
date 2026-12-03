---
name: cenzo-persuasion-ethics
description: Behavioural design and its limits — intensity tiers, loop selection by product type, reinforcement mechanics with evidence grades, conversion/pricing psychology, attention capture, friction asymmetry, the dark-pattern taxonomy with backfire signatures and kill criteria, current compliance constraints, and the humane off-ramp. Use for retention, engagement, upgrade, and growth surfaces, and for auditing manipulative patterns.
version: 5.0
applies_to: ["mobile app", "web", "desktop", "growth audit"]
pairs_with: ["cenzo-flows-onboarding", "cenzo-content-ux-writing", "cenzo-research-testing", "cenzo-visual-hierarchy"]
---

# Persuasion & Ethics

Behavioural mechanics are real and they work. That is precisely why they need limits: **mechanics without a tier tag, an event, and a kill criterion are decoration at best and abuse at worst.**

Design for the automatic visual system (<100ms) and for the reinforcement loop that decides whether the user returns. Hierarchy is the delivery mechanism for both.

---

## 1. Intensity Dial

| Tier | Target | Session goal | Traps/flow | Loops/view | Grade |
|---|---|---|---|---|---|
| **L1 Light** | Utility, pro tools, internal | Task completion | 0–1 | 0–1 | — |
| **L2 Hooked** | Consumer, social, media, commerce | Return visits, habit | 1–2 | 1 | — |
| **L3 Extractive** | F2P, growth-at-all-costs | Session length, conversion | 2 | 1 | — |

Declare it before coding. **Evidence grades:** A robust, B moderate, C contested/context-dependent (a C means *test on your users*, not *it is wrong*).

---

## 2. Loop Selection (one per view)

Two competing loops split the response and neither lands.

| Product | Primary loop | Why | Never use |
|---|---|---|---|
| Media / video | continuity + variable reward | content is infinite | streaks (media isn't a habit) |
| Social | variable reward + social proof | peer activity is the reward | progress bars (no endpoint) |
| Commerce | scarcity + loss aversion + near-miss | intent is time-bound | infinite scroll in checkout |
| Fitness / learning | goal gradient + streak + endowment | progress *is* the product | variable reward (undermines consistency) |
| Utility / pro | open loop + continuity | task completion is the promise | streaks, badges, near-miss |
| Health / finance | loss aversion + peak-end | stakes already high | novelty (reads as instability) |

**If the core job is finding a specific thing, the loop lives beside the search, never inside it.**

---

## 3. Reinforcement Mechanics

| Mechanic | Tier | Grade | Fires when |
|---|---|---|---|
| Variable ratio reward | L2 | B | payoff unpredictable per refresh; fixed schedules extinguish |
| Zeigarnik open loop | L2 | C | unresolved tasks held live: "1 of 4", unread markers, dangling series |
| Goal gradient | L2 | B | effort accelerates near completion; show 60–90%, never 0% |
| Endowment / IKEA | L2 | B | user builds something trivial early: picks 3 interests, names the thing |
| Curiosity gap | L2 | B | headline states what the user nearly knows, withholds resolution — specific beats teasing |
| Social proof | L2 | A | peer counts, second person, specific |
| Reciprocity | L2 | B | give before asking: free artifact, export, first result |
| Loss aversion over gain | L3 | C | streak about to break, rank about to drop, credits expiring |
| Sunk cost lock-in | L3 | B | accumulated streak, library, reputation rendered in the return path |
| Near-miss | L3 | C | 2 of 3 criteria, 92% match, rank 4 of 5 promoted |
| Peak-end shaping | L3 | B | engineer the intensity peak and the final beat; duration isn't remembered |

**Rules:** close one loop and open the next atomically; never let a loop close without a successor; never fake a progress number.

---

## 4. Conversion & Pricing

`L3` unless noted.

- **Anchoring** — high tier first, left to right, so the target reads as reasonable.
- **Decoy tier** — a deliberately poor-value option beside the target; plausible, not absurd.
- **Default bias** — the pre-selected plan is the target plan; **one** pre-tick maximum (stacked pre-ticks read as a trick).
- **Countdown** — real deadlines only; a timer that resets on reload is a lie users learn to ignore.
- **Scarcity** — "3 seats left" needs a real seat count behind it or it becomes a meme.
- **Drip** — `L3`: pre-fee headline, fees after commitment. Legal in many places, disliked everywhere.
- **Forced continuity** — `L3`: trials converting silently on a date mentioned once.
- **Confirmshaming** — `L3`: the decline carries self-directed cost.

**Honesty rule:** every number on a pricing surface must be derivable from the backend. One inflated count poisons every other number on the page.

---

## 5. Attention Capture

- `L2` **Continuity hijack** — infinite scroll, autoplay-next, related rail below fold. Nothing resolves.
- `L2` **Skeleton/shimmer** — motion in the loading state holds gaze better than a spinner.
- `L3` **Pull-to-refresh as slot machine** — physically rewarding, re-rolls the variable reward.
- `L3` **Notification escalation ladder** — in-app badge → banner → system toast → push → email; one rung per missed interval, never two at once.
- `L3` **Re-entry hooks** — resume state, continue-watching, draft autosave. Re-entry costs zero decisions.

---

## 6. Friction Engineering (and its limit)

Entry frictionless, exit not — but **keep the asymmetry legible**.

- `L2` **Asymmetric effort** — one tap in, multi-step out; exit routes through a secondary surface.
- `L3` **Roach motel** — unsubscribe costs more screens or a support contact than signup did.
- `L3` **Hidden close** — dismiss control low-contrast, small, offset, or delayed.
- `L3` **Sunk-cost reminder at exit** — "you'll lose your 41-day streak" on the cancel screen.

**Budget: two traps per flow maximum.** Three reads as hostile; the trust tax exceeds the gain.

---

## 7. Dark-Pattern Taxonomy

| Pattern | What it does | Legal exposure |
|---|---|---|
| **Roach motel** | easy in, hard out | DMA 6(6), ARL, FTC click-to-cancel |
| **Confirmshaming** | guilt on decline | consumer-protection scrutiny |
| **Hidden costs / drip** | fees at the last step | EU/UK/US state price-display rules |
| **Forced continuity** | silent trial conversion | auto-renew disclosure statutes |
| **Pre-checked consent** | consent by default | GDPR/ePrivacy invalid consent |
| **False urgency / fake scarcity** | invented timers and counts | UCPD misleading practices |
| **Fake social proof** | invented reviews/counts | FTC endorsement rules |
| **Obstruction** | needless steps to cancel/delete | DMA, DSA, ARL |
| **Privacy zuckering** | confusing settings that leak data | GDPR, DSA |
| **Bait and switch** | promise then substitute | UCPD |
| **Nagging** | repeated interruption | platform review rejection + DSA |
| **Confirm-shaming in cookie walls** | reject harder than accept | EDPB guidance: equal prominence |

---

## 8. Backfire Ledger

Instrument every mechanic; kill it when the signature appears.

| Mechanic | Failure signature | Kill criterion |
|---|---|---|
| Streak / loss aversion | rage-quit after one break; anxiety opens | break-recovery <20% → freeze tokens or drop it |
| Push ladder | opt-out climbs, opens decay | disable rate >5%/mo → cut a rung, batch by default |
| Badges | unread never clears; user stops looking | badge dwell >3 days → stale-expiring |
| Infinite scroll | search usage drops, "can't find it" tickets rise | completion −10% → pagination toggle |
| Variable reward | payoff too rare; feed feels empty | session-2 return <25% → raise base rate |
| Paywall truncation | bounce at the wall, not conversion | wall bounce >70% → preview more |
| Hidden close | repeated backdrop mis-taps | >15% accidental dismissals → enlarge |
| Auto-launch / tray | startup complaints | disable rate >3%/mo → default off |
| Near-miss | perceived as rigged | retry flat vs control → widen the band |
| Countdown | ignored, then resented | post-expiry CTR collapses → real deadlines only |
| Confirmshaming | read as noise | decline rate >80% → flatten the copy |

---

## 9. Compliance (verify current status per jurisdiction — dates fastest)

- **Cancellation symmetry:** EU DMA Art. 6(6) — cancel as easy as subscribe, same channel, same step count. This is the legal floor under the roach motel.
- **Auto-renew disclosure:** pre-contract, prominent, with amount, period, cancellation method. California ARL and similar require affirmative consent plus an easy online cancel.
- **Negative option / click-to-cancel:** US FTC rulemaking has moved repeatedly — confirm current status before shipping a trial; design to the strictest reading regardless.
- **Consent:** pre-ticked boxes invalid; reject as prominent as accept.
- **Drip pricing:** total including mandatory fees in the headline.
- **Odds disclosure:** randomised rewards in paid contexts must publish odds.
- **Streak upsell:** paid streak-freeze must state the streak is optional.

---

## 10. Humane Mode

Ship at every tier; make it visible at L3. Addiction without an off-ramp converts to resentment, then churn.

- A terminal state on at least one surface ("you're all caught up").
- Notifications batched by default; per-event only on opt-in.
- A weekly digest so one missed day is recoverable without panic.
- One-tap snooze on any recurring loop, no confirmation dialog.
- Real deadlines, real counts, no resetting timers.
- A visible "why you're seeing this" on any personalised surface.
- A real pause/downgrade option beside cancel.

---

## 11. Ethics Audit

1. Tier declared; traps counted and named (≤2 per flow)?
2. One loop per view; loop fits the product's core job?
3. Every mechanic has an event and a kill criterion?
4. Every number derivable from the backend (counts, seats, odds, timers)?
5. Exits legible: visible, ≥44px, not delayed, not confirmshamed?
6. Cancel as easy as subscribe, same channel, same steps?
7. Nothing pre-ticked; reject as prominent as accept?
8. Full price incl. fees before commitment; trial conversion date + amount stated at start?
9. Off-ramp present: terminal state, batched notifications, snooze, pause?
10. Personalised surfaces explain why?
11. No obstruction of data export or account deletion?
12. Would you defend this screen, with its numbers, in public?
