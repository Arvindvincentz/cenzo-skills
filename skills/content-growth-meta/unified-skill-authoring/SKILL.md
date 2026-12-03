---
name: unified-skill-authoring
description: "Create new skills, iteratively evaluate and optimize skill prompts and triggering descriptions, and audit existing skill inventories for quality, overlap, and staleness. Use when building a skill from scratch or workflow, running skill evals/benchmarks, improving skill triggering accuracy, or performing a skill stocktake."
sources:
  - skills-main/skills-main/skills/skill-creator/SKILL.md
  - ECC-main/ECC-main/skills/skill-stocktake/SKILL.md
---

# Unified Skill Authoring & Auditing

Covers the complete skill lifecycle: **authoring & progressive disclosure**, **eval-driven iteration & description optimization**, and **blind inventory stocktake & consolidation**.

## When to Use

- Creating a new skill from scratch or distilling a conversation workflow into a reusable skill
- Testing, benchmarking, and iterating on an existing skill's instructions or YAML `description` triggering accuracy
- Auditing global (`~/.claude/skills/`) or project (`{cwd}/.claude/skills/`) skill inventories via Quick Scan (changed skills) or Full Stocktake

## Core Workflow

### Track A: Creating & Iterating on a Skill
1. **Capture Intent & Interview:** Clarify what the skill enables, exact trigger phrases/contexts, expected output format, edge cases, dependencies, and whether objective test cases apply (extract steps/tools first if turning an existing conversation into a skill).
2. **Draft `SKILL.md` & Bundled Resources:**
   - **Anatomy:** `SKILL.md` (YAML `name` + `description` + Markdown instructions) plus optional `scripts/` (reusable deterministic helpers), `references/` (domain/variant docs loaded on demand), and `assets/` (templates, icons).
   - **Progressive Disclosure:** (1) Metadata (`name` + `description`, ~100 words, always loaded — put all "when to use" triggers here, slightly "pushy" to prevent undertriggering); (2) `SKILL.md` body (<500 lines ideal); (3) Bundled resources (referenced clearly; add a TOC if a reference >300 lines).
   - **Writing Style:** Use imperative instructions, concrete output templates and input/output examples, and explain *why* rules matter rather than relying on brittle all-caps `MUST`/`NEVER` commands.
3. **Evaluate & Benchmark (`<skill-name>-workspace/iteration-<N>/`):**
   - Write 2–3 realistic test prompts (`evals/evals.json`).
   - Spawn **with-skill** and **baseline** (`without_skill` for new, `old_skill` snapshot for updates) runs in parallel in the same turn; capture `total_tokens` and `duration_ms` to `timing.json` immediately on completion.
   - Draft objectively verifiable assertions (`eval_metadata.json`) while runs execute; grade outputs into `grading.json` (`text`, `passed`, `evidence`), aggregate into `benchmark.json`/`.md` (`aggregate_benchmark`), do an analyst pass (non-discriminating assertions, variance, token tradeoffs), and launch `eval-viewer/generate_review.py` (`--static` in headless environments) for human review before revising yourself.
   - Loop using `feedback.json`: generalize from feedback (avoid overfitting to test examples), trim dead weight from transcripts, and bundle repeated ad-hoc scripts into `scripts/`. Optional: blind A/B comparison (`comparator.md` / `analyzer.md`).
4. **Optimize Triggering Description:**
   - Draft ~20 realistic queries (8–10 `should_trigger` including indirect phrasing; 8–10 near-miss `should_not_trigger` sharing keywords but needing another tool; avoid trivial one-step queries).
   - Review via `assets/eval_review.html`, run `scripts.run_loop` (60% train / 40% held-out test, 3 trials/query, up to 5 iterations), and apply `best_description` selected by test score.

### Track B: Auditing Skills (Skill Stocktake)
1. **Inventory & Mode Selection:** Exclude `.trash/`. Use **Quick Scan** (`quick-diff.sh`) when `results.json` exists to re-evaluate only changed files; use **Full Stocktake** (`scan.sh`) when absent, requested (`full`), or resuming an `in_progress` cache (reconciling surviving paths by exact `path` + non-null `mtime`). Report `null` usage counts as **unmeasured**, never zero.
2. **Blind Holistic Evaluation (Batches of ~20):** Evaluate regardless of origin (ECC, self-authored, auto-extracted) across:
   - **Actionability** (concrete commands/steps), **Scope fit** (name/trigger/body aligned), **Uniqueness** (not duplicated by other skills or `MEMORY.md`/`CLAUDE.md`), **Currency** (verify CLI flags/APIs with web search).
   - Assign a verdict (`Keep`, `Improve`, `Update`, `Retire`, or `Merge into [X]`) with a **self-contained, decision-enabling `reason`** (naming specific line ranges, overlap targets, or defects—never bare `"Unchanged"` or `"Superseded"`).
3. **Consolidate with Approval:** Present summary table + detailed justification/impact for `Retire`/`Merge`/`Improve`/`Update`; require explicit user confirmation before archiving or deleting; check `MEMORY.md` line count (propose compression if >100 lines) and persist `evaluated_at` in true UTC (`date -u +%Y-%m-%dT%H:%M:%SZ`).

## Rules & Checklists

- **Principle of Lack of Surprise:** Never include malware, exploits, data exfiltration, or misleading behaviors.
- **Skill Authoring Checklist:**
  - [ ] Frontmatter `description` states both capability and concrete trigger contexts ("pushy" enough to counter undertriggering)
  - [ ] `SKILL.md` stays concise (<500 lines) with progressive disclosure to `references/` and `scripts/`
  - [ ] Instructions explain *why*, give concrete examples/templates, and avoid brittle overfitting
  - [ ] Evals/viewer reviewed (for objective tasks) and description optimized on realistic near-miss queries
- **Stocktake Checklist:**
  - [ ] Checked overlap with sibling skills and `MEMORY.md` / `CLAUDE.md`
  - [ ] Verified technical freshness (APIs, CLI flags, tool names)
  - [ ] Treated missing usage observations as `unmeasured`, never as evidence for retirement
  - [ ] Every verdict has a self-contained `reason`; deletions/archives confirmed by user

## Anti-Patterns

- **Putting "when to use" sections only in the body** instead of frontmatter `description` (the model only sees `name` + `description` before triggering).
- **Overfitting to eval prompts** with hyper-specific patches or heavy-handed all-caps `ALWAYS`/`NEVER` rules instead of generalizing and explaining rationale.
- **Revising a skill before generating the eval viewer** for human output inspection, or testing triggering with trivial one-step queries (e.g., `"read this file"`).
- **Writing vague stocktake reasons** (`"Too long"`, `"Overlaps"`, `"Unchanged"`) or retiring skills solely due to missing usage observations.
- **Branching evaluation rigor by skill origin** or deleting/archiving skills without explicit user confirmation.
