---
name: unified-react-nextjs
description: Unified React 18/19 and Next.js App Router (13.5–16+ / Turbopack) guide covering Server/Client boundaries, hooks discipline, state trees, forms, caching, middleware/proxy naming, and prioritized performance optimization.
sources:
  - ECC-main/ECC-main/skills/react-patterns/SKILL.md
  - ECC-main/ECC-main/skills/react-performance/SKILL.md
  - ECC-main/ECC-main/skills/nextjs-turbopack/SKILL.md
  - C:/Users/mrleo/.agents/skills/nextjs-best-practices/SKILL.md
  - C:/Users/mrleo/.agents/skills/react-patterns/SKILL.md
---

# Unified React & Next.js

Idiomatic React 18/19 and Next.js App Router patterns paired with priority-ordered performance rules and Turbopack guidance.

## When to Use

- Writing, reviewing, or refactoring React 18/19 components, custom hooks, forms, Suspense/Error boundaries, or TypeScript props.
- Designing Next.js App Router (`app/`) routes, Server/Client boundaries, Route Handlers, Server Actions, caching/revalidation, or `proxy.ts`/`middleware.ts`.
- Diagnosing slow loads, async waterfalls, oversized client bundles, excessive re-renders, hydration mismatches, or slow dev/HMR startup.

## Core Workflow

1. **Draw Server vs. Client & App Router Boundaries**
   - Default to **Server Components** for data fetching, layouts, and static content. Opt into `"use client"` only for `useState`, `useEffect`, or event handlers; split mixed UIs into Server parent + Client child, passing serializable props or composing Server Components via `children` (never import a Server Component into a Client Component file).
   - Use App Router file conventions (`page.tsx`, `layout.tsx`, `loading.tsx`, `error.tsx`, `not-found.tsx`), route groups `(name)`, parallel routes `@slot`, and intercepting routes `(.)`.
   - **Middleware naming by Next.js version:** Next.js 16+ uses `proxy.ts` at the project root; pre-Next.js 16 uses `middleware.ts`. Do not flag `proxy.ts` as misnamed in Next.js 16+ projects.

2. **Place State, Data Fetching & Forms Deliberately**
   - **State placement:** Single component -> `useState`/`useReducer` (use lazy initializer `useState(() => ...)` for expensive init); parent + few descendants -> lift state; distant low-frequency reads (theme, auth, locale) -> split Context per concern; frequent app-wide client updates -> Zustand/Jotai/Redux Toolkit (with `useSyncExternalStore`); server-derived client cache -> TanStack Query / SWR.
   - **Next.js caching & deduplication:** Use RSC `await fetch()` (`default` static, `revalidate: N` ISR, `no-store` dynamic, `revalidatePath`/`revalidateTag`), `React.cache()` for per-request deduplication, and LRU/`unstable_cache` for cross-request static lookups.
   - **Forms:** Prefer React 19 `useActionState` + `"use server"` actions (and `useOptimistic` / `useTransition` for pending/optimistic UI); use React Hook Form or TanStack Form for multi-step, field-array, or cross-field validation.

3. **Optimize in Priority Order (Waterfalls -> Bundle -> Server -> Client -> Render)**
   - **1. Waterfalls (Critical):** Check cheap sync conditions before `await`; defer `await` into the branch that uses it; parallelize independent awaits via `Promise.all` or start promises early and await late; split sibling RSC awaits into child components wrapped in `<Suspense>` close to the data.
   - **2. Bundle Size (Critical):** Use direct module imports instead of barrel `index.ts` files (or Next.js 13.5+ `optimizePackageImports`); keep `import()` paths statically analyzable; lazy-load heavy/client-only components with `next/dynamic`; defer third-party scripts via `next/script` (`afterInteractive` / `lazyOnload`); preload on hover/focus (`preload`, `preconnect`).
   - **3. Server-Side (High):** Authenticate AND authorize inside every `"use server"` Server Action and Route Handler (validate inputs with Zod); project/paginate fields before passing props to Client Components; hoist static I/O (e.g., `readFileSync`) to module scope; use Next.js 15 `after()` for post-response logging/analytics.
   - **4. Dev & Build Tooling:** Keep Turbopack (default for `next dev` in Next.js 16+, using `.next` FS cache); drop to `--webpack` only for incompatible webpack plugins. Inspect production bundles with `@next/bundle-analyzer` or Next.js 16.1+ Bundle Analyzer.

4. **Profile & Map to Core Web Vitals**
   - Profile with React DevTools before adding manual `React.memo`, `useMemo`, or `useCallback` (and demote manual memoization when React Compiler is enabled).
   - Target bottlenecks by metric: **LCP** (waterfalls, bundle size, resource hints, `next/image` `priority`), **INP** (re-renders, rendering, JS micro-perf), **CLS** (Suspense skeleton sizing, image dimensions), **TBT** (bundle splitting, defer third-party scripts).

## Rules & Checklists

### React Core & Hooks Discipline
- [ ] **Pure render:** Compute derived values during render — never via `useEffect` + `setState`. Side effects live in event handlers or `useEffect`.
- [ ] **Hook hygiene:** Top-level only, consistent call order, clean up subscriptions/intervals/listeners, functional updaters (`setX(prev => ...)`) when next state depends on previous, primitive deps in `useEffect`, and `useEffectEvent` values omitted from deps.
- [ ] **Custom hooks:** Extract only when the same hook sequence is reused across 2+ components; prefer custom hooks over render props/HOCs for reusable logic.
- [ ] **Client fetching & listeners:** Share global event listeners through a singleton hook, mark scroll listeners `{ passive: true }`, and version/minimize `localStorage`.

### Re-renders, Rendering & Next.js Polish
- [ ] **Re-render control:** Read store state inside handlers (`useStore.getState()`) when not rendered; subscribe to derived booleans (`s.cart.length > 0`); hoist static JSX and default non-primitive props (`const EMPTY = []`); use `useRef` for frequent transient values; use `startTransition` / `useDeferredValue` for non-urgent updates.
- [ ] **Lists & conditional UI:** Use stable IDs as `key` (never index); virtualize lists >~50 complex rows (`@tanstack/react-virtual` / `react-window`) or use `content-visibility: auto; contain-intrinsic-size: auto 80px`; use ternary `{count > 0 ? <Badge /> : null}` instead of `{count && ...}`; use React 19 `<Activity>` to preserve hidden tab/accordion state.
- [ ] **Hydration & SVGs:** Prevent theme/locale flicker with an inline pre-hydration `<script>`; restrict `suppressHydrationWarning` to divergent leaf nodes; animate wrapper `<div>`s rather than `<svg>` elements and trim SVG coordinate precision.
- [ ] **Images & SEO:** Use `next/image` with responsive `sizes`, blur placeholders, and `priority` above the fold; define static `metadata` or `generateMetadata` (`title` 50–60 chars, `description` 150–160 chars, Open Graph image, canonical URL).

## Anti-Patterns

- Sequential `await` waterfalls for independent fetches or sibling RSC queries.
- Marking whole subtrees `"use client"`, importing Server Components into Client Components, or holding mutable module-level state on the server across requests.
- Using `useEffect` + `fetch` for application data (race conditions, no cache, no retry, no Suspense) or `useEffect` to sync derived state.
- Defining components inside another component's render body (destroys reconciliation and remounts children).
- Using array index as `key`, premature `React.memo`/`useMemo` without profiling, `{count && ...}` rendering literal `0`, skipping `loading.tsx`/`error.tsx`, or renaming `proxy.ts` back to `middleware.ts` in Next.js 16+.
