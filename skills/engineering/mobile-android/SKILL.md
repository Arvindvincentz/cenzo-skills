---
name: mobile-android
description: End-to-end Android & Play Store app engineering covering Jetpack Compose, adaptive edge-to-edge (SDK 35+), R8 shrinking/obfuscation, ANR prevention & Android Vitals, mobile testing pyramid (unit, Robolectric/Compose UI, screenshot, device E2E), symbolication/Crashlytics SLOs, and Play Policy alignment. Use when building, optimizing, testing, or auditing Android apps for Google Play.
sources:
  - android/skills/jetpack-compose/jetpack-compose-performance/SKILL.md
  - android/skills/system/edge-to-edge/SKILL.md
  - android/skills/performance/r8-analyzer/SKILL.md
  - android/skills/performance/anr-audit-and-fix/SKILL.md
  - android/skills/testing/testing-setup/SKILL.md
  - android/skills/play/play-policy-insights/SKILL.md
  - almasumdev/awesome-mobile-agent-skills/.github/skills/quality/mobile-testing-strategy/SKILL.md
  - almasumdev/awesome-mobile-agent-skills/.github/skills/operations/crash-reporting-strategy/SKILL.md
---

# Mobile & Android Engineering (Play Store Ready)

Build, optimize, test, and harden Android applications (Kotlin / Jetpack Compose, plus cross-platform Android builds) so they meet Google Play technical, performance, and policy gates before release.

## When to Use

- Architecting or building Android / Jetpack Compose screens, navigation, and state
- Migrating to Android 15+ (SDK 35+) **edge-to-edge** and fixing IME/system bar inset overlaps
- Optimizing **R8** shrinking/minification, keep rules, app size, and **Baseline Profiles**
- Auditing **ANR** risks, **Jetpack Compose** recomposition/jank, or **Android Vitals** thresholds
- Setting up the **mobile testing pyramid** (unit, Robolectric, Compose/Espresso UI, screenshot, on-device E2E)
- Configuring **Crashlytics / Sentry** symbolication, debug symbol uploads, and crash/ANR SLOs

## Core Workflow

### 1. Adaptive UI & Edge-to-Edge (SDK 35+)
- **Enable Edge-to-Edge:** Target SDK 35+ and call `enableEdgeToEdge()` before `setContent` in every `Activity.onCreate`. Set `android:windowSoftInputMode="adjustResize"` in `AndroidManifest.xml` for Activities with text inputs.
- **Apply Insets Once (Avoid Double Padding):**
  - Prefer `Scaffold { innerPadding -> ... }` and pass `innerPadding` to `LazyColumn(..., contentPadding = innerPadding)` with `Modifier.consumeWindowInsets(innerPadding)`.
  - Material 3 components (`TopAppBar`, `BottomAppBar`, `NavigationBar`, `NavigationRail`, `ModalBottomSheet`) handle insets automatically; do not wrap them in redundant padding.
  - For layouts outside `Scaffold`, use `Modifier.safeDrawingPadding()` or `Modifier.windowInsetsPadding(WindowInsets.safeDrawing)`.
- **Compose Performance & Stability:**
  - Never profile or benchmark debuggable builds—verify performance on **release builds with R8 enabled** and **Baseline Profiles** for cold start and key scrolling feeds.
  - Defer fast-changing state reads to Layout/Draw phases using lambda modifiers (`Modifier.offset { ... }`, `Modifier.graphicsLayer { ... }`).
  - Never perform backwards writes (modifying state after it was read in the same composition pass).
  - Under Strong Skipping Mode, do not blindly add `@Immutable`/`@Stable` or `ImmutableList` to large lazy-layout collection models (`O(N)` `.equals()` can cost more than `O(1)` reference equality `===`); prefer synchronous `derivedStateOf` (or `computedStateOf` on Compose 1.13+) over `produceState` + `snapshotFlow` for Compose state.

### 2. R8 Shrinking, App Size & Build Hygiene
- **Enable Full Mode:** Ensure `android.enableR8.fullMode=false` is removed from `gradle.properties` and R8 minification/shrinking is enabled on `release` builds.
- **Keep Rules Discipline:** Audit `proguard-rules.pro` for overly broad package-wide keep rules or rules that subsume library consumer keep rules; on AGP 9.3+, run `./gradlew :app:analyzeReleaseR8Config`.
- **16 KB Page Size & Native Libs:** Keep NDK/native dependencies updated for 16 KB page-size alignment on Android 15+.

