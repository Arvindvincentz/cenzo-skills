---
name: unified-documentation
description: "Co-author structured technical documents (PRDs, RFCs, specs, decision docs), look up live library/framework docs via Context7 MCP, and apply standard templates for READMEs, APIs, JSDoc, changelogs, ADRs, and AI-friendly docs (llms.txt). Use when drafting specs, writing project documentation, or answering framework/API setup questions."
sources:
  - skills-main/skills-main/skills/doc-coauthoring/SKILL.md
  - ECC-main/ECC-main/skills/documentation-lookup/SKILL.md
  - .agents/skills/documentation-templates/SKILL.md
---

# Unified Documentation & Authoring

Combines three complementary documentation capabilities: structured **collaborative doc authoring**, **live library/API lookup** (via Context7 MCP), and **standard project templates**.

## When to Use

- Writing or co-authoring substantial docs: PRDs, technical specs, RFCs, design docs, or decision docs
- Creating or updating project docs: `README.md`, API endpoint references, code docstrings, `CHANGELOG.md`, ADRs, or `llms.txt`
- Answering library, framework, or API setup/usage questions where training data may be stale

## Core Workflow

### Workflow A: Live Library & API Documentation Lookup (Context7 MCP)
Use whenever accuracy depends on current library/framework behavior:
1. **Resolve Library ID:** Call `resolve-library-id` with `libraryName` and the user's full `query` to obtain a Context7 ID (`/org/project` or `/org/project/version`).
2. **Select Best Match:** Prefer exact name match, high benchmark score, High/Medium source reputation, official packages over forks, and version-specific IDs when a version is specified.
3. **Query Docs:** Call `query-docs` with the selected `libraryId` and a specific query (max 3 calls per question; if still unclear, state uncertainty rather than guessing).
4. **Apply & Cite:** Answer using fetched snippets, include minimal working examples, and cite the library version when relevant.

### Workflow B: Collaborative Doc Authoring (3 Stages)
Offer this structured flow for substantial docs (or work freeform if declined):
1. **Stage 1 — Context Gathering:**
   - Capture meta-context: document type, primary audience, desired impact, template/format, and constraints.
   - Invite an unstructured info dump (background, alternatives rejected, architecture, team/timeline context, linked docs/channels via available integrations). If editing an existing doc with images lacking alt-text, offer to generate descriptive alt-text.
   - Ask 5–10 numbered clarifying questions (accepting shorthand) until edge cases and trade-offs are clear.
2. **Stage 2 — Refinement & Structure:**
   - Agree on 3–5+ sections; create a scaffold with placeholders (`[To be written]`). Start with the section holding the most unknowns (core proposal/approach); save summaries for last.
   - For each section, loop: (1) 5–10 clarifying questions → (2) brainstorm 5–20 numbered options → (3) user curates keep/remove/combine → (4) gap check → (5) draft in place with surgical edits (`str_replace`, never reprinting the whole doc) → (6) refine iteratively (after 3 minor rounds, check what can be cut).
   - At ~80%+ completion, re-read the whole doc for flow, contradictions, redundancy, and filler.
3. **Stage 3 — Reader Testing:**
   - Predict 5–10 realistic reader questions.
   - Test with a fresh subagent (no conversation context) or guide the user to test in a fresh session—checking answers, ambiguities, unstated assumptions, and contradictions.
   - Fix surfaced gaps before final human read-through (factual links, technical accuracy, appendices for depth).

### Workflow C: Standard Templates & Structure
Apply the matching template when authoring repo/product documentation:
- **README (priority order):** Title + one-liner → Quick Start (<5 min) → Features → Configuration table → Documentation links → Contributing → License.
- **API Endpoint:** Method + route, short description, Parameters table (`Name | Type | Required | Description`), Response status codes, and Request/Response example.
- **Code Comments (JSDoc/TSDoc):** Document *why* (business logic, non-obvious behavior, complex algorithms, `@param`/`@returns`/`@throws`/`@example`), not *what* is obvious.
- **Changelog:** Follow Keep a Changelog (`[Unreleased]` and dated `[X.Y.Z]` with `Added`, `Changed`, `Fixed`).
- **ADR:** `# ADR-NNN: Title` → `Status` → `Context` → `Decision` → `Consequences`.
- **AI-Friendly Docs:** `llms.txt` (`# Project Name`, `> Objective`, `## Core Files`, `## Key Concepts`); MCP/RAG-ready docs with clean H1–H3 hierarchy, JSON/YAML examples, Mermaid diagrams, and self-contained sections.

## Rules & Checklists

- **Security:** Redact API keys, passwords, tokens, and secrets from all Context7 queries.
- **Freshness:** Verify current library APIs via `resolve-library-id` + `query-docs` before writing integration code; never guess past the 3-call lookup budget.
- **Quality Principles:** Make docs **scannable** (headers, lists, tables), **examples-first**, **progressive in detail** (simple → complex), and **up to date**.
- **Surgical Editing:** When iterating on a doc, edit targeted sections in place rather than regenerating entire documents or cluttering artifacts with brainstorming lists.
- **Reader-Tested Exit Criteria:** Verify a fresh reader with zero prior context can answer core questions without ambiguity or missing assumptions.

## Anti-Patterns

- **Relying on stale training data** for fast-moving framework APIs when Context7 MCP is available.
- **Sending secrets or tokens** inside documentation lookup queries.
- **Writing walls of unvalidated prose** without upfront context gathering, reader testing, or scannable structure.
- **Commenting the obvious** (every line or implementation details instead of business intent and API contracts).
- **Generic filler/"slop"** that fails to carry weight or contradicts earlier sections.
