---
name: unified-deployment
description: "Plan, prepare, ship, land, verify, and roll back software releases across CI/CD pipelines, containers, cloud platforms, PR-to-production workflows, and Google Play Store submissions. Use when shipping a feature branch, merging and deploying PRs, configuring Docker/CI/CD/health checks, executing production releases, or submitting Android App Bundles."
sources:
  - gstack-main/gstack-main/ship/SKILL.md
  - gstack-main/gstack-main/ship/sections/preflight.md
  - gstack-main/gstack-main/ship/sections/verify-and-push.md
  - gstack-main/gstack-main/land-and-deploy/SKILL.md
  - gstack-main/gstack-main/land-and-deploy/sections/readiness-gate.md
  - gstack-main/gstack-main/land-and-deploy/sections/merge-and-deploy.md
  - gstack-main/gstack-main/land-and-deploy/sections/canary.md
  - ECC-main/ECC-main/skills/deployment-patterns/SKILL.md
  - .agents/skills/deployment-procedures/SKILL.md
  - .agents/skills/play-store-submission/SKILL.md
---

# Unified Deployment & Release Workflow

End-to-end release engineering from feature branch integration and CI/CD packaging to pre-merge gates, deployment monitoring, canary verification, rollback, and mobile store submission.

## When to Use

- Preparing a feature branch to ship (merge base, run tests/reviews, bump version/changelog, push, open PR)
- Merging an approved PR, monitoring automated/platform deployments, and verifying production health
- Designing or hardening CI/CD pipelines, multi-stage Dockerfiles, health checks, or rollout strategies (rolling, blue-green, canary)
- Executing safe production release procedures and emergency rollbacks
- Packaging and submitting Android apps (`.aab`) to Google Play Store

## Core Workflow

### 1. Prepare & Integrate (Branch → PR)
- **Feature-Branch Discipline:** Never ship directly from the base/default branch; detect platform/base branch and fetch/merge base before testing.
- **Verification Gate (Iron Law):** No completion claims without fresh verification evidence tied to current tree content. Run lint, typecheck, unit/integration/E2E tests, and production builds.
- **Code & Plan Review:** Check diff coverage, review staleness (content-first working-tree fingerprint vs. commit distance), PR body accuracy against commits, and documentation/changelog updates.
- **Release Prep & Push:** Bump version/changelog consistently (never invent versions if project has `NO_VERSION`), guard against leaked credentials on push, push cleanly without force-pushing, and create/update the PR.

### 2. Pre-Merge Readiness & Merge
- **Pre-Flight State:** Confirm clean checkout matching `PR_HEAD`, verify CI checks (`PASS`, never treat auth/network errors as "no checks") and `mergeable` status (stop on `CONFLICTING`).
- **Explicit Approval Gate:** Present a readiness summary (review freshness, test evidence, docs/version status, detected deploy trigger/URL) and obtain user approval before merging.
- **Atomic Merge & Post-Failure Readback:** Check merge queue/auto-merge state via GraphQL before merging; after any non-zero merge exit, query authoritative PR state before retrying or stopping. Never replay a merge after `MERGED`, and verify squash/rebase merges via `mergeCommit.oid` rather than `git merge-base --is-ancestor`.

### 3. Deploy Strategy & Execution
Choose the strategy matching risk and platform:
- **Rolling (default):** Gradual instance replacement; requires backward-compatible code/migrations since two versions run concurrently.
- **Blue-Green:** Two identical environments with atomic traffic cutover and instant switch-back rollback; best for zero-tolerance services.
- **Canary:** Progressive traffic shift (e.g., 5% → 50% → 100%) with active error/latency monitoring and feature flags.
- **CI/CD & Containers:** Run `lint → typecheck → tests → build image → staging → smoke tests → production`. Use multi-stage Dockerfiles with pinned base tags, non-root users, `.dockerignore`, layer-cached dependency installs, `HEALTHCHECK`, and Twelve-Factor startup-validated env vars.

