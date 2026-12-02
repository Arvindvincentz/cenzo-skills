#!/usr/bin/env node
// rebrand-check.mjs: find where a brand lives in a Next.js (and NestJS) project,
// and prove that an old brand is gone after a rebrand.
//
//   node rebrand-check.mjs map   [--root DIR] [--exclude PATH]...
//   node rebrand-check.mjs check --old NAME [--old NAME]... [--new NAME]...
//        [--root DIR] [--allow PATH]... [--exclude PATH]... [--case] [--loose]
//        [--no-variants] [--limit N] [--json]
//
// map    lists the apps and their build commands, the locales, and the files where a
//        brand usually lives (config, metadata, logos, theme tokens, emails, seeds).
// check  counts every old name (and its slug forms) by area, lists file and folder
//        names that still carry it, compares the new name across locales, and
//        confirms every picture path in a Next.js app's code exists.
//
// --old/--new  a brand name; repeat for each locale's spelling.
// --allow      a path, or part of one, whose old-name hits are listed but not failed.
// --exclude    a path, or a file or folder name, that is never read.
// --case       match case exactly (for a generic word such as STORE).
// --loose      match inside longer words too (Arabic prefixes such as و or ب).
//
// check exits 0 when no old name is left outside --allow paths, no locale lacks the
// new name that another locale has, and no picture is missing; 1 otherwise; 2 on a
// usage error. Node 20 or later, no dependencies. It reads files and never writes any.

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const plural = (count, word) => `${count} ${word}${count === 1 ? "" : "s"}`;

// The skill's own folder is never scanned when it is installed inside the project.
const SKILL_DIR = path.dirname(path.dirname(fileURLToPath(import.meta.url)));

const SKIP_DIRS = new Set([
  "node_modules", ".git", ".next", ".turbo", ".vercel", ".yarn", ".pnpm-store",
  ".cache", "dist", "build", "out", "coverage", ".idea", ".vscode",
]);
const SKIP_FILES = new Set([
  "yarn.lock", "package-lock.json", "pnpm-lock.yaml", "bun.lockb", "bun.lock", ".DS_Store", ".git",
]);
const BINARY_EXT = new Set([
  ".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico", ".avif", ".bmp", ".tiff", ".psd",
  ".woff", ".woff2", ".ttf", ".otf", ".eot", ".mp4", ".webm", ".mov", ".mp3", ".wav",
  ".ogg", ".pdf", ".zip", ".gz", ".tgz", ".br", ".sqlite", ".db", ".sqlite-shm",
  ".sqlite-wal", ".tsbuildinfo", ".map", ".wasm", ".glb", ".gltf", ".bin",
]);
const MAX_BYTES = 10 * 1024 * 1024;
const LOCALE_FILE = /^([a-z]{2,3}(?:[-_][A-Za-z]{2,4})?)\.json$/;
const LOCALE_DIR = /^(messages|locales|locale|i18n|translations|lang|langs)$/i;
// A secrets file is never read, so its values never reach the output.
const ENV_FILE = /^\.env(\..+)?$/;
const ENV_SAMPLE = /^\.env\.(example|sample|template|dist)$/;

