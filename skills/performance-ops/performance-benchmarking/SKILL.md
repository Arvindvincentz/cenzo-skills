---
name: performance-benchmarking
description: "Measure, profile, baseline, and detect regressions across web Core Web Vitals, API latency, build pipelines, runtime/memory bottlenecks, and competitive positioning benchmarks. Use when auditing page speed, diagnosing slowness, capturing performance baselines, profiling bundles/runtime, or scoring a scoped competitor set."
sources:
  - gstack-main/gstack-main/benchmark/SKILL.md
  - gstack-main/gstack-main/benchmark/sections/vet-the-number.md
  - ECC-main/ECC-main/skills/benchmark/SKILL.md
  - ECC-main/ECC-main/skills/benchmark-methodology/SKILL.md
  - .agents/skills/performance-profiling/SKILL.md
---

# Unified Performance & Benchmarking

Measure first, analyze with real numbers, fix the primary limiter, and validate against baselines. Covers both **Technical Performance & Profiling** (Web Vitals, APIs, builds, runtime) and **Competitive Positioning Benchmarking** (evidence-anchored scoring).

## When to Use

- Auditing page speed, Core Web Vitals, or bundle/runtime regressions before or after a PR or launch
- Investigating "it feels slow" reports across frontend, API endpoints, or build/test loops
- Capturing or comparing reproducible performance baselines and historical trends
- Scoring a scoped, tiered competitor set across structured dimensions and a strategic tension 2x2 plot

## Core Workflow

### Track A: Technical Performance & Profiling

1. **Baseline & Setup (Measure First)**
   - Refresh git index before timing git-spawning steps (`git update-index --refresh`) to avoid stale-index noise.
   - Define the target scope:
     - **Page Performance:** Measure via live browser (`performance.getEntriesByType("navigation" | "paint" | "resource")`, `PerformanceObserver` for `largest-contentful-paint`) or Lighthouse/RUM. Capture TTFB, FCP, LCP, CLS, INP, DOM Interactive/Complete, Full Load, total requests, total transfer bytes, and JS/CSS bundle sizes.
     - **API Performance:** Hit endpoints (e.g., 100 requests, 10 concurrent) to measure p50/p95/p99 latency, response size, and status codes against SLAs.
     - **Build Performance:** Time cold builds, HMR, test suites, typechecking, linting, and Docker builds.
   - Run **5+ iterations** per page/side (interleaving A, B, A, B when comparing); compute the **median** and record min–max **range**. Reserve single-run checks (`--quick`) for rough ballparks only—never for A/B choices.
   - Persist baselines as JSON (e.g., `.gstack/benchmark-reports/baselines/baseline.json` or `.ecc/benchmarks/`) with timestamped immutable snapshots for trend tracking.

2. **Vet the Number (7-Point Rigor Check)**
   Before reporting any speedup, regression, or delta, verify from actual runs:
   1. **Why not double?** Name the single limiting resource or stage (CPU core, script parse, serialized request chain, link bandwidth). Profile in a separate unreported run so profiler overhead doesn't skew timing.
   2. **Was it tuned?** Both sides must use production builds/flags, equivalent cache warmth, and matching versions.
   3. **Did it break a limit?** Sanity-check arithmetic (e.g., removing a 10% stage yields at most ~11% speedup; exceeding physical/stage limits indicates a bug, no-op, or unintended cache).
   4. **Did it error?** Count failures, timeouts, retries, and non-2xx responses; verify output correctness (rejections are fast, retries are slow).
   5. **Does it reproduce?** Report run count, median, and range; deltas smaller than run-to-run spread are no measurable difference.
   6. **Does it matter?** Frame micro-benchmarks as a share of the end-to-end user path under realistic data and concurrency.
   7. **Did it even happen?** Confirm work executed inside the timed region (watch for unawaited promises, lazy generators, or timeouts).

