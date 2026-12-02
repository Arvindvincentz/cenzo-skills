#!/usr/bin/env node
/**
 * icon-manager.mjs
 * Zero-dependency CLI to scan/extract project icons (local files, inline <svg>,
 * and icon-library imports), audit usage counts & exact paths, replace icons
 * in place, and optionally commit/push via git.
 */

import { execFileSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';

const DEFAULT_ICON_EXTS = ['.svg', '.png', '.webp', '.ico'];
const DEFAULT_IGNORE_DIRS = new Set([
  'node_modules',
  '.git',
  '.hg',
  '.svn',
  'dist',
  'build',
  '.next',
  '.nuxt',
  'out',
  'coverage',
  '.turbo',
  '.cache',
]);
const SOURCE_EXTS = new Set([
  '.js', '.jsx', '.ts', '.tsx', '.mjs', '.cjs',
  '.vue', '.svelte', '.html', '.htm',
  '.css', '.scss', '.sass', '.less',
  '.dart', '.py', '.json', '.md', '.mdx', '.yaml', '.yml',
]);
const INLINE_SVG_EXTS = new Set(['.js', '.jsx', '.ts', '.tsx', '.vue', '.svelte', '.html', '.htm']);
const ICON_PACKAGES = [
  'lucide-react',
  'react-icons',
  '@heroicons/react',
  '@mui/icons-material',
  '@tabler/icons-react',
  'tabler-icons-react',
  '@phosphor-icons/react',
  'phosphor-react',
  'react-feather',
];

function toPosix(p) {
  return p.split(path.sep).join('/');
}

function escapeRegex(str) {
  return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function parseArgs(argv) {
  const [command, ...rest] = argv;
  const flags = {};
  for (let i = 0; i < rest.length; i++) {
    const token = rest[i];
    if (!token.startsWith('--')) continue;
    const key = token.slice(2);
    const next = rest[i + 1];
    if (next === undefined || next.startsWith('--')) {
      flags[key] = true;
    } else {
      flags[key] = next;
      i++;
    }
  }
  return { command, flags };
}

function walkDir(dir, ignoreDirs, onFile) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (ignoreDirs.has(entry.name)) continue;
      walkDir(fullPath, ignoreDirs, onFile);
    } else if (entry.isFile()) {
      onFile(fullPath);
    }
  }
}

function collectProjectFiles(rootDir, iconExts, extraIgnoreDirs, outDirAbs) {
  const ignoreDirs = new Set([...DEFAULT_IGNORE_DIRS, ...extraIgnoreDirs]);
  const outRel = outDirAbs ? toPosix(path.relative(rootDir, outDirAbs)) : '';
  const icons = [];
  const sources = [];

  walkDir(rootDir, ignoreDirs, (absPath) => {
    if (outDirAbs && (absPath === outDirAbs || absPath.startsWith(outDirAbs + path.sep))) {
      return;
    }
    const relPath = toPosix(path.relative(rootDir, absPath));
    if (outRel && !outRel.startsWith('..') && (relPath === outRel || relPath.startsWith(outRel + '/'))) {
      return;
    }
    const ext = path.extname(absPath).toLowerCase();
    if (iconExts.has(ext)) {
      const stat = fs.statSync(absPath);
      icons.push({
        name: path.basename(absPath),
        ext,
        absPath,
        relPath,
        sizeBytes: stat.size,
      });
    } else if (SOURCE_EXTS.has(ext)) {
      sources.push({ absPath, relPath, ext });
    }
  });

  icons.sort((a, b) => a.relPath.localeCompare(b.relPath));
  sources.sort((a, b) => a.relPath.localeCompare(b.relPath));
  return { icons, sources };
}

function findLineMatches(line, icon, allIconsWithSameName) {
  const basePattern = new RegExp(
    `(?:^|[/"'\`(=\\s])${escapeRegex(icon.name)}(?=$|[?"'#)\`"'\\s,;])`,
    'g',
  );
  const matches = [];
  let m;
  while ((m = basePattern.exec(line)) !== null) {
    if (allIconsWithSameName.length === 1) {
      matches.push(m[0].trim());
      continue;
    }
    let matchedSpecific = false;
    let anotherSpecificMatched = false;

    for (const candidate of allIconsWithSameName) {
      const candSegs = candidate.relPath.split('/');
      const suffix = candSegs.slice(Math.max(0, candSegs.length - 2)).join('/');
      if (line.includes(candidate.relPath) || line.includes(suffix)) {
        if (candidate.relPath === icon.relPath) matchedSpecific = true;
        else anotherSpecificMatched = true;
      }
    }

    if (matchedSpecific || !anotherSpecificMatched) {
      matches.push(m[0].trim());
    }
  }
  return matches;
}

