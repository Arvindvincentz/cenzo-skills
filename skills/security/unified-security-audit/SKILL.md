---
name: unified-security-audit
description: Full-spectrum security auditing and hardening covering application code review, OWASP Top 10:2025 web perimeter checks, vulnerability prioritization, AI agent runtime/config hardening, and MITRE ATT&CK red-team threat modeling.
sources:
  - ECC-main/ECC-main/skills/security-review/SKILL.md
  - ECC-main/ECC-main/skills/security-scan/SKILL.md
  - ECC-main/ECC-main/skills/agent-security-hardening/SKILL.md
  - ECC-main/ECC-main/skills/web-perimeter-owasp-2025-audit/SKILL.md
  - C:/Users/mrleo/.agents/skills/vulnerability-scanner/SKILL.md
  - C:/Users/mrleo/.agents/skills/red-team-tactics/SKILL.md
---

# Unified Security Audit & Hardening

## When to Use

- Reviewing application code handling authentication, authorization, user input, file uploads, database queries, secrets, payments/blockchain transactions, or API endpoints.
- Auditing `.claude/` agent configurations (`CLAUDE.md`, `settings.json`, `mcp.json`, `hooks/`, `agents/*.md`) or hardening AI agent runtimes, tool gateways, and workspaces.
- Running non-destructive web perimeter audits (headers, CDN cache poisoning, exposed artifacts, supply chain, crawler policies) mapped to OWASP Top 10:2025.
- Performing threat modeling, attack-surface mapping, vulnerability risk prioritization, or scoped adversary simulation reporting.

## Core Workflow

### 1. Threat Modeling & Attack Surface Mapping

1. **Map assets & boundaries:** Answer four questions before scanning—what are we protecting (assets), who attacks (threat actors), how (vectors), and business impact. Map entry points (APIs, forms, uploads, agent tools), data flows, and trust boundaries (`source -> parser -> validator -> side effect`).
2. **Apply core principles:** Assume Breach, Zero Trust, Defense in Depth, Least Privilege, and **Fail Closed/Secure** (OWASP A10:2025 Exceptional Conditions—deny access on auth errors, reject malformed input, bound retries/timeouts).
3. **Prioritize risk (`Likelihood × Impact`):** Flag actively exploited issues (`EPSS > 0.5`) as `CRITICAL`; combine `CVSS` (`>= 9.0` High, `7.0–8.9` asset-dependent) with exposure and business value. Report every finding with: **What, Where, Why (root cause), Impact, and How to fix**.

### 2. Application Code Security Review

Verify code and add automated security tests (`401` unauthenticated, `403` unauthorized role, `400` invalid input, `429` rate limited) across:
- **Secrets & Dependencies:** No hardcoded keys/passwords; validate required env vars at startup; `.env*` gitignored; commit lockfiles and run `npm audit` / `npm ci`.
- **Input & Uploads:** Whitelist schema validation (e.g., Zod); enforce file upload max size, MIME type, and extension allowlists.
- **Injection & XSS:** Strictly parameterized SQL/ORM queries (zero string concatenation); sanitize user HTML (`DOMPurify` with minimal `ALLOWED_TAGS`/`ALLOWED_ATTR`); enforce strict CSP (`default-src 'self'`, `object-src 'none'`, `frame-ancestors 'none'`, `base-uri 'self'`) avoiding `'unsafe-inline'` and `'unsafe-eval'`.
- **Auth, Authz & CSRF:** Store session/JWT tokens in `HttpOnly; Secure; SameSite=Strict` cookies (never `localStorage`); verify role/ownership server-side before sensitive ops; enable Row Level Security (RLS); enforce CSRF tokens on state-changing routes.
- **Rate Limiting & Error/Log Hygiene:** Apply IP + user rate limits (stricter on expensive endpoints); redact credentials/PII before logging; return generic user error messages without stack traces.
- **Transactions (Web3/Solana):** Verify wallet signatures, recipient, amount bounds, and balances; reject blind signing.

### 3. Agent Config Scan & Runtime Hardening

1. **Audit `.claude/` configs (`ecc-agentshield`):** Run `npx ecc-agentshield scan [--min-severity medium] [--format json|markdown|html] [--fix]` (or `init` for secure defaults). Fix Critical/High findings immediately: hardcoded secrets, `Bash(*)` wildcards, missing deny lists, `${file}` command injection in hooks, shell-running or `npx -y` MCP servers, auto-run prompt-injection directives in `CLAUDE.md`, and silent error suppression (`2>/dev/null`, `|| true`).
2. **Harden agent action boundaries:** Treat model output, retrieved docs, memory, tool output, and cross-agent messages as **untrusted data**. Default integrations to read-only; enforce deterministic validation in code at the action boundary (prompt rules are advisory only); require authenticated operation + resource authorization + confirmation/scoped pre-approval before irreversible actions.
3. **Validate inputs, URLs & paths:**
   - *Identifiers & CLI:* Allowlist regex with hard max 64 chars; pass CLI args via `argv` API after `--`.
   - *URLs & SSRF:* Allowlist schemes, require host, reject embedded credentials, block private-network IPs, pin/verify connected peer IP on every hop (prevent DNS rebinding), enforce HTTPS + cert verification for credentials, and strip credentials on cross-origin redirects.
   - *Filesystem containment:* Reject absolute paths, `..`, Windows-unsafe names (`CON`, `NUL`, `COM1`, `LPT1`), trailing `.`/` `, and `:`/ADS; `resolve()` and check `is_relative_to()`; guard against symlink races via trusted directory handles and exclusive creation.
   - *Temp data & tool output:* Use `0o600` files / `0o700` dirs in user-private runtime paths with atomic names and `finally` cleanup; bound tool output bytes, strip control chars, and return typed failures without echoing secrets. Verify through **real entry-point tests**, not mocks alone.

