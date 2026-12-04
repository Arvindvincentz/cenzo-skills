---
name: template-rebrand
description: Rebrand a project (Next.js/NestJS, Android/Kotlin, mobile, or multi-package repo) to a new brand (name, wordmark, colours, transparent logo/icon/notification/companion assets, localized copy, metadata/SEO, emails, seed data, and optionally packages/folders/native binaries), then prove the old name is gone and every build/consistency check passes. Use when asked to rebrand, white-label, or take full ownership of a template, starter, or forked app.
---

# Rebrand a Project

Work through the steps in order. Every step ends with a check: run it, fix what it finds, and only then move on.

- **Next.js / NestJS repos:** `CHECK` means:
  ```bash
  node ${CLAUDE_SKILL_DIR}/scripts/rebrand-check.mjs check \
    --old "Old Name" --old "Old name in each other script" \
    --new "New Name" --new "New name in each other script"
  ```
  Add `--case` when the old name is a common word, and `--allow <path>` for intentional exceptions.
- **Non-Next.js repos (Android/Kotlin, mobile, CLI, polyglot):** Use `git ls-files` and `git grep -i` across source roots, resources, manifests, Gradle/build configs, plugins, companions, CI workflows, and docs as your `MAP` and `CHECK`.

Never run a blind find-and-replace without first mapping exclusions and confirming scope.

## 0. Brief, depth, map and baseline
1. **Lock Rebrand Depth upfront** (do not assume):
   - **Surface/Brand-only:** UI copy, localized strings, logos, docs, metadata, display/project names; leave internal package IDs, storage keys, and native binaries alone.
   - **Full Ownership ("everywhere / make it 100% mine"):** Also rename packages/namespaces (`com.old` → `com.new`), `applicationId`, folders, class-matching filenames, AIDL/IDL interfaces, plugin IDs, companion apps, CI workflows, and recompile native C/C++ binaries (`.so`/`.dylib`) if the toolchain/NDK is available.
2. Write down the old name in every form (each language/transliteration, slug, email domain) and the new name, brand colours, logo files, and tone.
3. Map the repo (`rebrand-check.mjs map` for Next.js, or `git ls-files` + `git grep -i` by layer for other stacks).
4. Run each app's build/test command once before editing to establish a baseline.

## 1. Names, packages and wordmark
- Update brand config files, display names, app/project names, manifests, and settings/seed rows.
- If **Full Ownership** is requested:
  - Rename package directories across **all** source sets (`main`, `test`, `androidTest`, `aidl`, `testFixtures`, extra build variants) using `git mv`, plus files whose names must match their public type (e.g. `.aidl`, `.kt`, `.java`).
  - Rename companion subprojects, plugins, docs, and `.github/workflows/` files.
  - **Placeholder rule:** If protecting a symbol/binary during bulk replacement, never use a placeholder containing the old brand substring (e.g. avoid `__PROT_OLDNAME__`; use a neutral token like `__PROT_TOKEN_1__`).
  - If recompiling native C/C++ binaries (e.g. via Android NDK), rename source, update Kotlin/build references, compile & strip for target ABIs, and remove the old binary.

Check: `CHECK` (or `git grep -i`) shows 0 unintended hits in brand configs, packages, and filenames.

## 2. Colours and dark-mode contrast
- Update brand tokens in theme files (light and dark) and manifest/viewport theme colours.
- Check adaptive icon backgrounds and dark-mode surfaces: a dark/black transparent logo on a black adaptive background or dark theme becomes **invisible** — switch the background to light or apply theme-aware tinting (`onSurface`/`ink`) on the default logo.

Check: 0 old brand hex hits; text and icons keep accessible contrast in both light and dark themes.

## 3. Logo and icon files (every surface)
- Audit **every** visual asset, not just the main app icon:
  - Launcher/app icon, adaptive foreground/background, web favicon, share/OG images
  - Monochrome notification/status-bar vector icons (e.g. `ic_notification.xml`)
  - Secondary/companion/desk logos (e.g. `docs/media/logo.png`, `companions/**/logo.png`)
- When removing a solid background from a user-supplied logo: convert background luminance to alpha `0` and set edge RGB to the foreground ink color to eliminate white-halo fringing; verify corner pixel alpha is `0` and open every generated PNG to inspect it.

Check: 0 broken image paths, 0 old logo assets remaining, and every generated logo has clean transparency and contrast.

## 4. Copy in every locale (incl. CJK / RTL)
- Rewrite hero, about, footer, support, prompts, and UI copy across **every** locale (`values-*`, `messages/*`, `docs/readme/*`).
- **Word-boundary trap:** `\bOldName\b` misses CJK/Hangul-adjacent occurrences (e.g. `OldName가`, `OldNameの`) and non-Latin transliterations (e.g. Arabic/Persian). Search case-sensitively without trailing `\b` for non-ASCII scripts.
- **Repo consistency:** If the repo tracks README generated blocks or translation SHA-256 fingerprints (`translated-from`), regenerate those sections and update all translation fingerprints after editing.

Check: 0 old-brand hits in localized copy, all locale key sets match, and doc/translation consistency tests pass.

## 5. Metadata, SEO and links
- Root/page layouts, `generateMetadata`, Open Graph, Twitter cards, JSON-LD, sitemap, robots, manifest `name`/`short_name`, and repository/release URLs (`old-owner/old-repo` → `new-owner/new-repo`).

## 6. Emails, seed and mock data
- Sender name/domain (list env vars in report), subjects, templates, seeders, fixtures, and mock catalogues.

## 7. Build, final check and git push
- Run every app's build and repo/consistency test **sequentially** if memory-constrained (e.g. `--max-workers=1` for Gradle/Kotlin) until all builds and repo tests exit `0`.
- Re-run `CHECK` / `git grep -i` across file paths and contents; confirm 0 unintended hits (ignoring random base64 blobs or explicitly kept legal/upstream attributions).
- Check `git remote -v`: push to `origin`, never to `upstream`.

## Report
List: files changed per step, choices made (including rebrand depth), any kept hits and why, exact build/test outputs, and remaining manual items (store/DNS/email setup, on-device visual check, re-recording demo GIFs/videos).
