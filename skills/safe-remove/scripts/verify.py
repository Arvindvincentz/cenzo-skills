#!/usr/bin/env python3
"""Baseline & post-removal verification with import_check, typecheckers, and rollback-on-fail."""
import argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import import_check as IC
import ledger as L
import scan_refs as S

ZERO_ERR_RE = re.compile(r'(?:\b(?:0|no)\s+errors?\b|\berrors?\s*[:=]\s*0\b)', re.I)


def count_errors(out):
    return len(re.findall(r'\berror\b', ZERO_ERR_RE.sub('', out), re.I))


def run(cmd, root, timeout):
    try:
        p = subprocess.run(cmd, cwd=root, shell=True, capture_output=True, text=True, timeout=timeout)
        out = p.stdout + p.stderr
        return {'cmd': cmd, 'exit': p.returncode, 'out': out[-20000:], 'errors': count_errors(out)}
    except subprocess.TimeoutExpired:
        return {'cmd': cmd, 'exit': 'TIMEOUT', 'out': '', 'errors': 0}


def git(root, *args):
    try:
        return subprocess.run(['git', *args], cwd=root, capture_output=True, text=True).stdout
    except Exception:
        return ''


def rel_artifacts(root, *paths):
    root_p = Path(root).resolve()
    rels = set()
    for p in paths:
        if not p:
            continue
        try:
            rp = Path(p)
            if not rp.is_absolute():
                rp = root_p / rp
            rels.add(rp.resolve().relative_to(root_p).as_posix())
        except ValueError:
            pass
    return rels


def tail(r, n=4):
    return ' | '.join(r['out'].strip().splitlines()[-n:])[:300]


def baseline(a):
    clean = git(a.root, 'status', '--porcelain').strip() == ''
    cmds = [run(c, a.root, a.timeout) for c in (a.cmd or [])]
    json.dump({'meta': {'clean_tree': clean}, 'cmds': cmds}, open(a.out, 'w', encoding='utf-8'), indent=1)
    print(f'git tree clean at baseline: {clean}' + ('' if clean else '  (rollback will be refused)'))
    for r in cmds:
        print(f"[{'ok' if r['exit'] == 0 else 'FAILS'}] exit={r['exit']} errors~{r['errors']}  {r['cmd']}")
    print('baseline ->', a.out)


def rollback(a, base):
    if not base.get('meta', {}).get('clean_tree'):
        return 'ROLLBACK REFUSED: baseline tree was not clean.'
    if subprocess.run(['git', 'rev-parse', '--verify', 'HEAD'], cwd=a.root, capture_output=True).returncode == 0:
        git(a.root, 'reset', '--hard', 'HEAD')
    else:
        git(a.root, 'checkout', '--', '.')
    git(a.root, 'clean', '-fd')
    return 'ROLLED BACK tracked, staged, and untracked changes.'


def check(a):
    problems, notes = [], []
    base = json.load(open(a.base, encoding='utf-8')) if a.base else {'meta': {}, 'cmds': []}
    bmap = {b['cmd']: b for b in base.get('cmds', [])}
    ran_cmds = list(a.cmd or list(bmap))
    for c in ran_cmds:
        r, b = run(c, a.root, a.timeout), bmap.get(c)
        if r['exit'] == 0:
            notes.append(f'PASS  {c}')
        elif b and b['exit'] != 0:
            notes.append(f'PRE-EXISTING FAIL (baseline exit {b["exit"]})  {c}')
            if r['errors'] > b['errors']:
                problems.append(f'{c}: errors increased {b["errors"]} -> {r["errors"]}')
        else:
            problems.append(f'{c}: exit={r["exit"]} (baseline passed). {tail(r)}')

    if not a.no_import_check:
        imp_errs = IC.check_imports(a.root)
        if imp_errs:
            problems.append(f'unresolved imports ({len(imp_errs)}): ' + '; '.join(imp_errs[:5]))
        else:
            notes.append('import_check: 0 unresolved imports')

    if not a.no_auto_typecheck:
        root_p = Path(a.root)
        tcs = []
        if (root_p / 'tsconfig.json').exists() and (shutil.which('tsc') or shutil.which('npx')):
            tcs.append('npx tsc --noEmit' if shutil.which('npx') else 'tsc --noEmit')
        if (root_p / 'pubspec.yaml').exists() and shutil.which('dart'):
            tcs.append('dart analyze')
        if ((root_p / 'pyrightconfig.json').exists() or ((root_p / 'pyproject.toml').exists() and 'pyright' in (root_p / 'pyproject.toml').read_text(encoding='utf-8', errors='ignore'))) and shutil.which('pyright'):
            tcs.append('pyright')
        for tc in tcs:
            if any(tc in c or ('tsc' in tc and 'tsc' in c) for c in ran_cmds):
                continue
            tr = run(tc, a.root, a.timeout)
            if tr['exit'] == 0:
                notes.append(f'AUTO-TYPECHECK PASS  {tc}')
            else:
                problems.append(f'auto-typecheck failed ({tc}, exit={tr["exit"]}): {tail(tr)}')

    ignore_paths = rel_artifacts(a.root, a.base, a.scan, a.ledger)
    for old in (a.old or []):
        left = []
        for p, lines in S.iter_files(a.root):
            rel = Path(p).resolve().relative_to(Path(a.root).resolve()).as_posix()
            if rel in ignore_paths:
                continue
            for i, ln in enumerate(lines, 1):
                if old in ln:
                    left.append(f'{rel}:{i}: {ln.strip()[:80]}')
        if left:
            problems.append(f'residual reference "{old}" still present: ' + '; '.join(left[:5]))
        else:
            notes.append(f'residual reference "{old}": 0 remaining')

    if a.ledger:
        d = json.load(open(a.ledger, encoding='utf-8'))['items']
        pend = [f"{i['file']}:{i['line']}" for i in d if i['status'] in ('pending', 'human')]
        stale = [f"{i['file']}:{i['line']}" for i in L.find_stale_no_change(d, a.root)]
        if pend:
            problems.append(f'ledger incomplete ({len(pend)} pending/human): ' + ', '.join(pend[:8]))
        elif stale:
            problems.append(f'ledger has stale no-change items ({len(stale)}): ' + ', '.join(stale[:8]))
        else:
            notes.append(f'ledger complete ({len(d)} items decided)')
    else:
        problems.append('no --ledger given: removal review is not enforced.')

    print('\n'.join(notes))
    if problems:
        print('\nFAIL:')
        for p in problems:
            print(' -', p)
        if a.rollback_on_fail:
            print('\n' + rollback(a, base))
        sys.exit(1)
    print('\nPASS: removal verified.')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['baseline', 'check'])
    ap.add_argument('--root', required=True)
    ap.add_argument('--cmd', action='append')
    ap.add_argument('--out', default='base.json')
    ap.add_argument('--base')
    ap.add_argument('--scan')
    ap.add_argument('--ledger')
    ap.add_argument('--old', nargs='*')
    ap.add_argument('--no-import-check', action='store_true')
    ap.add_argument('--no-auto-typecheck', action='store_true')
    ap.add_argument('--rollback-on-fail', action='store_true')
    ap.add_argument('--timeout', type=int, default=900)
    a = ap.parse_args()
    (baseline if a.mode == 'baseline' else check)(a)


if __name__ == '__main__':
    main()