### 4. Web Perimeter Audit (OWASP Top 10:2025 Surface Leads)

Run local, non-destructive `curl` checks (`--connect-timeout 3 --max-time 5`) inside a private `mktemp -d` with `trap` cleanup (share domains externally only on explicit opt-in):
1. **Exposed Artifacts & CORS (A01/A02):** Verify `/.git/HEAD`, `/.git/config`, `/docker-compose.yml`, and dotenv paths return `404`/`403` (`403` on `/.git/` alone is insufficient—check direct object paths, report boolean signal only). Test `Origin: https://evil-probe.invalid` for reflected `Access-Control-Allow-Origin` + `Access-Control-Allow-Credentials: true`.
2. **Unkeyed Cache Poisoning (Safety Contract):** Never probe shared production cache keys blindly. First prove query-key isolation using two validated 16-char hex cache-busters (`CB_A` reaches `HIT` within `<= 3` requests; `CB_B` returns `MISS`). If unproven, abort live probe and test against an isolated staging fixture. Probe `X-Forwarded-Host` / `X-Forwarded-Scheme` on a fresh key and escalate to `HIGH` only when a clean follow-up GET replays the poisoned response from cache.
3. **Supply Chain & Integrity (A03/A08):** Ensure lockfiles (`/package.json`, `/package-lock.json`, `/pnpm-lock.yaml`, `/yarn.lock`), `/.npmrc`, `/.yarnrc.yml`, and `.js.map` source maps are blocked; require SRI (`integrity="sha384-..."`, `crossorigin="anonymous"`) on external scripts.
4. **Transport, CSP & Cookies (A04/A05/A07):** Verify `301`/`308` HTTP→HTTPS redirect, HSTS (`max-age=31536000`; enable `includeSubDomains` only after verifying all subdomains support HTTPS; keep `preload` an explicit decision), strict CSP (flag `'unsafe-eval'` independently since nonces/hashes do not disable `eval()`), and `Set-Cookie` (`HttpOnly`, `Secure`, `SameSite`, bounded `Max-Age`).
5. **Crawler Boundaries & Errors (A06/A09/A10):** Check `robots.txt` AI rules, `/llms.txt`, `/.well-known/agent.json`, and verify bots via FCrDNS / official IP CIDRs / RFC 9421 Web Bot Auth (never `User-Agent` alone). Probe a random 404 route to ensure no stack trace leaks and check RFC 9116 `/.well-known/security.txt`.
6. **Scope Disclosure:** Explicitly report application-layer **A01 (BOLA/IDOR), A07 (MFA/session lifecycle), A05/A06 (injection/logic), and A09 (internal logging/SIEM)** as **unverified by perimeter probing** unless separately tested.

### 5. Scoped Red-Team Threat Simulation & Reporting

- Map adversary exercises to MITRE ATT&CK phases (Recon → Initial Access → Execution → Persistence → Priv-Esc → Defense Evasion → Credential Access → Discovery → Lateral Movement → Collection → C2 → Exfiltration → Impact), weighing passive vs. active recon detection trade-offs.
- Stay strictly within authorized scope, minimize operational impact, stop at proof-of-concept, and report active real-world threats immediately. Document the full attack chain and specific **detection gaps** (expected alert, why detection failed, and concrete remediation).

## Rules & Checklists

- [ ] **Fail-closed everywhere:** Auth errors, malformed inputs, unproven cache isolation, and unverified agent boundaries must deny/abort safely.
- [ ] **No secret leaks:** Never print env secrets, cookie values, token contents, or `.npmrc`/dotenv contents in logs, tool outputs, or audit reports.
- [ ] **Pre-deployment gate:** Secrets in env, schema validation, parameterized SQL, sanitized HTML + CSP, CSRF + `HttpOnly`/`Secure`/`SameSite` cookies, server-side authz/RLS, rate limits, HTTPS + security headers, clean `npm audit`, locked dependencies.
- [ ] **Agent verification gate:** Real entry-point tests prove untrusted instructions cannot trigger writes, unauthorized irreversible actions leave no side effects, cross-tenant IDs and path/symlink escapes fail, and forced errors leave no secret temp files/logs.

## Anti-Patterns

- **Prompt-only security controls** or mock-only tests for agent permissions, symlinks, subprocess isolation, or network egress.
- **Unisolated cache-poisoning probes** against live production or reporting `403` on `/.git/` without testing `/.git/HEAD`.
- **Treating `nonces`/`hashes` in CSP as neutralizing `'unsafe-eval'`**, or trusting crawler `User-Agent` headers without FCrDNS/IP/cryptographic verification.
- **Claiming full OWASP Top 10 compliance** from perimeter header scans alone, or alerting on raw CVEs without exploitability/asset context.
- **Destroying production data**, causing unscoped DoS, or retaining sensitive data during red-team exercises.
