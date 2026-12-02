---
name: grill-me
description: Conduct a focused, high-leverage design and requirements interview to resolve ambiguity, edge cases, UX decisions, and trade-offs before planning or coding. Use when the user invokes /grill-me or wants to stress-test an idea or spec through targeted questioning.
---

# Interactive Design Interview (`grill-me`)

Pressure-test the user's idea and close every ambiguity before writing code or locking a spec.

## Rules
1. **Read the repo first.** Never ask the user about codebase facts you can check directly (stack, existing routes, models, config).
2. **Ask in tight batches (2–4 questions max per turn).** Prefer concrete options with a recommended default over open-ended essays.
3. **Probe what actually breaks implementations:**
   - **Scope & Non-Goals:** What is explicitly excluded from v1?
   - **UX / Behavior:** Entrypoints, empty/loading/error states, destructive-action confirmation, mobile vs desktop.
   - **Data & State:** Persistence, migrations, backward compatibility, permissions/auth.
   - **Trade-offs:** Speed vs strictness, client vs server, opt-in vs default-on.
4. **Summarize after each round** what is locked vs still open. Stop interviewing as soon as there is zero blocking ambiguity, and offer to lock the spec or move to `/plan`.