### 3. ANR Prevention & Crash / Vitals SLOs
- **Android Vitals Thresholds:** Keep **ANR rate < 0.47%** (Play Console bad-behavior threshold), **crash-free sessions ≥ 99.8%**, and **crash-free users ≥ 99.5%**.
- **Static ANR Audit:** Trace every potentially blocking call (disk I/O, network, IPC, heavy locking) to prove its executing thread—never block the main thread; also flag off-main-thread mutations of attached `View`s (Sync Barrier Leak ANR risk).
- **Symbolication & Tagging (Every Release):**
  - Upload **ProGuard/R8 mapping** and **native `.so` debug symbols** (Android), `--split-debug-info` (Flutter), or **Hermes bundle + source maps** (React Native) in CI; fail the release if symbol upload fails.
  - Tag events with `app.version`, `app.build`, `env`, `releaseStage`, hashed `userId` (never PII), and active feature flags; attach 20–50 breadcrumbs without PII/tokens.

### 4. Mobile Testing Pyramid
Target roughly **70% unit / 20% integration / 7% UI / 3% on-device E2E**, keeping flake rate < 1%:
- **Unit (under 5 min):** Pure domain/ViewModel/reducer logic with JUnit4/5 + MockK (only when needed; prefer fakes) and injected clocks/`TestDispatcher` (no real network or `Thread.sleep`).
- **Integration:** Repository + fake network + real in-memory DB (verify caching, offline, retry, error mapping).
- **UI & Screenshot:** Compose `createComposeRule` / Espresso (with Robolectric for fast local runs) + Compose Preview Screenshot Testing / Roborazzi / Paparazzi / Dropshots for design-system components.
- **On-Device E2E (5–15 critical flows):** Sign-in, checkout/Play Billing, core submission via UIAutomator / Maestro / Flutter `integration_test` / Detox across a device matrix (latest flagship, mid-range, oldest supported API, tablet, low-RAM 2 GB device).

### 5. Play Policy Code-Level Alignment
Before handing off to `release-deployment` for store submission:
- Verify merged `AndroidManifest.xml` permissions match actual runtime features; drop unused `SMS`, `Call Log`, `MANAGE_EXTERNAL_STORAGE`, or `AccessibilityService` permissions.
- Use Android Photo Picker instead of broad photo/video storage permissions where possible, and declare `foregroundServiceType` for Android 14+.
- Audit every third-party SDK's network/data collection against the Play **Data Safety** declaration and provide working demo credentials + in-app/web account deletion.

## Rules & Checklists

- [ ] **SDK & Edge-to-Edge:** `targetSdk` meets current Play policy (35+); `enableEdgeToEdge()` + `adjustResize` + single-source insets applied.
- [ ] **Release & R8:** `release` build uses R8 full mode, Baseline Profiles, no overly broad keep rules, and uploads R8 mapping + native `.so` symbols.
- [ ] **Vitals & ANR:** Zero main-thread blocking I/O/locks; Crashlytics/Sentry symbolication + non-PII breadcrumbs verified; ANR < 0.47%, crash-free sessions ≥ 99.8%.
- [ ] **Testing:** Unit + integration + UI/screenshot tests pass with fakes/`TestDispatcher`; critical E2E flows verified on emulator/device matrix.
- [ ] **Policy Alignment:** Merged manifest permissions minimal & justified; SDKs audited against Data Safety; hand off to `performance-ops/release-deployment` for Play Console track & staged rollout.

## Anti-Patterns

- **Never profile or benchmark debug builds** or ship production without R8 minification and symbol uploads.
- **Never apply both `Scaffold` `innerPadding` and parent `safeDrawingPadding`** (causes double inset padding).
- **Never use `Thread.sleep` in tests** or block the main thread with synchronous disk/network/IPC calls.
- **Never request broad permissions (`MANAGE_EXTERNAL_STORAGE`, `READ_MEDIA_*`, `AccessibilityService`, background location)** when scoped storage, Photo Picker, or foreground APIs suffice.
