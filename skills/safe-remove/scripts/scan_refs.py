#!/usr/bin/env python3
"""Scan a repo for references to removal targets and classify as BLOCKER / RISK / PATCHABLE."""
import argparse, json, os, re, sys
from pathlib import Path

SKIP_DIRS = {'.git', 'node_modules', 'build', 'dist', '.dart_tool', '.next', '__pycache__', '.venv', 'venv', 'target', '.gradle', 'Pods', '.idea', '.cache', 'coverage'}
MAX_BYTES = 2_000_000
CODE_EXTS = {'.js', '.jsx', '.ts', '.tsx', '.mjs', '.cjs', '.py', '.dart', '.go', '.rs', '.java', '.kt', '.swift', '.c', '.cpp', '.h', '.cs', '.rb', '.php', '.vue', '.svelte'}
DOC_EXTS = {'.md', '.mdx', '.txt', '.rst', '.adoc'}
RISK_RE = re.compile(r'(?:\bimport\s*\(|\brequire\s*\(\s*[^\'")\s]|\blocalStorage\b|\bsessionStorage\b|\bAsyncStorage\b|\bSharedPreferences\b|\brouter\.push\s*\(\s*`|\bnavigate\s*\(\s*`)')
CODE_BIND_RE = re.compile(r'(?:\bimport\b|\bexport\b|\bfrom\b|\brequire\s*\(|^skills\s*:|hooks\.json|@\w+/)')


def iter_files(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            p = os.path.join(d, f)
            try:
                if os.path.getsize(p) > MAX_BYTES:
                    continue
                with open(p, 'rb') as fh:
                    b = fh.read()
                if b'\0' in b[:4096]:
                    continue
                yield p, b.decode('utf-8', 'replace').splitlines()
            except OSError:
                continue


def resolve_targets(root: Path, targets: list[str], asset_type: str) -> tuple[list[str], list[str]]:
    target_files: set[str] = set()
    terms: set[str] = set()
    for t in targets:
        if asset_type == 'skill':
            d = root / 'skills' / t
            if d.is_dir():
                for p, _ in iter_files(d):
                    target_files.add(Path(p).resolve().relative_to(root).as_posix())
            terms.update([t, f'/{t}', f'skills/{t}'])
        elif asset_type == 'agent':
            f = root / 'agents' / f'{t}.md'
            if f.is_file():
                target_files.add(f.relative_to(root).as_posix())
            terms.update([t, f'agents/{t}.md'])
        elif asset_type == 'rule':
            for f in (root / 'rules' / f'{t}.md', root / '.claude' / 'rules' / f'{t}.md'):
                if f.is_file():
                    target_files.add(f.relative_to(root).as_posix())
            terms.add(t)
        elif asset_type == 'script':
            for f in (root / 'scripts').glob(f'{t}.*') if (root / 'scripts').is_dir() else []:
                if f.is_file():
                    target_files.add(f.relative_to(root).as_posix())
            terms.add(t)
        else:
            cand = (root / t).resolve() if not Path(t).is_absolute() else Path(t).resolve()
            if cand.is_file():
                rel = cand.relative_to(root).as_posix()
                target_files.add(rel)
                terms.add(cand.stem if cand.stem != 'index' else cand.parent.name)
                terms.add(rel.rsplit('.', 1)[0])
            elif cand.is_dir():
                for p, _ in iter_files(cand):
                    target_files.add(Path(p).resolve().relative_to(root).as_posix())
                terms.add(cand.name)
            else:
                terms.add(t)
    return sorted(target_files), sorted(x for x in terms if x)


def classify_line(rel: str, ln: str) -> str:
    ext = Path(rel).suffix.lower()
    if RISK_RE.search(ln):
        return 'RISK'
    if ext in DOC_EXTS and not CODE_BIND_RE.search(ln):
        return 'PATCHABLE'
    if ext in CODE_EXTS or 'test' in rel.lower() or rel.endswith('hooks.json'):
        return 'BLOCKER'
    return 'PATCHABLE'


def main():
    ap = argparse.ArgumentParser(description='Scan and classify references to removal targets.')
    ap.add_argument('--root', required=True)
    ap.add_argument('--targets', nargs='+', required=True)
    ap.add_argument('--type', default='auto', choices=['auto', 'code', 'skill', 'agent', 'rule', 'script', 'hook'])
    ap.add_argument('--out', default='scan.json')
    a = ap.parse_args()
    root = Path(a.root).resolve()
    target_files, terms = resolve_targets(root, a.targets, a.type)
    target_set = set(target_files)
    pats = [re.compile(r'(?<![A-Za-z0-9_])' + re.escape(t) + r'(?![A-Za-z0-9_])', re.I) for t in terms]
    items = []
    for p, lines in iter_files(root):
        rel = Path(p).resolve().relative_to(root).as_posix()
        if rel in target_set:
            continue
        for i, ln in enumerate(lines, 1):
            if any(rg.search(ln) for rg in pats):
                tier = classify_line(rel, ln)
                items.append({'file': rel, 'line': i, 'tier': tier, 'text': ln.strip()[:160]})
    out_data = {'type': a.type, 'targets': a.targets, 'target_files': target_files, 'terms': terms, 'items': items}
    Path(a.out).write_text(json.dumps(out_data, indent=1), encoding='utf-8')
    counts = {k: sum(1 for x in items if x['tier'] == k) for k in ('BLOCKER', 'RISK', 'PATCHABLE')}
    print(f"targets: {len(target_files)} file(s) | refs: {counts['BLOCKER']} BLOCKER, {counts['RISK']} RISK, {counts['PATCHABLE']} PATCHABLE")
    for x in items[:30]:
        print(f"  [{x['tier']:9}] {x['file']}:{x['line']}  {x['text']}")
    print(f'manifest -> {a.out}')


if __name__ == '__main__':
    main()