function auditFileIconUsages(icons, sources) {
  const byName = new Map();
  for (const icon of icons) {
    if (!byName.has(icon.name)) byName.set(icon.name, []);
    byName.get(icon.name).push(icon);
  }

  const usagesByRelPath = new Map(icons.map((ic) => [ic.relPath, []]));

  for (const src of sources) {
    let content;
    try {
      content = fs.readFileSync(src.absPath, 'utf8');
    } catch {
      continue;
    }
    const lines = content.split(/\r?\n/);
    for (let idx = 0; idx < lines.length; idx++) {
      const line = lines[idx];
      for (const icon of icons) {
        const sameNameGroup = byName.get(icon.name) || [icon];
        const hits = findLineMatches(line, icon, sameNameGroup);
        for (const hit of hits) {
          usagesByRelPath.get(icon.relPath).push({
            file: src.relPath,
            line: idx + 1,
            match: hit,
            snippet: line.trim().slice(0, 140),
          });
        }
      }
    }
  }

  return usagesByRelPath;
}

function scanInlineSvgs(sources) {
  const groups = new Map();
  const svgRegex = /<svg\b[^>]*>[\s\S]*?<\/svg>/gi;

  for (const src of sources) {
    if (!INLINE_SVG_EXTS.has(src.ext)) continue;
    let content;
    try {
      content = fs.readFileSync(src.absPath, 'utf8');
    } catch {
      continue;
    }
    let m;
    svgRegex.lastIndex = 0;
    while ((m = svgRegex.exec(content)) !== null) {
      const rawSvg = m[0];
      const normalized = rawSvg.replace(/\s+/g, ' ').trim();
      const hash = crypto.createHash('sha1').update(normalized).digest('hex').slice(0, 8);
      const lineNum = content.slice(0, m.index).split(/\r?\n/).length;

      if (!groups.has(hash)) {
        groups.set(hash, {
          hash,
          rawSvg,
          locations: [],
        });
      }
      groups.get(hash).locations.push({
        file: src.relPath,
        line: lineNum,
        match: `<svg#${hash}>`,
        snippet: normalized.slice(0, 140),
      });
    }
  }

  return Array.from(groups.values());
}

function isIconPackage(pkgName) {
  return ICON_PACKAGES.some((p) => pkgName === p || pkgName.startsWith(`${p}/`));
}