// Areas are tested in this order; the first match names the file's area.
// A page counts as metadata only when it exports metadata or generateMetadata.
const EXPORTS_METADATA = /export\s+(const\s+metadata\b|(async\s+)?function\s+generateMetadata\b|const\s+generateMetadata\b)/;
const AREAS = [
  ["messages", (p) => localeOf(p) !== null],
  ["seed data", (p) => /(^|\/)(seeds?|seeders?|seeding|fixtures?|mocks?|sample-data|demo-data)(\/|\.|-|$)/i.test(p)],
  ["emails", (p) => /(^|\/)(mail|mails|email|emails|mailer)\//i.test(p) || /\.(hbs|mjml|ejs|pug)$/i.test(p)],
  ["brand config", (p) => /(^|\/)(brand|site|app|theme)[.-]?config\.(tsx?|jsx?|mjs|cjs|json)$/i.test(p) || /(^|\/)config\/(brand|site)\.(tsx?|jsx?)$/i.test(p)],
  ["metadata and SEO", (p, text) =>
    /(^|\/)app\/(.*\/)?(layout|manifest|robots|sitemap|opengraph-image|twitter-image)\.(tsx?|jsx?|xml|txt|webmanifest)$/.test(p) ||
    (/(^|\/)app\/(.*\/)?page\.(tsx?|jsx?)$/.test(p) && text !== undefined && EXPORTS_METADATA.test(text)) ||
    /(^|\/)(seo|metadata|structured-data|json-ld)[^/]*\.(tsx?|jsx?|json)$/i.test(p) ||
    /(^|\/)public\/(manifest\.json|site\.webmanifest|robots\.txt)$/.test(p)],
  ["theme and colours", (p) => /\.(css|scss|sass)$/i.test(p) || /(^|\/)tailwind\.config\.[a-z]+$/.test(p)],
  ["docs", (p) => /\.(md|mdx|txt)$/i.test(p)],
  ["infra and package names", (p) => /(^|\/)(package\.json|docker-compose[^/]*\.ya?ml|compose[^/]*\.ya?ml|Dockerfile[^/]*|\.env\.[a-z]+|nest-cli\.json)$/.test(p)],
  ["code", (p) => /\.(tsx?|jsx?|mjs|cjs)$/i.test(p)],
  ["other", () => true],
];
const THEME_TOKENS = /(^|\/)(tailwind\.config\.[a-z]+|[^/]*(theme|variables|tokens|globals|colou?rs)[^/]*\.(css|scss))$/i;
const SEED_DIR = /^(.*?(^|\/)(seeds?|seeders?|seeding|fixtures?|mocks?|mock-[^/]+|sample-data|demo-data))(\/|\.|$)/i;

// Next.js serves these from app/ at the site root, so /favicon.ico needs no file in public/.
const APP_DIR_ICON = /^(favicon\.ico|(apple-)?icon\d*\.[a-z]+|(opengraph|twitter)-image\d*\.[a-z]+)$/;
const ASSET_REF = /["'`(](\/[A-Za-z0-9_\-./]+\.(?:png|jpe?g|webp|svg|ico|gif|avif|mp4|webm))(?=["'`)?#])/g;
const ASSET_HINT = /(logo|wordmark|brand|mark|favicon|icon|og-image|opengraph|twitter-image|web-app-manifest|apple-touch)/i;

function parseArgs(argv) {
  const opts = { cmd: argv[0], root: ".", old: [], new: [], allow: [], exclude: [], limit: 8,
    case: false, loose: false, variants: true, json: false };
  for (let i = 1; i < argv.length; i++) {
    const a = argv[i];
    const val = () => {
      const v = argv[++i];
      if (v === undefined) usage(`${a} needs a value`);
      return v;
    };
    if (a === "--root") opts.root = val();
    else if (a === "--old") opts.old.push(val());
    else if (a === "--new") opts.new.push(val());
    else if (a === "--allow") opts.allow.push(val());
    else if (a === "--exclude") opts.exclude.push(val());
    else if (a === "--limit") {
      const n = Number(val());
      opts.limit = Number.isInteger(n) && n >= 0 ? n : 8;
    }
    else if (a === "--case") opts.case = true;
    else if (a === "--loose") opts.loose = true;
    else if (a === "--no-variants") opts.variants = false;
    else if (a === "--json") opts.json = true;
    else usage(`unknown option ${a}`);
  }
  if (opts.cmd !== "map" && opts.cmd !== "check") usage("first argument must be map or check");
  if (opts.cmd === "check" && opts.old.length === 0) usage("check needs at least one --old NAME");
  return opts;
}

function usage(msg) {
  console.error(`rebrand-check: ${msg}\n` +
    "  node rebrand-check.mjs map   [--root DIR]\n" +
    "  node rebrand-check.mjs check --old NAME [--old NAME]... [--new NAME]... [--root DIR]\n" +
    "       [--allow PATH]... [--exclude PATH]... [--case] [--loose] [--no-variants] [--limit N] [--json]");
  process.exit(2);
}

function walk(root, exclude) {
  const ownDir = path.relative(root, SKILL_DIR);
  if (ownDir && !ownDir.startsWith("..") && !path.isAbsolute(ownDir)) exclude = [...exclude, ownDir.split(path.sep).join("/")];
  const files = [];
  const dirs = [];
  const envFiles = [];
  const stack = [""];
  while (stack.length) {
    const rel = stack.pop();
    let entries;
    try {
      entries = fs.readdirSync(path.join(root, rel), { withFileTypes: true });
    } catch {
      continue;
    }
    for (const e of entries) {
      const p = rel ? `${rel}/${e.name}` : e.name;
      if (exclude.some((x) => p === x || p.startsWith(`${x}/`) || p.split("/").includes(x))) continue;
      if (e.isDirectory()) {
        if (!SKIP_DIRS.has(e.name)) {
          stack.push(p);
          dirs.push(p);
        }
      } else if (e.isFile()) {
        if (SKIP_FILES.has(e.name)) continue;
        if (ENV_FILE.test(e.name) && !ENV_SAMPLE.test(e.name)) envFiles.push(p);
        else files.push(p);
      }
    }
  }
  return { files: files.sort(), dirs: dirs.sort(), envFiles: envFiles.sort() };
}

function isBinary(abs, rel) {
  if (BINARY_EXT.has(path.extname(rel).toLowerCase())) return true;
  const fd = fs.openSync(abs, "r");
  const buf = Buffer.alloc(8192);
  const n = fs.readSync(fd, buf, 0, buf.length, 0);
  fs.closeSync(fd);
  return buf.subarray(0, n).includes(0);
}

function localeOf(rel) {
  const parts = rel.split("/");
  const base = parts[parts.length - 1];
  const m = base.match(LOCALE_FILE);
  if (m && parts.slice(0, -1).some((d) => LOCALE_DIR.test(d))) return m[1];
  // locales/<locale>/<namespace>.json
  if (parts.length >= 3 && base.endsWith(".json") && LOCALE_DIR.test(parts[parts.length - 3])) {
    const dir = parts[parts.length - 2];
    if (/^[a-z]{2,3}([-_][A-Za-z]{2,4})?$/.test(dir)) return dir;
  }
  return null;
}

function appOf(rel, appDirs) {
  let best = "";
  for (const d of appDirs) if ((d === "" || rel === d || rel.startsWith(`${d}/`)) && d.length >= best.length) best = d;
  return best;
}

function areaOf(rel, text) {
  return AREAS.find(([, test]) => test(rel, text))[0];
}

function escapeRe(s) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

// "Acme Bakery" also yields acme-bakery, acme_bakery, acmebakery, AcmeBakery and
// ACME_BAKERY: the forms a name takes in slugs, keys, class names and constants.
function variantsOf(term, opts) {
  const out = [term];
  const words = term.trim().split(/[\s_-]+/).filter(Boolean);
  if (opts.variants && words.length > 1 && /^[\p{Script=Latin}\d\s_-]+$/u.test(term)) {
    const lower = words.map((w) => w.toLowerCase());
    out.push(lower.join("-"), lower.join("_"), lower.join(""),
      lower.map((w) => w[0].toUpperCase() + w.slice(1)).join(""), lower.join("_").toUpperCase());
  }
  const seen = new Set();
  return out.filter((t) => {
    const key = opts.case ? t : t.toLowerCase();
    if (seen.has(key)) return false;
    seen.add(key);
    return true;
  });
}

function matcher(term, opts) {
  const body = escapeRe(term).replace(/ +/g, "\\s+");
  const src = opts.loose ? body : `(?<![\\p{L}\\p{N}_])${body}(?![\\p{L}\\p{N}_])`;
  return new RegExp(src, `gu${opts.case ? "" : "i"}`);
}

function findApps(root, files) {
  const apps = [];
  for (const rel of files) {
    if (path.basename(rel) !== "package.json") continue;
    let pkg;
    try {
      pkg = JSON.parse(fs.readFileSync(path.join(root, rel), "utf8"));
    } catch {
      continue;
    }
    const dir = path.dirname(rel) === "." ? "" : path.dirname(rel);
    const deps = { ...pkg.dependencies, ...pkg.devDependencies };
    const kind = deps.next ? `Next.js ${deps.next}` : deps["@nestjs/core"] ? `NestJS ${deps["@nestjs/core"]}` : null;
    if (!kind) continue;
    const pm = packageManager(root, dir);
    apps.push({ dir, name: pkg.name || dir || ".", kind, pm,
      build: pkg.scripts?.build ? `${pm} run build` : null });
  }
  return apps;
}

function packageManager(root, dir) {
  const parts = dir ? dir.split("/") : [];
  for (let i = parts.length; i >= 0; i--) {
    const d = path.join(root, ...parts.slice(0, i));
    if (fs.existsSync(path.join(d, "yarn.lock"))) return "yarn";
    if (fs.existsSync(path.join(d, "pnpm-lock.yaml"))) return "pnpm";
    if (fs.existsSync(path.join(d, "bun.lockb")) || fs.existsSync(path.join(d, "bun.lock"))) return "bun";
    if (fs.existsSync(path.join(d, "package-lock.json"))) return "npm";
  }
  return "npm";
}

function localeGroups(files, apps) {
  const appDirs = apps.map((a) => a.dir);
  const groups = new Map();
  for (const rel of files) {
    const loc = localeOf(rel);
    if (!loc) continue;
    const app = appOf(rel, appDirs) || ".";
    if (!groups.has(app)) groups.set(app, new Map());
    const byLoc = groups.get(app);
    if (!byLoc.has(loc)) byLoc.set(loc, []);
    byLoc.get(loc).push(rel);
  }
  return groups;
}

function namespaceOf(rel, loc) {
  return rel.replace(new RegExp(`(^|/)${escapeRe(loc)}(\\.json$|/)`), "$1*$2");
}

function capList(list, n) {
  return list.length > n ? [...list.slice(0, n), `... and ${list.length - n} more`] : list;
}

function runMap(opts) {
  const root = path.resolve(opts.root);
  const t0 = Date.now();
  const { files, envFiles } = walk(root, opts.exclude);
  const apps = findApps(root, files);
  const groups = localeGroups(files, apps);
  console.log(`rebrand-check map${opts.root === "." ? "" : `: ${opts.root}`}`);
  console.log(`${files.length} files outside node_modules, build output and lockfiles\n`);
  console.log("Apps:");
  if (!apps.length) console.log("  none found (no package.json with next or @nestjs/core)");
  for (const a of apps) console.log(`  ${a.dir || "."}  ${a.kind}  build: ${a.build || "no build script"}`);
  console.log("\nLocales:");
  if (!groups.size) console.log("  no message files found");
  for (const [app, byLoc] of groups) {
    const all = new Set();
    for (const [loc, list] of byLoc) for (const f of list) all.add(namespaceOf(f, loc));
    const parts = [...byLoc].map(([loc, list]) => `${loc} ${list.length}`).join(", ");
    console.log(`  ${app}: ${parts} files`);
    for (const [loc, list] of byLoc) {
      const have = new Set(list.map((f) => namespaceOf(f, loc)));
      const missing = [...all].filter((ns) => !have.has(ns));
      if (missing.length) console.log(`    ${loc} is missing ${missing.length}: ${capList(missing, 5).join(", ")}`);
    }
  }
  const surfaces = new Map([["brand config", []], ["metadata and SEO", []], ["logo and icon files", []],
    ["theme tokens", []], ["emails", []], ["seed and mock data", []]]);
  const seedDirs = new Map();
  let metadataPages = 0;
  for (const rel of files) {
    const isPage = /(^|\/)app\/(.*\/)?page\.(tsx?|jsx?)$/.test(rel);
    const text = isPage ? fs.readFileSync(path.join(root, rel), "utf8") : undefined;
    const area = areaOf(rel, text);
    if (area === "metadata and SEO" && isPage) metadataPages++;
    else if (area === "brand config" || area === "metadata and SEO" || area === "emails") surfaces.get(area).push(rel);
    if (THEME_TOKENS.test(rel)) surfaces.get("theme tokens").push(rel);
    const seed = rel.match(SEED_DIR);
    if (seed && area === "seed data") {
      const key = seed[4] === "/" ? `${seed[1]}/` : rel;
      seedDirs.set(key, (seedDirs.get(key) || 0) + 1);
    }
    if (BINARY_EXT.has(path.extname(rel).toLowerCase()) && ASSET_HINT.test(path.basename(rel)) &&
        /(^|\/)(public|app)\//.test(rel)) surfaces.get("logo and icon files").push(rel);
  }
  surfaces.set("seed and mock data", [...seedDirs].map(([d, n]) => (d.endsWith("/") ? `${d} (${n} file${n === 1 ? "" : "s"})` : d)));
  for (const [area, list] of surfaces) {
    const extra = area === "metadata and SEO" && metadataPages ? `, plus ${metadataPages} pages that export metadata` : "";
    console.log(`\n${area} (${list.length}${extra}):`);
    for (const f of capList(list, opts.limit * 2)) console.log(`  ${f}`);
  }
  if (envFiles.length) console.log(`\nNot read (may hold secrets), check by hand: ${envFiles.join(", ")}`);
  console.log(`\nDone in ${((Date.now() - t0) / 1000).toFixed(1)} s`);
}

function runCheck(opts) {
  const root = path.resolve(opts.root);
  const t0 = Date.now();
  const { files, dirs, envFiles } = walk(root, opts.exclude);
  const apps = findApps(root, files);
  const groups = localeGroups(files, apps);
  const oldTerms = [...new Set(opts.old.flatMap((t) => variantsOf(t, opts)))];
  const oldRes = oldTerms.map((t) => [t, matcher(t, opts)]);
  const newRes = opts.new.map((t) => [t, matcher(t, opts)]);
  const isAllowed = (rel) => opts.allow.some((x) => rel.includes(x));

  const perTerm = new Map(oldTerms.map((t) => [t, 0]));
  const hits = [];
  const allowedHits = [];
  const fileNames = [];
  const newByFile = new Map();
  const missingAssets = [];
  const assetRefs = new Set();
  const nextApps = apps.filter((a) => a.kind.startsWith("Next.js"));
  let scanned = 0;

  for (const rel of dirs) {
    const base = path.basename(rel);
    if (oldRes.some(([, re]) => ((re.lastIndex = 0), re.test(base)))) fileNames.push(`${rel}/`);
  }
  for (const rel of files) {
    const base = path.basename(rel);
    for (const [, re] of oldRes) {
      re.lastIndex = 0;
      if (re.test(base)) {
        fileNames.push(rel);
        break;
      }
    }
    const abs = path.join(root, rel);
    let stat;
    try {
      stat = fs.statSync(abs);
    } catch {
      continue;
    }
    if (stat.size > MAX_BYTES || isBinary(abs, rel)) continue;
    const text = fs.readFileSync(abs, "utf8");
    scanned++;
    const lines = text.split(/\r?\n/);
    const fileHits = [];
    lines.forEach((line, i) => {
      for (const [t, re] of oldRes) {
        re.lastIndex = 0;
        const m = line.match(re);
        if (m) fileHits.push({ line: i + 1, term: t, count: m.length, text: snippet(line, re) });
      }
    });
    if (fileHits.length) {
      const entry = { file: rel, area: areaOf(rel, text), hits: fileHits,
        total: fileHits.reduce((s, h) => s + h.count, 0) };
      if (isAllowed(rel)) allowedHits.push(entry);
      else {
        hits.push(entry);
        for (const h of fileHits) perTerm.set(h.term, perTerm.get(h.term) + h.count);
      }
    }
    const app = nextApps.find((a) => rel.startsWith(a.dir ? `${a.dir}/` : ""));
    if (app && /^(src|app)\//.test(rel.slice(app.dir ? app.dir.length + 1 : 0)) && /\.(tsx?|jsx?|mjs|json|css)$/.test(rel)) {
      for (const m of text.matchAll(ASSET_REF)) {
        const ref = m[1];
        if (ref.startsWith("//") || ref.includes("/path/to/")) continue;
        assetRefs.add(`${app.dir}:${ref}`);
        const appRoot = path.join(root, app.dir);
        const inPublic = fs.existsSync(path.join(appRoot, "public", ref));
        const inAppDir = !ref.slice(1).includes("/") && APP_DIR_ICON.test(ref.slice(1)) &&
          ["src/app", "app"].some((d) => fs.existsSync(path.join(appRoot, d, ref.slice(1))));
        if (!inPublic && !inAppDir && !missingAssets.some((x) => x.ref === ref && x.app === app.dir)) {
          missingAssets.push({ app: app.dir || ".", ref, file: rel });
        }
      }
    }
    if (newRes.length && localeOf(rel)) {
      let n = 0;
      for (const [, re] of newRes) {
        re.lastIndex = 0;
        n += (text.match(re) || []).length;
      }
      newByFile.set(rel, n);
    }
  }

  // An app whose copy never names the brand is reported, not failed. A locale fails
  // when the new name is missing from it but present in another locale of the same
  // app, or of the same message file (legal/en.json has it, legal/ar.json does not).
  const locales = [];
  const gaps = [];
  for (const [app, byLoc] of groups) {
    const counts = [...byLoc].map(([loc, list]) => [loc, list.length,
      list.reduce((s, f) => s + (newByFile.get(f) || 0), 0)]);
    const anywhere = counts.some(([, , n]) => n > 0);
    for (const [loc, files, n] of counts) {
      locales.push({ app, locale: loc, files, newHits: n,
        ok: !newRes.length ? null : n > 0 ? true : anywhere ? false : null });
    }
    if (!newRes.length) continue;
    const byNs = new Map();
    for (const [loc, list] of byLoc) {
      for (const f of list) {
        const ns = namespaceOf(f, loc);
        if (!byNs.has(ns)) byNs.set(ns, []);
        byNs.get(ns).push([loc, newByFile.get(f) || 0]);
      }
    }
    for (const [ns, list] of byNs) {
      if (list.some(([, n]) => n > 0) && list.some(([, n]) => n === 0)) gaps.push({ file: ns, counts: list });
    }
  }

  const total = hits.reduce((s, h) => s + h.total, 0);
  const localesOk = locales.every((l) => l.ok !== false) && gaps.length === 0;
  const pass = total === 0 && fileNames.filter((f) => !isAllowed(f)).length === 0 && localesOk &&
    missingAssets.length === 0;
  const seconds = (Date.now() - t0) / 1000;

  if (opts.json) {
    console.log(JSON.stringify({ root, scanned, seconds, old: opts.old, new: opts.new, perTerm: Object.fromEntries(perTerm),
      total, files: hits, allowed: allowedHits, fileNames, locales, localeGaps: gaps, assetRefsChecked: assetRefs.size, missingAssets, envFilesNotRead: envFiles, pass }, null, 2));
    process.exit(pass ? 0 : 1);
  }

  const where = opts.root === "." ? "" : ` in ${opts.root}`;
  console.log(`rebrand-check: ${scanned} text files read in ${seconds.toFixed(1)} s${where}`);
  console.log(`\nOld name: ${plural(total, "hit")} in ${plural(hits.length, "file")}${allowedHits.length ? ` (plus ${plural(allowedHits.length, "allowed file")})` : ""}`);
  for (const [t, n] of perTerm) if (n) console.log(`  "${t}": ${n}`);
  const byArea = new Map();
  for (const h of hits) {
    if (!byArea.has(h.area)) byArea.set(h.area, []);
    byArea.get(h.area).push(h);
  }
  for (const [area] of AREAS) {
    const list = byArea.get(area);
    if (!list) continue;
    list.sort((a, b) => b.total - a.total);
    const n = list.reduce((s, h) => s + h.total, 0);
    console.log(`${opts.limit ? "\n" : ""}  ${area}: ${plural(n, "hit")} in ${plural(list.length, "file")}`);
    if (opts.limit === 0) continue;
    for (const h of list.slice(0, opts.limit)) {
      const first = h.hits[0];
      console.log(`    ${h.file} (${h.total})  line ${first.line}: ${first.text}`);
    }
    if (list.length > opts.limit) console.log(`    ... and ${list.length - opts.limit} more files`);
  }
  if (allowedHits.length) {
    console.log("\n  allowed (not counted):");
    for (const h of allowedHits.slice(0, opts.limit)) console.log(`    ${h.file} (${h.total})`);
  }
  if (fileNames.length) {
    console.log(`\nFile and folder names with the old name: ${fileNames.length}`);
    if (opts.limit) for (const f of capList(fileNames, opts.limit)) console.log(`  ${f}`);
  }
  if (newRes.length) {
    console.log(`\nNew name (${opts.new.map((t) => `"${t}"`).join(", ")}) in every locale:`);
    if (!locales.length) console.log("  no message files found");
    for (const l of locales) {
      const mark = l.ok === true ? "ok  " : l.ok === false ? "FAIL" : "none";
      console.log(`  ${mark}  ${l.app} ${l.locale}: ${plural(l.newHits, "hit")} in ${plural(l.files, "file")}`);
    }
    for (const g of gaps) console.log(`  FAIL  ${g.file}: ${g.counts.map(([loc, n]) => `${loc} ${n}`).join(", ")}`);
    if (locales.some((l) => l.ok === null)) console.log("  (none: that app's message files never name the brand; check it shows the brand another way)");
  }
  console.log(`\nPicture paths in the code: ${assetRefs.size} checked, ${missingAssets.length} missing from public/`);
  for (const a of missingAssets.slice(0, opts.limit || 20)) console.log(`  FAIL  ${a.app}/public${a.ref}  (from ${a.file})`);
  if (envFiles.length) console.log(`\nNot read (may hold secrets), check by hand: ${envFiles.join(", ")}`);
  console.log(`\nResult: ${pass ? "PASS" : "FAIL"}`);
  process.exit(pass ? 0 : 1);
}

function snippet(line, re) {
  re.lastIndex = 0;
  const m = re.exec(line);
  const at = m ? m.index : 0;
  const start = Math.max(0, at - 40);
  const s = line.slice(start, at + 60).trim();
  return (start > 0 ? "..." : "") + s + (at + 60 < line.length ? "..." : "");
}

const opts = parseArgs(process.argv.slice(2));
if (opts.cmd === "map") runMap(opts);
else runCheck(opts);