3. **Identify & Optimize Bottlenecks**
   - **Bundle Analysis:** Inspect top dependencies, duplicate chunks, low-coverage unused code, and unsplit routes; fix via targeted module imports, deduping, route-based code splitting, and tree-shaking.
   - **Runtime & Memory:** In DevTools Performance, target long tasks (>50ms), layout/paint thrashing, and heavy scripts; in Memory, inspect growing heaps, large retained objects, and detached DOM nodes.
   - **Quick-Win Priorities:** (1) Compression, (2) Lazy-load images & set explicit `width`/`height` for CLS, (3) Code-split routes, (4) Cache static assets, (5) Optimize/defer render-blocking scripts (flag third-party scripts separately as context).
   - **Validate:** Re-run the baseline comparison and report verdict (`faster`, `slower`, `no measurable difference`, or `inconclusive` if missing limiter/runs/error checks).

### Track B: Competitive Positioning Benchmark

1. **Establish Client Positioning Brief:** Define the **strategic tension** (two poles forming the target white-space, scored separately), **differentiator**, and **brand balance**.
2. **Collect Evidence (Cheapest Signal First):** Inspect competitor's site (homepage + case study), case studies (*asserted* vs. *proven* outcomes), review directories (e.g., Clutch), LinkedIn, portfolio/craft platforms, and content channels.
3. **Score 9 Weighted Dimensions (1–5 Rubric):**
   - 1: Absent/generic · 2: Below par · 3: Competent/table-stakes · 4: Strong/distinctive · 5: Category-defining.
   - Weights (sum 100%, synthesis guide only): Positioning clarity (18%), Brand voice (15%), Visual craft (15%), Service packaging (12%), Evidence & credibility (12%), Enterprise-readiness (10%), Thought leadership (8%), Pricing transparency (5%), Client's strategic tension (5% flag — score **both poles separately** on 1–5 and plot a 2x2).
4. **Calibrate & Output Profile Cards:** Re-read scores side-by-side across the set so a "4" means the same everywhere; produce one standardized profile card per competitor with one-line justifications and source links.

## Rules & Checklists

### Core Web Vitals & Performance Budgets
- **Core Web Vitals:** LCP `< 2.5s` (poor `> 4.0s`) · INP `< 200ms` (poor `> 500ms`) · CLS `< 0.1` (poor `> 0.25`) · FCP `< 1.8s` · TTFB `< 800ms`.
- **Resource Budgets:** Total JS `< 500KB` (or `< 200KB` gzipped) · Total CSS `< 100KB` · Total page weight/transfer `< 1–2MB` · HTTP requests `< 50`.
- **Budget Grading:** `FAIL` at/above budget, `WARNING` at 90–99%, `PASS` below 90%; Grade `A` (all below budget), `B` (≥2/3), `C` (≥1/2), `D` (<1/2).

### Regression Thresholds
- **Timing metrics:** `> 50%` OR `> 500ms` increase = `REGRESSION`; `> 20%` increase = `WARNING`.
- **Bundle & transfer size:** `> 25%` increase = `REGRESSION`; `> 10%` increase = `WARNING`.
- **Request count:** `> 30%` increase = `WARNING`.
- Deltas smaller than either side's `range_ms` (`max - min`) are `OK` (no measurable difference).

### Read-Only & Evidence Rules
- Measure actual entries/runs—never estimate or extrapolate from code reads.
- Distinguish first-party fixes from third-party script overhead; keep benchmarks read-only unless explicitly asked to optimize code.
- In competitive benchmarks, every score requires a one-line justification and source link; calibrate across the set and never blend into a single composite score.

## Anti-Patterns

- **Guessing or micro-optimizing early** instead of profiling first and removing/fixing the biggest bottleneck ("the fastest code is code that doesn't run").
- **Reporting unvetted deltas** (single-run comparisons, untuned debug builds, ignoring errors/retries, unnamed limiters, or deltas inside noise range).
- **Zeroing missing metrics** (`null` LCP must be recorded as missing/`N/A`, never `0`).
- **Averaging competitive tension poles or creating a composite score**, which hides the strategic asymmetry and white-space findings.
- **Treating asserted marketing copy as proven evidence** or letting aesthetic affinity bias distort commercial credibility scores.
