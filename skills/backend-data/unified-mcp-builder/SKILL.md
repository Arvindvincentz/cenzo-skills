---
name: unified-mcp-builder
description: Unified guide for designing, implementing, securing, testing, and evaluating Model Context Protocol (MCP) servers in TypeScript (v2/v1) and Python (FastMCP).
sources:
  - skills-main/skills-main/skills/mcp-builder/SKILL.md
  - ECC-main/ECC-main/skills/mcp-server-patterns/SKILL.md
  - C:/Users/mrleo/.agents/skills/mcp-builder/SKILL.md
---

# Unified MCP Builder

End-to-end engineering workflow for Model Context Protocol (MCP) servers: architecture, transport selection, schema-first tools/resources/prompts, security, Inspector verification, and LLM evaluations.

## When to Use

- Designing and implementing a new MCP server to integrate external APIs or local workflows in TypeScript or Python (FastMCP).
- Choosing between `stdio` (local) and Streamable HTTP (remote), or selecting TypeScript SDK v2 (`@modelcontextprotocol/server`) vs. v1 (`@modelcontextprotocol/sdk`).
- Designing Zod/Pydantic tool schemas, resource URIs, prompt templates, multimodal responses, or actionable error handling.
- Debugging tool registration/transport issues, testing with MCP Inspector, or authoring XML evaluation suites.

## Core Workflow

1. **Research Specification, SDK & Transport**
   - Review the target service API and the latest MCP spec (`https://modelcontextprotocol.io/sitemap.xml`, fetching pages with `.md` suffix) as SDK APIs evolve.
   - **Stack & SDK choice:**
     - **TypeScript (recommended):** Use **v2** (`@modelcontextprotocol/server`) for new servers. Use **v1** (`@modelcontextprotocol/sdk`) only when `package.json` already depends on it (or migrate with `npx @modelcontextprotocol/codemod@latest v1-to-v2 .`). Never mix v1 and v2 imports in one project.
     - **Python:** Use the official Python SDK / FastMCP (`@mcp.tool` + Pydantic).
   - **Transport choice:** Use `stdio` for local/CLI/desktop clients and stateless JSON **Streamable HTTP** for remote/cloud clients (legacy HTTP/SSE only for backward compatibility). Keep server logic (tools/resources/prompts) decoupled from transport wiring.
   - **Coverage strategy:** Balance comprehensive API endpoint coverage with focused workflow tools; prefer comprehensive coverage when uncertain, using consistent prefixes (`github_create_issue`, `github_list_repos`).

2. **Implement Shared Infrastructure & Primitives**
   - **Shared helpers:** Build an authenticated API client (secrets from env vars, never logged), pagination/filtering helpers to avoid flooding agent context, JSON/Markdown formatters, and actionable error helpers.
   - **Tools (`registerTool()` / `tool()` / `@mcp.tool`):** Define strict Zod (TS) or Pydantic (Python) input schemas with constraints, descriptions, and examples; define `outputSchema` / `structuredContent` where supported; implement `async`/`await` I/O; set tool annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`); document rate/cost limits in descriptions.
   - **Resources & Prompts:** Expose read-only data via `registerResource()`/`resource()` using fixed (`docs://readme`), parameterized (`users://{userId}`), or collection (`files://project/*`) URIs. Expose reusable templates via `registerPrompt()`. Encode multimodal images/files as Base64 + MIME type.

3. **Build, Test & Inspect**
   - **TypeScript:** `npm run build` (and run the v2 self-check script when using v2).
   - **Python:** `python -m py_compile <server>.py`.
   - Run unit (tool logic), contract (schema validation), and integration tests, then verify tool discovery, schemas, and live calls with `npx @modelcontextprotocol/inspector`.

4. **Author Read-Only LLM Evaluations**
   - Inspect available tools and explore data using read-only calls, then create **10 independent, read-only, complex, realistic, verifiable, stable** Q&A pairs requiring multi-tool exploration.
   - Output in XML format (`<evaluation><qa_pair><question>...</question><answer>...</answer></qa_pair></evaluation>`) and verify every answer yourself.

## Rules & Checklists

- [ ] Server factory is transport-agnostic; `stdio` wired for local, Streamable HTTP for remote; SDK version pinned and verified against current docs.
- [ ] Tool names are action-oriented, prefixed consistently, and single-purpose with clear descriptions.
- [ ] Every tool defines complete Zod/Pydantic input schemas, structured output where supported, and accurate annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`).
- [ ] Tools are idempotent where retries should be safe, and list tools support pagination/filtering.
- [ ] All inputs are validated/sanitized, resource access is scoped, secrets come from environment variables without logging, and errors return actionable guidance without raw stack traces.
- [ ] Build/syntax check, schema/integration tests, MCP Inspector run, and 10-question evaluation XML pass.

## Anti-Patterns

- Mixing TypeScript SDK v1 (`@modelcontextprotocol/sdk`) and v2 (`@modelcontextprotocol/server`) imports or method signatures in the same codebase.
- Coupling tool/resource business logic directly to `stdio` or HTTP transport setup.
- Returning huge unpaginated payloads that exhaust LLM context, or returning raw stack traces / generic failures with no next-step guidance.
- Omitting parameter descriptions/constraints, hardcoding or logging API keys, or authoring evaluation questions that mutate state or have time-dependent answers.
