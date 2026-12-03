---
name: unified-frontend-design
description: Unified guidance for distinctive frontend visual design, product-specific design direction, design-system generation and 10-dimension auditing, WCAG 2.2 Level AA accessibility across Web/iOS/Android, and shadcn/ui + Tailwind CSS styling.
sources:
  - skills-main/skills-main/skills/frontend-design/SKILL.md
  - ECC-main/ECC-main/skills/frontend-design-direction/SKILL.md
  - ECC-main/ECC-main/skills/accessibility/SKILL.md
  - ECC-main/ECC-main/skills/design-system/SKILL.md
  - .claude/skills/ui-styling/SKILL.md
---

# Unified Frontend Design

Distinctive visual craft, product-grounded design direction, systematic tokens, WCAG 2.2 AA accessibility, and utility-first implementation with shadcn/ui and Tailwind CSS.

> **Companion Skills:** Full UI/UX doctrine (20 category skills) and the combined pre-ship verification gate (`uiux-ship-gate`) live in `skills/ui-ux/`.

## When to Use

- Building or reshaping a web page, app, dashboard, component, or visual tool that needs intentional aesthetic direction and visual hierarchy.
- Generating a design token system (`DESIGN.md`, `design-tokens.json`, CSS custom properties, `design-preview.html`) or auditing an existing UI for consistency and AI-slop patterns.
- Implementing or auditing WCAG 2.2 Level AA accessibility across Web (HTML5/ARIA), iOS (SwiftUI), and Android (Compose).
- Building accessible React interfaces with `shadcn/ui` (Radix UI primitives) and Tailwind CSS (`@theme`, responsive breakpoints, dark mode).

## Core Workflow

1. **Ground Direction & Content-State Contract**
   - Identify the product surface, audience, subject matter, primary user job/action, target viewports, explicit tone (e.g., dense/utilitarian for SaaS ops tools vs. expressive for editorial/launch pages), and one memorable focal detail.
   - Define trigger, visible feedback, and safe next action for every applicable content state: **Loading**, **Empty**, **Error**, **Partial**, **Success**, **Permission** (record a reason if N/A; missing test access is untested, not N/A).
   - Build the real usable workflow as the first screen unless marketing copy is explicitly requested.

2. **Two-Pass Plan & Design Token Extraction**
   - **Pass 1 (Draft):** Define 4–6 named hex palette values (multi-dimensional, avoiding one-hue dominance), 1–2 clearly distinct typefaces with intentional scale/line length (`<80` chars; extra line-height for serif body), layout concept + alignment, and guiding principles. When working in an existing codebase, scan CSS/Tailwind/styled-components to extract colors, typography, spacing, border-radius, shadows, and breakpoints into `design-tokens.json` + CSS custom properties + `DESIGN.md` + `design-preview.html`.
   - **Pass 2 (Critique):** Check the plan against the brief; replace any choice that reads like a generic default before writing code.

3. **Implement with Semantic Primitives, Tokens & Clear Copy**
   - Reuse existing project components, tokens, and icon libraries before introducing new systems.
   - For React + Tailwind stacks, compose `shadcn/ui` primitives (`npx shadcn@latest init`, `npx shadcn@latest add ...`) with utility-first Tailwind (`@import "tailwindcss";`, `@theme` custom tokens, mobile-first `sm`/`md`/`lg`/`xl`/`2xl` + container queries, complete `dark:` variants). Extract components only for true repetition.
   - Map controls to semantic native HTML (`<button>`, `<a>`, `<nav>`, `<main>`, `<label>`) before custom ARIA; map cross-platform semantics for iOS (`accessibilityLabel`, `accessibilityHint`, `accessibilityAddTraits`) and Android Compose (`contentDescription`, `Modifier.semantics`).
   - Write UI copy in plain, end-user language using active voice, sentence case, and consistent action verbs across flow steps (e.g., button `"Publish"` -> toast `"Published"`). Errors explain what happened and how to fix it without apologizing.

4. **Audit & Rendered Finish Gate**
   - Audit existing or newly built UI across 10 dimensions (0–10 each, with `file:line` fixes): Color consistency, Typography hierarchy (`h1 > h2 > h3 > body > caption`), Spacing rhythm (e.g., `4px`/`8px`/`16px`), Component consistency, Responsive behavior, Dark mode completeness, Animation purposefulness, Accessibility, Information density, and Polish.
   - Inspect rendered output at every target viewport (keyboard navigation, visible focus, contrast, reduced motion, touch targets, long-label wrapping, all content states). Keep screenshot/browser artifacts locally; if using the local evidence gate, validate the JSON report with `node <installed-skill>/scripts/check-evidence.js <local-report.json>`.
   - Run `skills/ui-ux/uiux-ship-gate/SKILL.md` before final sign-off.

## Rules & Checklists

### Accessibility (WCAG 2.2 Level AA / POUR)
- [ ] **Contrast:** >= 4.5:1 for normal text; >= 3:1 for large text and UI components.
- [ ] **Target Size:** >= 24x24 CSS px on Web (SC 2.5.8); >= 44x44pt on native mobile.
- [ ] **Keyboard & Focus:** Every interactive element is keyboard reachable with a visible, high-contrast focus indicator (SC 2.4.11); modals trap focus while open and release cleanly on `Escape` or explicit close (SC 2.1.2); menus/dropdowns restore focus to their trigger.
- [ ] **Reflow & Input:** Content reflows up to 400% zoom without loss of function; single-pointer alternatives exist for drag interactions; forms use descriptive error messages with correction suggestions (SC 3.3.3) and avoid redundant entry (SC 3.3.7).
- [ ] **Dynamic Updates & Labels:** Icon-only buttons have accessible text labels; live updates use `aria-live="polite"` (Web), low-priority `AccessibilityNotification.Announcement` (iOS 17+), or `LiveRegionMode.Polite` (Compose).

### Visual Craft & Styling Discipline
- [ ] **Restraint:** Spend boldness in one place; keep surrounding surfaces quiet and cut purely decorative chrome.
- [ ] **Structural Honesty:** Borders, dividers, and numbered markers (`01 / 02 / 03`) encode real information (e.g., actual sequences), never filler.
- [ ] **Layout Stability:** Grids, aspect ratios, `min`/`max` sizes, and toolbars do not shift on hover or long labels; CSS specificity stays clean (no cancelling selectors like `.section` vs `.cta`), and Tailwind class names are static (no dynamic string concatenation that breaks purging).
- [ ] **Motion:** Respect `prefers-reduced-motion`; prefer one orchestrated reveal or state-clarifying response over scattered scroll animations.

## Anti-Patterns

- **AI-Slop Visual Tells:** Defaulting to warm cream (`#F4F1EA`) + warm clay (`#D97757`), near-black + single acid-green/vermilion accent, purple-to-blue gradients, gratuitous glassmorphism/blobs, identical rounded SaaS cards with uniform `rgba(0,0,0,.1)` shadows, cards nested inside cards, or fade-and-slide-up entrances on every section.
- **Template Typography Tells:** Tracked ALL-CAPS eyebrow labels above every heading, `A · B · C` middot meta strings, spaced em-dash `WORD — fragment` labels, `→` appended to links/buttons, or single-word italic/color headline accents.
- **Accessibility Violations:** `<div>`/`<span>` click handlers without role and keyboard support ("div-buttons"), color-only status or error indicators, uncontained modal focus, and redundant alt text (`"Image of..."`).
- **Product & Copy Mistakes:** Hiding the core tool behind generic marketing sections, explaining the UI inside the UI instead of letting controls speak, vague/apologetic error copy, or omitting Loading/Empty/Error/Partial states.
