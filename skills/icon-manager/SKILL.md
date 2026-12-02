---
name: icon-manager
description: Extract all project icons (local files, inline SVGs, and icon-library imports) into a single folder, count how many times each icon is used with exact file paths and line numbers, ask the user which icons to change, and replace icon files, inline SVGs, or code references in place with optional git commit/push.
---

# Icon Manager

Single-shot icon extraction, usage auditing, in-place replacement, and optional git commit/push for any project workspace.

## Workflow

### Step 1: Extract & Audit (`scan`)
Run the bundled script against the active project root (default output folder: `extracted-icons` inside the project root):

```bash
node C:/Users/mrleo/.agents/skills/icon-manager/scripts/icon-manager.mjs scan --root "<PROJECT_ROOT>" --out "<OUTPUT_DIR>"
```

What `scan` extracts and audits:
- **Local icon files** (`.svg`, `.png`, `.webp`, `.ico`, configurable via `--ext`) → copied to `<OUTPUT_DIR>/files/`.
- **Inline `<svg>...</svg>` blocks** in `.tsx`, `.jsx`, `.vue`, `.svelte`, `.html` → extracted as `.svg` files in `<OUTPUT_DIR>/files/` and grouped by markup hash with exact `file:line` locations (disable with `--no-inline`).
- **Icon-library imports & usages** (`lucide-react`, `react-icons`, `@heroicons/react`, `@mui/icons-material`, `@tabler/icons-react`, `@phosphor-icons/react`, `react-feather`, and Flutter `Icons.*`) → listed with exact usage count and `file:line` locations (disable with `--no-library`).

### Step 2: Present Summary & Ask User
Read `<OUTPUT_DIR>/icons-manifest.json` (or `icons-manifest.md`) and present up front in chat:
1. **Total icon count** (broken down by `file`, `inline-svg`, and `library`) and **total usage count**.
2. A concise Markdown table showing **Type**, **Icon Name**, **Original Path / Package**, **Usage Count**, and **Used In** (`path:line`).
3. Clickable links to `<OUTPUT_DIR>/icons-manifest.md` and `<OUTPUT_DIR>/files/`.
4. **Ask the user:** *"Which icon(s) would you like to change or replace, and what new icon file or name should replace each one?"*

### Step 3: Preview, Replace & Optional Git Push (`replace`)
Once the user specifies the icon(s) to change and their replacement(s):

1. **Always dry-run first** to show the exact files, lines, and git actions that will run:
   ```bash
   node C:/Users/mrleo/.agents/skills/icon-manager/scripts/icon-manager.mjs replace --root "<PROJECT_ROOT>" --target "<OLD_TARGET>" --with "<NEW_FILE_OR_SYMBOL>" --mode <auto|file|inline|symbol|both> --dry-run
   ```
   - `file`: Overwrite a local icon file in place (add `--rename` to also rename the file and update code path references).
   - `inline`: Replace an inline `<svg>` block in place using `--target "<relative-file>:<line>" --with "<new.svg>"`.
   - `symbol`: Swap an icon component/library symbol name in code (e.g., `HomeIcon` → `HouseIcon`).
2. Confirm the dry-run preview with the user, then run without `--dry-run`.
3. **Git commit / push (confirmation required):** Only pass `--git-commit` or `--git-push` (with optional `--message "..."`) **after** the user explicitly confirms they want to commit and push.
4. **Re-run `scan`** after the final replacement to verify updated paths and usage counts.