function scanLibraryIcons(sources) {
  const records = new Map();
  const importRegex = /import\s+(?:(\{[^}]+\})|([A-Za-z0-9_$]+))\s+from\s+['"]([^'"]+)['"]/g;
  const flutterIconRegex = /\bIcons\.([a-zA-Z0-9_]+)\b/g;

  for (const src of sources) {
    let content;
    try {
      content = fs.readFileSync(src.absPath, 'utf8');
    } catch {
      continue;
    }
    const lines = content.split(/\r?\n/);

    // 1. JS/TS icon package imports
    let m;
    importRegex.lastIndex = 0;
    while ((m = importRegex.exec(content)) !== null) {
      const namedGroup = m[1];
      const defaultName = m[2];
      const pkgName = m[3];
      if (!isIconPackage(pkgName)) continue;

      const importedSymbols = [];
      if (namedGroup) {
        const inner = namedGroup.slice(1, -1);
        for (const part of inner.split(',')) {
          const cleaned = part.trim();
          if (!cleaned) continue;
          const aliasSplit = cleaned.split(/\s+as\s+/);
          const origName = aliasSplit[0].trim();
          const localName = (aliasSplit[1] || aliasSplit[0]).trim();
          importedSymbols.push({ origName, localName });
        }
      } else if (defaultName) {
        importedSymbols.push({ origName: defaultName, localName: defaultName });
      }

      for (const sym of importedSymbols) {
        const key = `${pkgName}::${sym.origName}`;
        if (!records.has(key)) {
          records.set(key, {
            type: 'library',
            name: sym.origName,
            package: pkgName,
            localNames: new Set(),
            usages: [],
          });
        }
        records.get(key).localNames.add(sym.localName);
      }
    }

    // 2. Flutter Icons.<name>
    if (src.ext === '.dart') {
      for (let idx = 0; idx < lines.length; idx++) {
        const line = lines[idx];
        flutterIconRegex.lastIndex = 0;
        let fm;
        while ((fm = flutterIconRegex.exec(line)) !== null) {
          const iconName = fm[1];
          const key = `flutter::Icons.${iconName}`;
          if (!records.has(key)) {
            records.set(key, {
              type: 'library',
              name: `Icons.${iconName}`,
              package: 'flutter/material',
              localNames: new Set(),
              usages: [],
            });
          }
          records.get(key).usages.push({
            file: src.relPath,
            line: idx + 1,
            match: `Icons.${iconName}`,
            snippet: line.trim().slice(0, 140),
          });
        }
      }
    }
  }

  // Count usages of JS/TS imported icon symbols across all source files
  for (const rec of records.values()) {
    if (rec.package === 'flutter/material') continue;
    for (const localName of rec.localNames) {
      const symPattern = new RegExp(`(?<![A-Za-z0-9_$])${escapeRegex(localName)}(?![A-Za-z0-9_$])`);
      for (const src of sources) {
        if (src.ext === '.dart') continue;
        let content;
        try {
          content = fs.readFileSync(src.absPath, 'utf8');
        } catch {
          continue;
        }
        const lines = content.split(/\r?\n/);
        for (let idx = 0; idx < lines.length; idx++) {
          const line = lines[idx];
          if (/^\s*import\s+/.test(line)) continue;
          if (symPattern.test(line)) {
            rec.usages.push({
              file: src.relPath,
              line: idx + 1,
              match: localName,
              snippet: line.trim().slice(0, 140),
            });
          }
        }
      }
    }
  }

  return Array.from(records.values())
    .map(({ localNames, ...rest }) => ({
      ...rest,
      usageCount: rest.usages.length,
    }))
    .sort((a, b) => a.name.localeCompare(b.name));
}

