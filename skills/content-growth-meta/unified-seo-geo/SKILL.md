---
name: unified-seo-geo
description: "Audit, plan, and implement Search Engine Optimization (SEO) and Generative Engine Optimization (GEO) across technical crawlability, Core Web Vitals, E-E-A-T, on-page metadata, JSON-LD structured data, keyword mapping, and AI search citation readiness. Use when improving search rankings, AI engine citations, schema markup, sitemaps/robots, or auditing site pages."
sources:
  - ECC-main/ECC-main/skills/seo/SKILL.md
  - .agents/skills/seo-fundamentals/SKILL.md
  - .agents/skills/geo-fundamentals/SKILL.md
---

# Unified SEO & GEO (Search + Generative Engine Optimization)

Optimize websites for both traditional search rankings (**SEO**: technical correctness, Core Web Vitals, E-E-A-T, intent-matched content) and AI search engine citations (**GEO**: ChatGPT, Claude, Perplexity, Gemini).

## When to Use

- Auditing crawlability, indexability, canonicals, redirects, sitemaps, or `robots.txt` (including AI crawlers)
- Optimizing title tags, meta descriptions, headings, internal linking, or mapping keywords to URLs
- Implementing or validating JSON-LD structured data (`Article`, `Organization`, `Person`, `Product`, `Offer`, `BreadcrumbList`, `FAQPage`, `Review`)
- Improving E-E-A-T signals, Core Web Vitals, and AI citation readiness (GEO)

## Core Workflow

1. **Fix Technical Blockers First (Crawlability, Indexability, Speed)**
   - Ensure `robots.txt` permits public pages and intentionally configures AI crawlers (`GPTBot`, `Claude-Web`, `PerplexityBot`, `Googlebot` — allow for citations, or block selectively).
   - Verify no important page is unintentionally `noindex`, HTTPS is enforced, URLs are clean and mobile-first, click depth is shallow, redirect chains are `<= 2` hops, canonicals are self-consistent, XML sitemaps match public surfaces, and `hreflang` is valid for multilingual pages.
   - Meet Core Web Vitals: **LCP `< 2.5s`**, **INP `< 200ms`**, **CLS `< 0.1`** (preload hero assets, minimize render-blocking scripts, reserve layout space, trim heavy JS).

2. **Map Search Intent & On-Page Elements**
   - Define search intent, gather variants, map **one primary keyword/theme per URL** to prevent cannibalization.
   - Craft human-readable metadata:
     - **Title tag:** ~50–60 chars, primary topic near front (`Primary Topic - Specific Modifier | Brand`).
     - **Meta description:** ~120–160 chars (`Action + topic + value proposition + supporting detail`).
     - **Headings & Media:** Exactly one `H1` per page with main topic, logical `H2`–`H6` hierarchy (never skip levels for styling), descriptive non-stuffed image `alt` text.
   - Build internal links from strong pages to priority pages using descriptive anchor text.

3. **Strengthen E-E-A-T & GEO Citation Signals**
   - **E-E-A-T:** Demonstrate Experience (first-hand examples), Expertise (named author credentials), Authoritativeness (quality backlinks, entity signals like Knowledge Panel/consistent web profiles), and Trustworthiness (HTTPS, transparent attribution, factual accuracy).
   - **GEO Optimization (RAG retrieval favors semantic relevance ~40%, keyword match ~20%, authority ~15%, source diversity ~15%, freshness ~10%):**
     - Lead with question-based titles and a TL;DR summary.
     - Include citable, extractable structures: original statistics with named sources, attributed expert quotes (name + title), clear definitions, step-by-step guides, comparison tables, and 3–5 Q&A FAQs.
     - Display visible `"Last updated"` timestamps and author credentials.

4. **Implement Validated Structured Data (JSON-LD)**
   - Match schema strictly to visible page content: `Organization` (homepage), `Article`/`BlogPosting` (with dates) + `Person` (author), `Product` + `Offer` + `Review` (commerce), `BreadcrumbList` (interior navigation), `FAQPage` (only when real Q&A exists).

5. **Audit & Measure**
   - Read actual pages/routes before recommending fixes; tie each finding to a concrete file/URL with severity, issue, and specific fix.
   - Track SEO via Search Console, PageSpeed Insights, Analytics, and backlink tools; track GEO via AI citation checks (`"According to [Brand]"`), competitor citation share, and AI-referred UTM traffic (or `scripts/geo_checker.py`).

## Rules & Checklists

### Prioritized Ranking & Retrieval Guardrails
1. Quality, original, intent-matched content (human-edited/expert-reviewed if AI-assisted) > backlinks/authority > Core Web Vitals > mobile optimization > technical fundamentals.
2. One clear primary intent per URL; eliminate duplicate competing URLs with canonicals or consolidation.

### Pre-Publish SEO + GEO Checklist
- [ ] Technical: Crawl allowed (including intended AI bots), valid canonical, clean URL, in sitemap, LCP `< 2.5s` / INP `< 200ms` / CLS `< 0.1`
- [ ] On-Page: Unique 50–60 char title, honest 120–160 char meta description, single `H1`, logical `H2`–`H3` hierarchy, descriptive alt text & internal links
- [ ] GEO & E-E-A-T: TL;DR summary, clear definitions/tables/FAQs, named sources & stats, author with credentials, `"Last updated"` date
- [ ] Schema: JSON-LD matches rendered content (`Article`, `Person`, `Organization`, `BreadcrumbList`, `FAQPage`, `Product`)

## Anti-Patterns

- **Keyword stuffing** or writing for bots instead of users.
- **Recommending generic "improve SEO" changes** without reading the actual page or tying fixes to specific URLs/files.
- **Adding schema markup (e.g., `FAQPage`, `Review`) for content not present on the page.**
- **Publishing raw AI drafts, thin near-duplicate pages, vague attributions, or undated pages without author credentials.**
- **Allowing keyword cannibalization** (multiple URLs targeting the same primary intent without canonicalization or differentiation).
