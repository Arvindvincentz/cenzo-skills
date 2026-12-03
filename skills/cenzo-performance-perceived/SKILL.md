---
name: cenzo-performance-perceived
description: Perceived performance as a UX property — latency bands, skeleton/optimistic/streaming strategies, Core Web Vitals budgets (LCP, CLS, INP), layout-shift prevention, font and image loading, and the perception tricks that are honest versus the ones that are not. Use when a product feels slow, when reducing load time, or when designing a loading experience.
version: 1.0
applies_to: ["web", "mobile app", "desktop"]
pairs_with: ["cenzo-interaction-states", "cenzo-motion", "cenzo-responsive-adaptive", "cenzo-typography"]
---

# Perceived Performance

**Users do not experience milliseconds; they experience uncertainty.** 200ms with no feedback feels slower than 900ms with a progress bar. Perceived speed is a design problem with engineering constraints, not the other way round.

---

## 1. Latency Bands

| Latency | User state | Required response |
|---|---|---|
| 0–100ms | instant, causal | nothing; just the state change |
| 100–300ms | slight delay, still direct | pressed/active state only |
| 300ms–1s | "it's working" | inline spinner in the control, layout unchanged |
| 1–3s | attention drifts | skeleton (known layout) or region spinner |
| 3–10s | task switching | determinate progress + stage label + leave-and-return |
| >10s | background | notify on completion; never hold the view |

---

## 2. Core Web Vitals Budgets

| Metric | Good | Needs work | Poor |
|---|---|---|---|
| **LCP** (largest contentful paint) | ≤2.5s | ≤4.0s | >4.0s |
| **INP** (interaction to next paint) | ≤200ms | ≤500ms | >500ms |
| **CLS** (cumulative layout shift) | ≤0.1 | ≤0.25 | >0.25 |

Budget per surface, enforced in CI. Additional app-level budgets:

- Interaction feedback < 100ms (a tap must respond even if the data doesn't).
- Route change < 400ms to *something* meaningful on screen.
- Font swap CLS ≈ 0 (metric-matched fallback).
- Main-thread long tasks < 50ms during interaction.

---

## 3. Strategy Ladder

Try in this order — the earlier the step, the better the perceived speed:

1. **Don't load it.** Defer, paginate, or compute less.
2. **Load less.** Ship the bytes for the first viewport only; lazy-load below the fold.
3. **Show the shell immediately.** Static layout + skeletons beats a spinner on white.
4. **Cache aggressively.** Stale-while-revalidate; render cached data instantly, refresh behind it.
5. **Stream.** Server-render the shell; stream the slow region into place.
6. **Preload on intent.** Hover/focus/viewport-proximity prefetch for likely next steps.
7. **Optimistic UI** for reversible writes, with rollback.
8. **Only then** optimise the raw time.

---

## 4. Skeletons, Spinners, Progress

- **Skeleton** when the layout is known: shape-matched, 5–8 rows, low-contrast shimmer (1.2–1.5s loop), static under reduced motion.
- **Spinner** when the layout is unknown or the region is small; centre it in the region that will fill.
- **Determinate progress** for anything >2s with countable work; show stage text ("Uploading 3 of 8").
- **Never** a skeleton for an empty state — it promises data that isn't coming.
- **Never** replace existing content with a skeleton on refresh; keep content and show a small inline indicator. Content disappearing reads as a crash.
- **Content jump** on skeleton→content (wrong row height) is a CLS bug and reads as slowness.

---

## 5. CLS Prevention

- Reserve space: `aspect-ratio` on media, explicit `width`/`height` on images, `min-height` on containers.
- **Fonts:** `size-adjust` / `ascent-override` metric-matched fallbacks, or `font-display: optional` for display type.
- **Ads, embeds, banners:** fixed slots, never injected above existing content.
- **Toasts/banners** overlay rather than push content.
- **Skeletons** must match the final block heights within a few px.
- Lazy-loaded content below a scroll position never shifts what's above it.

---

## 6. Fonts & Images

- Subset fonts (`unicode-range`), WOFF2, preload one file above the fold, `swap` for body / `optional` for display.
- `srcset` + `sizes`; AVIF/WebP; correct intrinsic dimensions.
- **Never lazy-load the LCP image.** `fetchpriority="high"` on it.
- Placeholder colour or blurred LQIP is fine; the placeholder must occupy the same box.

---

## 7. Honest vs Dishonest Perception Tricks

| Honest | Why it works | Dishonest |
|---|---|---|
| Skeleton shape-match | removes uncertainty | fake content that never resolves |
| Optimistic UI + rollback | instant feedback, real result | success shown before the write succeeded |
| Streaming shell | perceived progress | fake progress bar that pauses at 90% |
| Cached content + refresh | real data, instant | stale data presented as live with no indicator |
| Stage labels | explains the wait | invented stages that don't reflect work |
| Prefetching on intent | actual speed gain | blocking the main thread to look busy |

- **Never fake progress numbers.** A bar that stalls is worse than no bar; users watch it and learn the product lies.
- Optimistic UI without a failure path is a data-integrity bug, not a trick.

---

## 8. Perceived-Speed Audit

1. Every >300ms action has an inline indicator; every >1s has a skeleton or progress?
2. First paint is a shell, not a blank page or a full-screen spinner?
3. Refresh never blanks existing content?
4. CLS ≤0.1; all media and fonts reserve space?
5. LCP image prioritised, not lazy?
6. Optimistic writes reversible, with visible rollback on failure?
7. Long tasks <50ms during interaction (INP within budget)?
8. Progress is determinate and honest where determinable?
9. Cached data is labelled when stale (last-updated time)?
10. Prefetch only on real intent signals, never speculatively for everything?
11. Reduced-motion and slow-network conditions both checked (throttled 3G)?
12. Slow-path designed: timeout, retry, and a route that doesn't lose work?