### 4. Monitor & Canary Verification
- **Monitor Deploy:** Match the actual `DEPLOY_SHA` in GitHub Actions, platform CLIs (Fly.io, Render, Heroku), or auto-deploy records (Vercel, Netlify). HTTP 200 proves reachability, not which revision is live.
- **Canary Check:** Verify target URL by diff scope (smoke HTTP 200 for config/docs, console errors + navigation timing for backend, full console + perf + screenshot for frontend). Inspect `CONSOLE_ERRORS`, `responseStatus == 200`, `loadEventEnd < 10s`, and rendered body text.
- **Report Evidence-Based Verdict:** Only claim `DEPLOYED AND VERIFIED` when both matching deployment and production canary pass; keep staging and production evidence separate.

### 5. Rollback & Emergency Recovery
- **Trigger Immediately When:** Service is down, critical errors spike, or performance degrades >50%. Speed over perfection—rollback first, investigate after stability.
- **Git/Platform Rollback:** Require a clean worktree on base; inspect parent count (`git revert -m 1` for merge commits, `git revert` for confirmed squash, newest-first range for rebase—stop if unknown). Use platform undo (`kubectl rollout undo`, `vercel rollback`, `railway up --commit`, reversible DB rollback). Only mark `REVERTED` once rollback deploy + canary pass; otherwise `ROLLBACK PENDING`.

### 6. Mobile Track: Google Play Store Submission
- **Packaging & Signing:** Build `.aab` (`./gradlew bundleRelease`), enable Play App Signing, keep upload key in HSM/CI secrets (never in repo), and update `targetSdk` annually per Play policy (e.g., API 34+).
- **Compliance:** Audit Data Safety form per SDK/release, provide accessible in-app + web account deletion, declare runtime permissions and Android 14+ `foregroundServiceType`, and localize store listings/assets.
- **Rollout:** Advance through Internal (≤100 testers) → Closed (20+ testers for 14 days for new personal accounts) → Open testing; review automated Pre-Launch Report; roll out to production in stages (`5% → 10% → 20% → 50% → 100%` over ≥1 day/step) with Play Console Halt criteria and server-side kill switches.

## Rules & Checklists

### Production Readiness Checklist
- [ ] **Code & Tests:** Unit, integration, and E2E tests pass with fresh evidence; code reviewed; production build clean.
- [ ] **Security & Config:** No hardcoded secrets; env vars validated at startup (fail fast); dependencies scanned for CVEs; CORS, rate limits, TLS, and security headers (`CSP`, `HSTS`, `X-Frame-Options`) configured.
- [ ] **Health & Observability:** `/health` (and detailed dependency checks) plus K8s `livenessProbe`/`readinessProbe`/`startupProbe` configured; structured JSON logs without PII; metrics, alerts, and uptime checks active.
- [ ] **Data & Rollback:** Migrations are backward-compatible and tested on production-sized data; previous image/artifact tagged; rollback plan tested and monitoring window staffed (5m active, 15m stable, 1h confirm, next-day review).

### Play Store Pre-Submission Checklist
- [ ] `.aab` built, Play Signing enabled, `applicationId` matches Play Console, upload key secured.
- [ ] `targetSdk` compliant; runtime permissions, foreground service types, and sensitive permission declarations filed.
- [ ] Data Safety form matches current SDKs; account deletion URL/in-app flow live; privacy policy URL set.
- [ ] Tested on lower tracks, Pre-Launch Report clear, staged rollout + halt SLO configured.

## Anti-Patterns

- **Never infer deployment success from merge or HTTP 200 alone** without matching `DEPLOY_SHA`/release evidence.
- **Never force-push, bypass CI/branch protection, use `:latest` Docker tags, run containers as root, or commit secrets/upload keys.**
- **Never deploy without a backup/rollback plan, skip staging, batch multiple unrelated risky changes, or deploy on Friday and walk away.**
- **Never push an Android release straight to 100% production** or add SDKs without updating the Data Safety form.
- **Never fabricate passes or silently hide skipped checks/unknown states.**