function extractIcons(icons, inlineGroups, outDirAbs, rootDir) {
  const filesDir = path.join(outDirAbs, 'files');
  fs.mkdirSync(filesDir, { recursive: true });

  const nameCounts = new Map();
  for (const icon of icons) {
    nameCounts.set(icon.name, (nameCounts.get(icon.name) || 0) + 1);
  }

  const fileRecords = icons.map((icon) => {
    const isDuplicate = (nameCounts.get(icon.name) || 0) > 1;
    const extractedName = isDuplicate ? icon.relPath.replace(/\//g, '__') : icon.name;
    const extractedAbs = path.join(filesDir, extractedName);
    fs.copyFileSync(icon.absPath, extractedAbs);
    return {
      ...icon,
      extractedName,
      extractedRel: toPosix(path.relative(rootDir, extractedAbs)),
    };
  });

  const inlineRecords = inlineGroups.map((grp) => {
    const firstLoc = grp.locations[0];
    const safeFile = firstLoc.file.replace(/\//g, '__');
    const extractedName = `inline__${safeFile}__L${firstLoc.line}__${grp.hash}.svg`;
    const extractedAbs = path.join(filesDir, extractedName);
    fs.writeFileSync(extractedAbs, grp.rawSvg, 'utf8');
    return {
      type: 'inline-svg',
      name: extractedName,
      hash: grp.hash,
      originalPath: `${firstLoc.file}:${firstLoc.line}`,
      extractedName,
      extractedPath: toPosix(path.relative(rootDir, extractedAbs)),
      usageCount: grp.locations.length,
      usages: grp.locations,
    };
  });

  return { fileRecords, inlineRecords };
}

function buildMarkdownManifest(allRecords, totalUsages, rootDir, outDirAbs) {
  const lines = [
    '# Icon Manager Manifest',
    '',
    `- **Project Root:** \`${toPosix(rootDir)}\``,
    `- **Extracted Folder:** \`${toPosix(path.join(outDirAbs, 'files'))}\``,
    `- **Total Icons:** ${allRecords.length}`,
    `- **Total Usages:** ${totalUsages}`,
    '',
    '## Summary',
    '',
    '| Type | Icon Name | Source / Package | Extracted File | Times Used |',
    '|---|---|---|---|---:|',
  ];

  for (const r of allRecords) {
    const srcCol = r.type === 'library' ? r.package : r.originalPath;
    const extCol = r.extractedName || '—';
    lines.push(`| ${r.type} | \`${r.name}\` | \`${srcCol}\` | \`${extCol}\` | ${r.usageCount} |`);
  }

  lines.push('', '## Exact Usage Locations', '');
  for (const r of allRecords) {
    const heading = r.type === 'library' ? `${r.name} (${r.package})` : r.originalPath;
    lines.push(`### \`${heading}\` (${r.usageCount} ${r.usageCount === 1 ? 'usage' : 'usages'})`);
    if (r.usages.length === 0) {
      lines.push('- *Unused (0 references found in scanned source files)*');
    } else {
      for (const u of r.usages) {
        lines.push(`- \`${u.file}:${u.line}\` — \`${u.snippet}\``);
      }
    }
    lines.push('');
  }

  return lines.join('\n');
}

function handleScan(flags) {
  const rootDir = path.resolve(flags.root || process.cwd());
  if (!fs.existsSync(rootDir)) {
    console.error(`Error: root directory not found: ${rootDir}`);
    process.exit(1);
  }

  const outDirAbs = path.resolve(flags.out || path.join(rootDir, 'extracted-icons'));
  const iconExts = new Set(
    (flags.ext ? String(flags.ext).split(',') : DEFAULT_ICON_EXTS)
      .map((e) => (e.trim().startsWith('.') ? e.trim().toLowerCase() : `.${e.trim().toLowerCase()}`))
      .filter(Boolean),
  );
  const extraIgnoreDirs = flags.ignore
    ? String(flags.ignore).split(',').map((s) => s.trim()).filter(Boolean)
    : [];

  const { icons, sources } = collectProjectFiles(rootDir, iconExts, extraIgnoreDirs, outDirAbs);
  const usagesMap = auditFileIconUsages(icons, sources);
  const inlineGroups = flags['no-inline'] ? [] : scanInlineSvgs(sources);
  const libraryRecords = flags['no-library'] ? [] : scanLibraryIcons(sources);
  const { fileRecords, inlineRecords } = extractIcons(icons, inlineGroups, outDirAbs, rootDir);

  let totalUsages = 0;
  const localRecords = fileRecords.map((ic) => {
    const usages = usagesMap.get(ic.relPath) || [];
    totalUsages += usages.length;
    return {
      type: 'file',
      name: ic.name,
      ext: ic.ext,
      sizeBytes: ic.sizeBytes,
      originalPath: ic.relPath,
      extractedName: ic.extractedName,
      extractedPath: ic.extractedRel,
      usageCount: usages.length,
      usages,
    };
  });

  for (const r of inlineRecords) totalUsages += r.usageCount;
  for (const r of libraryRecords) totalUsages += r.usageCount;

  const allRecords = [...localRecords, ...inlineRecords, ...libraryRecords];

  const manifestJson = {
    root: toPosix(rootDir),
    outputDir: toPosix(outDirAbs),
    totalIcons: allRecords.length,
    totalUsages,
    countsByType: {
      file: localRecords.length,
      inlineSvg: inlineRecords.length,
      library: libraryRecords.length,
    },
    icons: allRecords,
  };

  fs.mkdirSync(outDirAbs, { recursive: true });
  const jsonPath = path.join(outDirAbs, 'icons-manifest.json');
  const mdPath = path.join(outDirAbs, 'icons-manifest.md');
  fs.writeFileSync(jsonPath, JSON.stringify(manifestJson, null, 2), 'utf8');
  fs.writeFileSync(mdPath, buildMarkdownManifest(allRecords, totalUsages, rootDir, outDirAbs), 'utf8');

  console.log(`Scanned: ${toPosix(rootDir)}`);
  console.log(
    `Total icons: ${allRecords.length} (files: ${localRecords.length}, inline-svg: ${inlineRecords.length}, library: ${libraryRecords.length}) | Total usages: ${totalUsages}`,
  );
  console.log(`Extracted files: ${toPosix(path.join(outDirAbs, 'files'))}`);
  console.log(`Manifest (MD): ${toPosix(mdPath)}`);
  console.log(`Manifest (JSON): ${toPosix(jsonPath)}`);
}

function resolveTargetIcon(icons, target) {
  const normTarget = toPosix(target).replace(/^\.\//, '');
  const exact = icons.find((ic) => ic.relPath === normTarget);
  if (exact) return exact;

  const byBase = icons.filter((ic) => ic.name === normTarget);
  if (byBase.length === 1) return byBase[0];
  if (byBase.length > 1) {
    console.error(`Error: "${target}" matches multiple icons. Specify the exact path:`);
    for (const m of byBase) console.error(`  - ${m.relPath}`);
    process.exit(1);
  }
  return null;
}

function replaceReferencesInSources(sources, oldStr, newStr, isSymbol, dryRun) {
  const pattern = isSymbol
    ? new RegExp(`(?<![A-Za-z0-9_$])${escapeRegex(oldStr)}(?![A-Za-z0-9_$])`, 'g')
    : new RegExp(`(?<=^|[/"'\`(=\\s])${escapeRegex(oldStr)}(?=$|[?"'#)\`"'\\s,;])`, 'g');

  const edits = [];
  for (const src of sources) {
    let content;
    try {
      content = fs.readFileSync(src.absPath, 'utf8');
    } catch {
      continue;
    }
    const lines = content.split(/\r?\n/);
    let fileChanged = false;
    const newLines = lines.map((line, idx) => {
      if (!pattern.test(line)) return line;
      pattern.lastIndex = 0;
      const updated = line.replace(pattern, newStr);
      if (updated !== line) {
        fileChanged = true;
        edits.push({ file: src.relPath, line: idx + 1, before: line.trim(), after: updated.trim() });
      }
      return updated;
    });

    if (fileChanged && !dryRun) {
      fs.writeFileSync(src.absPath, newLines.join('\n'), 'utf8');
    }
  }
  return edits;
}

function replaceInlineSvgAtLocation(rootDir, targetSpec, newSvgAbs, dryRun) {
  const lastColon = targetSpec.lastIndexOf(':');
  if (lastColon === -1) {
    console.error('Error: inline mode requires --target "<relative-file>:<line>"');
    process.exit(1);
  }
  const relFile = toPosix(targetSpec.slice(0, lastColon)).replace(/^\.\//, '');
  const targetLine = Number(targetSpec.slice(lastColon + 1));
  const absFile = path.resolve(rootDir, relFile);

  if (!fs.existsSync(absFile)) {
    console.error(`Error: source file not found: ${absFile}`);
    process.exit(1);
  }

  const newSvg = fs.readFileSync(newSvgAbs, 'utf8').trim();
  const content = fs.readFileSync(absFile, 'utf8');
  const svgRegex = /<svg\b[^>]*>[\s\S]*?<\/svg>/gi;
  let m;
  let replaced = false;

  while ((m = svgRegex.exec(content)) !== null) {
    const lineNum = content.slice(0, m.index).split(/\r?\n/).length;
    if (lineNum === targetLine) {
      const updated = content.slice(0, m.index) + newSvg + content.slice(m.index + m[0].length);
      console.log(`${dryRun ? '[DRY-RUN] ' : ''}Replace inline <svg> at ${relFile}:${targetLine}`);
      if (!dryRun) {
        fs.writeFileSync(absFile, updated, 'utf8');
      }
      replaced = true;
      break;
    }
  }

  if (!replaced) {
    console.error(`Error: no <svg> block starting at ${relFile}:${targetLine}`);
    process.exit(1);
  }
}

function runGitActions(rootDir, flags, dryRun) {
  const doCommit = Boolean(flags['git-commit']) || Boolean(flags['git-push']);
  const doPush = Boolean(flags['git-push']);
  if (!doCommit) return;

  const msg = flags.message ? String(flags.message) : 'chore(icons): update icons via icon-manager';
  if (dryRun) {
    console.log(`[DRY-RUN] git add -A`);
    console.log(`[DRY-RUN] git commit -m "${msg}"`);
    if (doPush) console.log(`[DRY-RUN] git push`);
    return;
  }

  execFileSync('git', ['add', '-A'], { cwd: rootDir, stdio: 'inherit' });
  execFileSync('git', ['commit', '-m', msg], { cwd: rootDir, stdio: 'inherit' });
  if (doPush) {
    execFileSync('git', ['push'], { cwd: rootDir, stdio: 'inherit' });
  }
}

function handleReplace(flags) {
  const rootDir = path.resolve(flags.root || process.cwd());
  const target = flags.target;
  const replacement = flags.with;
  const dryRun = Boolean(flags['dry-run']);
  const renameFile = Boolean(flags.rename);

  if (!target || !replacement) {
    console.error('Error: --target and --with are required for replace.');
    process.exit(1);
  }

  const { icons, sources } = collectProjectFiles(rootDir, new Set(DEFAULT_ICON_EXTS), [], null);
  const replacementAbs = path.resolve(String(replacement));
  const replacementExists = fs.existsSync(replacementAbs) && fs.statSync(replacementAbs).isFile();

  let mode = flags.mode ? String(flags.mode).toLowerCase() : 'auto';
  if (mode === 'auto') {
    if (String(target).includes(':') && replacementExists) mode = 'inline';
    else mode = replacementExists ? 'file' : 'symbol';
  }

  console.log(`${dryRun ? '[DRY-RUN] ' : ''}Mode: ${mode}`);

  if (mode === 'inline') {
    if (!replacementExists) {
      console.error(`Error: replacement SVG file not found: ${replacementAbs}`);
      process.exit(1);
    }
    replaceInlineSvgAtLocation(rootDir, String(target), replacementAbs, dryRun);
  }

  if (mode === 'file' || mode === 'both') {
    if (!replacementExists) {
      console.error(`Error: replacement file does not exist: ${replacementAbs}`);
      process.exit(1);
    }
    const targetIcon = resolveTargetIcon(icons, String(target));
    if (!targetIcon) {
      console.error(`Error: target icon not found in project: ${target}`);
      process.exit(1);
    }

    const newBase = path.basename(replacementAbs);
    const shouldRename = renameFile && newBase !== targetIcon.name;
    const destAbs = shouldRename
      ? path.join(path.dirname(targetIcon.absPath), newBase)
      : targetIcon.absPath;

    console.log(`${dryRun ? '[DRY-RUN] ' : ''}Copy: ${toPosix(replacementAbs)} -> ${toPosix(path.relative(rootDir, destAbs))}`);
    if (!dryRun) {
      fs.copyFileSync(replacementAbs, destAbs);
      if (shouldRename && destAbs !== targetIcon.absPath) {
        fs.unlinkSync(targetIcon.absPath);
      }
    }

    if (shouldRename) {
      const edits = replaceReferencesInSources(sources, targetIcon.name, newBase, false, dryRun);
      console.log(`${dryRun ? '[DRY-RUN] ' : ''}Updated ${edits.length} path reference(s):`);
      for (const e of edits) console.log(`  - ${e.file}:${e.line}`);
    }
  }

  if (mode === 'symbol' || mode === 'both') {
    const symFrom = flags['symbol-from'] ? String(flags['symbol-from']) : String(target);
    const symTo = flags['symbol-to'] ? String(flags['symbol-to']) : String(replacement);
    const edits = replaceReferencesInSources(sources, symFrom, symTo, true, dryRun);
    console.log(`${dryRun ? '[DRY-RUN] ' : ''}Symbol "${symFrom}" -> "${symTo}": ${edits.length} line(s) matched`);
    for (const e of edits) {
      console.log(`  - ${e.file}:${e.line}: ${e.before}  ==>  ${e.after}`);
    }
  }

  runGitActions(rootDir, flags, dryRun);
}

function main() {
  const { command, flags } = parseArgs(process.argv.slice(2));
  if (command === 'scan') {
    handleScan(flags);
  } else if (command === 'replace') {
    handleReplace(flags);
  } else {
    console.error('Usage: icon-manager.mjs <scan|replace> [options]');
    process.exit(1);
  }
}

main();
