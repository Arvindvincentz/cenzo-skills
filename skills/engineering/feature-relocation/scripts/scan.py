#!/usr/bin/env python3
"""Find every touchpoint for the given feature names before relocating/swapping.

usage: python scan.py --root <repo> --names Workout Nutrition [--out scan.json] [--window 12]

Reports: (1) every hit per name, all text file types; (2) PARALLEL-LIST candidates:
places where 2+ names appear within --window lines (same-order lists, switch cases, nav bars);
(3) index-bound literals (case N, index: N, tabIndex = N, == N, [N]) in files that mention a name.
Case-insensitive. Writes a JSON manifest so verify.py can diff before/after.
"""
import argparse, json, os, re, sys

SKIP_DIRS = {'.git','node_modules','build','dist','.dart_tool','.next','__pycache__','.venv','venv','target','.gradle','Pods','.idea','.cache','coverage'}
MAX_BYTES = 2_000_000
INDEX_RE = re.compile(r'(case\s+\d+\s*:|[iI]ndex\s*[:=]=?\s*\d+|[tT]abIndex\s*[:=]=?\s*\d+|[=!]=\s*\d+\b|\[\s*\d+\s*\]|jumpToPage\(\s*\d+|animateToPage\(\s*\d+|setCurrentIndex\(\s*\d+)')
RISK_RE = re.compile(r'(?:\bimport\s*\(|\brequire\s*\(\s*[^\'")\s]|\blocalStorage\b|\bsessionStorage\b|\bAsyncStorage\b|\bSharedPreferences\b|\brouter\.push\s*\(\s*`|\bnavigate\s*\(\s*`)')

def iter_files(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            p = os.path.join(d, f)
            try:
                if os.path.getsize(p) > MAX_BYTES: continue
                with open(p, 'rb') as fh:
                    b = fh.read()
                if b'\0' in b[:4096]: continue
                yield p, b.decode('utf-8', 'replace').splitlines()
            except OSError:
                continue

def compile_name_pattern(name, substring=False):
    esc = re.escape(name)
    if substring:
        return re.compile(esc, re.I)
    left = r'(?:(?<![A-Za-z0-9])|(?<=[a-z0-9])(?=[A-Z]))' if name and name[0].isalnum() else ''
    right = r'(?:(?![A-Za-z0-9])|(?<=[a-z0-9])(?=[A-Z])|(?=[0-9]))' if name and name[-1].isalnum() else ''
    return re.compile(f'{left}(?i:{esc}){right}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--names', nargs='+', required=True)
    ap.add_argument('--out', default='scan.json')
    ap.add_argument('--window', type=int, default=12)
    ap.add_argument('--substring', action='store_true')
    a = ap.parse_args()
    pats = {n: compile_name_pattern(n, substring=a.substring) for n in a.names}
    hits, parallel, indexes, risks = [], [], [], []
    for p, lines in iter_files(a.root):
        rel = os.path.relpath(p, a.root).replace('\\', '/')
        per_line = {}
        for i, ln in enumerate(lines, 1):
            m = [n for n, r in pats.items() if r.search(ln)]
            if m:
                per_line[i] = m
                for n in m:
                    hits.append({'file': rel, 'line': i, 'name': n, 'text': ln.strip()[:160]})
        if not per_line: continue
        nums = sorted(per_line)
        for idx, i in enumerate(nums):
            found = set(per_line[i])
            for j in nums[idx+1:]:
                if j - i > a.window: break
                found |= set(per_line[j])
            if len(found) >= 2 and not any(p2['file']==rel and abs(p2['line']-i)<=a.window for p2 in parallel):
                parallel.append({'file': rel, 'line': i, 'names': sorted(found)})
        for i, ln in enumerate(lines, 1):
            if INDEX_RE.search(ln):
                near = any(abs(i-k) <= a.window for k in per_line)
                if near:
                    indexes.append({'file': rel, 'line': i, 'text': ln.strip()[:160]})
            if RISK_RE.search(ln):
                risks.append({'file': rel, 'line': i, 'text': ln.strip()[:160]})
    json.dump({'names': a.names, 'hits': hits, 'parallel': parallel, 'indexes': indexes, 'risks': risks}, open(a.out, 'w'), indent=1)
    files = sorted({h['file'] for h in hits})
    print(f'{len(hits)} hits in {len(files)} files; {len(parallel)} parallel-list candidates; {len(indexes)} index-literal lines near a name; {len(risks)} dynamic/state risks')
    print('\n== FILES'); [print(' ', f) for f in files]
    print('\n== PARALLEL-LIST / SAME-ORDER CANDIDATES (review each)')
    for x in parallel: print(f"  {x['file']}:{x['line']}  {x['names']}")
    print('\n== INDEX-BOUND LITERALS NEAR NAMES (review each)')
    for x in indexes: print(f"  {x['file']}:{x['line']}  {x['text']}")
    print('\n== DYNAMIC / PERSISTED-STATE RISKS (review each)')
    for x in risks: print(f"  {x['file']}:{x['line']}  {x['text']}")
    print(f'\nmanifest -> {a.out}')

if __name__ == '__main__':
    main()
