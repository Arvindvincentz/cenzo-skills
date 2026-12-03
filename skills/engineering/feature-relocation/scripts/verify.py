#!/usr/bin/env python3
"""Evidence-based verification with behavior probes and optional auto-rollback.

  python verify.py baseline --root R --cmd "npm run build" --cmd "npm test" \
        --probe "node tools/print-nav.js" --probe "curl -s localhost:3000/routes" --out base.json
  python verify.py check --root R --base base.json --scan scan.json --names A B \
        --old "old/path" --expect-files f1 f2 [--allow-probe-change 0] [--rollback-on-fail]

--cmd    gate commands: exit code must not get worse than baseline.
--probe  CHARACTERIZATION commands: any command whose stdout describes behavior (print the nav
         order, list routes, dump a widget tree, run a UI test that prints titles, hit URLs,
         take a text snapshot). Output is stored at baseline and compared exactly after the move.
         Any difference is a FAIL unless its index is in --allow-probe-change; allowed diffs are
         printed so you can confirm they are EXACTLY the intended change and nothing else.
--rollback-on-fail  on FAIL, revert tracked changes (git checkout -- .). Refused unless the
         baseline recorded a clean git tree (so no user work can be lost).
Exit 1 on FAIL. PASS only means the static + probed behavior matched; untested behavior is unknown.
"""
import argparse, difflib, json, os, re, shutil, subprocess, sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

ZERO_ERR_RE = re.compile(r'(?:\b(?:0|no)\s+errors?\b|\berrors?\s*[:=]\s*0\b)', re.I)

def count_errors(out):
    cleaned = ZERO_ERR_RE.sub('', out)
    return len(re.findall(r'\berror\b', cleaned, re.I))

def run(cmd, root, timeout):
    try:
        p = subprocess.run(cmd, cwd=root, shell=True, capture_output=True, text=True, timeout=timeout)
        out = p.stdout + p.stderr
        return {'cmd': cmd, 'exit': p.returncode, 'stdout': p.stdout[-20000:], 'out': out[-20000:], 'errors': count_errors(out)}
    except subprocess.TimeoutExpired:
        return {'cmd': cmd, 'exit': 'TIMEOUT', 'stdout': '', 'out': '', 'errors': 0}

def git(root, *args):
    try:
        return subprocess.run(['git', *args], cwd=root, capture_output=True, text=True).stdout
    except Exception:
        return ''

def rel_artifacts(root, *paths):
    root_p = Path(root).resolve()
    rels = set()
    for p in paths:
        if not p: continue
        try:
            rp = Path(p)
            if not rp.is_absolute(): rp = root_p / rp
            rels.add(rp.resolve().relative_to(root_p).as_posix())
        except ValueError:
            pass
    return rels

def changed_files(root, ignore=()):
    ign = set(ignore)
    files = set()
    for args in (('diff', '--name-only'), ('diff', '--cached', '--name-only'), ('ls-files', '--others', '--exclude-standard')):
        for ln in git(root, *args).splitlines():
            ln = ln.strip().replace('\\', '/')
            if ln and ln not in ign: files.add(ln)
    return sorted(files)

def _numstat_filtered(raw, ignore):
    lines = []
    for ln in raw.splitlines():
        parts = ln.split('\t')
        if len(parts) >= 3 and parts[-1].strip().replace('\\', '/') in ignore:
            continue
        lines.append(ln)
    return '\n'.join(lines)

def has_eol_churn(root, ignore=()):
    ign = set(ignore)
    for extra in ((), ('--cached',)):
        a = _numstat_filtered(git(root, 'diff', *extra, '--numstat'), ign)
        b = _numstat_filtered(git(root, 'diff', *extra, '--ignore-space-at-eol', '--numstat'), ign)
        if a != b: return True
    for rel in git(root, 'ls-files', '--others', '--exclude-standard').splitlines():
        rel_norm = rel.strip().replace('\\', '/')
        if not rel_norm or rel_norm in ign: continue
        fp = os.path.join(root, rel_norm)
        try:
            raw = open(fp, 'rb').read()
        except OSError:
            continue
        if b'\x00' in raw: continue
        if b'\r\n' in raw and b'\n' in raw.replace(b'\r\n', b''): return True
    return False

def norm(t):
    return '\n'.join(l.rstrip() for l in t.replace('\r\n', '\n').strip().split('\n'))

def tail(r, n=4):
    return ' | '.join(r['out'].strip().splitlines()[-n:])[:300]

def baseline(a):
    clean = git(a.root, 'status', '--porcelain').strip() == ''
    cmds = [run(c, a.root, a.timeout) for c in (a.cmd or [])]
    probes = [run(c, a.root, a.timeout) for c in (a.probe or [])]
    json.dump({'meta': {'clean_tree': clean}, 'cmds': cmds, 'probes': probes}, open(a.out, 'w'), indent=1)
    print(f'git tree clean at baseline: {clean}' + ('' if clean else '  (rollback will be refused; commit/stash first)'))
    for r in cmds:
        print(f"[{'ok' if r['exit'] == 0 else 'FAILS'}] exit={r['exit']} errors~{r['errors']}  {r['cmd']}")
        if r['exit'] != 0: print('     tail:', tail(r))
        if r['errors'] > 100: print('     WARNING: hundreds of errors -> baseline likely broken (missing deps/generated files). Fix env first.')
    probe_fails = []
    for i, r in enumerate(probes):
        empty = not r.get('stdout', r['out']).strip()
        ok = r['exit'] == 0 and (a.allow_empty_probe or not empty)
        flag = 'captured' if ok else 'EMPTY/FAILED (probe is useless, fix it)'
        print(f"[probe {i}] {flag} exit={r['exit']} lines={len(r['out'].splitlines())}  {r['cmd']}")
        if not ok:
            probe_fails.append(f"probe {i} {'failed' if r['exit'] != 0 else 'produced empty stdout'}: {r['cmd']}")
    print('baseline ->', a.out)
    if probe_fails:
        print('\nFAIL:'); [print(' -', p) for p in probe_fails]
        sys.exit(1)

def rollback(a, base):
    if not base.get('meta', {}).get('clean_tree'):
        return 'ROLLBACK REFUSED: baseline tree was not clean; revert manually.'
    if subprocess.run(['git', 'rev-parse', '--verify', 'HEAD'], cwd=a.root, capture_output=True).returncode == 0:
        git(a.root, 'reset', '--hard', 'HEAD')
    else:
        git(a.root, 'checkout', '--', '.')
    git(a.root, 'clean', '-fd')
    left = git(a.root, 'status', '--porcelain').strip()
    return 'ROLLED BACK tracked, staged, and untracked changes.' + (f' Remaining:\n{left}' if left else '')

def check(a):
    problems, notes = [], []
    base = json.load(open(a.base)) if a.base else {'meta': {}, 'cmds': [], 'probes': []}
    bmap = {b['cmd']: b for b in base.get('cmds', [])}
    ran_cmds = list(a.cmd or list(bmap))
    for c in ran_cmds:
        r, b = run(c, a.root, a.timeout), bmap.get(c)
        if r['exit'] == 0: notes.append(f'PASS  {c}')
        elif b and b['exit'] != 0:
            notes.append(f'PRE-EXISTING FAIL (baseline exit {b["exit"]})  {c}')
            if r['errors'] > b['errors']: problems.append(f'{c}: errors increased {b["errors"]} -> {r["errors"]}')
        else: problems.append(f'{c}: now exit={r["exit"]} (baseline passed). {tail(r)}')
    allow = set(a.allow_probe_change or [])
    for i, b in enumerate(base.get('probes', [])):
        r = run(b['cmd'], a.root, a.timeout)
        if r['exit'] != 0:
            problems.append(f'probe {i} failed (exit {r["exit"]}): {b["cmd"]}  {tail(r)}'); continue
        if not a.allow_empty_probe and not r.get('stdout', r['out']).strip():
            problems.append(f'probe {i} produced empty stdout: {b["cmd"]}'); continue
        if norm(r['out']) == norm(b['out']):
            if i in allow: problems.append(f'probe {i} was expected to change but is IDENTICAL: the move may not have taken effect.')
            else: notes.append(f'PROBE {i} identical  {b["cmd"]}')
        else:
            d = '\n'.join(difflib.unified_diff(norm(b['out']).split('\n'), norm(r['out']).split('\n'), 'before', 'after', lineterm='', n=1))
            if i in allow: notes.append(f'PROBE {i} CHANGED (allowed). CONFIRM this diff is exactly the intended change:\n{d[:1500]}')
            else: problems.append(f'probe {i} CHANGED unexpectedly ({b["cmd"]}):\n{d[:1500]}')
    import scan as S, ledger as L, import_check as IC
    ignore_paths = rel_artifacts(a.root, a.base, a.scan, a.ledger)
    if a.scan and a.names:
        before = json.load(open(a.scan, encoding='utf-8'))
        pats = {n: S.compile_name_pattern(n, substring=a.substring) for n in a.names}
        now = {n: 0 for n in a.names}
        for p, lines in S.iter_files(a.root):
            for ln in lines:
                for n, rg in pats.items():
                    if rg.search(ln): now[n] += 1
        for n in a.names:
            notes.append(f'name "{n}": hits before={sum(1 for h in before["hits"] if h["name"] == n)} after={now[n]}')
    for old in (a.old or []):
        left = [f'{os.path.relpath(p, a.root)}:{i}: {ln.strip()[:100]}' for p, lines in S.iter_files(a.root) for i, ln in enumerate(lines, 1) if old in ln]
        if left: problems.append(f'old reference "{old}" still present: ' + '; '.join(left[:5]))
        else: notes.append(f'old reference "{old}": 0 remaining')
    if has_eol_churn(a.root, ignore_paths):
        problems.append('line-ending churn detected (diff differs when EOL ignored, or mixed EOLs in new file). Fix EOLs.')
    if not a.no_import_check:
        imp_errs = IC.check_imports(a.root)
        if imp_errs: problems.append(f'unresolved relative imports ({len(imp_errs)}): ' + '; '.join(imp_errs[:5]))
        else: notes.append('import_check: 0 unresolved relative imports')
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
            if any(tc in c or ('tsc' in tc and 'tsc' in c) for c in ran_cmds): continue
            tr = run(tc, a.root, a.timeout)
            if tr['exit'] == 0: notes.append(f'AUTO-TYPECHECK PASS  {tc}')
            else: problems.append(f'auto-typecheck failed ({tc}, exit={tr["exit"]}): {tail(tr)}')
    if a.ledger:
        d = json.load(open(a.ledger, encoding='utf-8'))['items']
        pend = [f"{i['file']}:{i['line']}" for i in d if i['status'] in ('pending', 'human')]
        stale = [f"{i['file']}:{i['line']}" for i in L.find_stale_no_change(d, a.root)]
        if pend: problems.append(f'ledger incomplete ({len(pend)} pending/human): ' + ', '.join(pend[:8]))
        elif stale: problems.append(f'ledger has stale no-change items ({len(stale)}): ' + ', '.join(stale[:8]))
        else: notes.append(f'ledger complete ({len(d)} items decided)')
    else: problems.append('no --ledger given: touchpoint review is not enforced. Run ledger.py init/set first.')
    changed = changed_files(a.root, ignore_paths)
    if a.expect_files:
        exp = {f.replace('\\', '/') for f in a.expect_files}
        extra = [f for f in changed if f not in exp]
        if extra: problems.append('unexpected changed files: ' + ', '.join(extra))
    elif not a.allow_any_files:
        problems.append('no --expect-files given: pass --expect-files <paths> or --allow-any-files.')
    notes.append('changed files: ' + (', '.join(changed) or '(none)'))
    print('\n'.join(notes))
    if problems:
        print('\nFAIL:'); [print(' -', p) for p in problems]
        if a.rollback_on_fail: print('\n' + rollback(a, base))
        sys.exit(1)
    print('\nPASS: static checks and probed behavior match. Anything not covered by a cmd/probe is UNVERIFIED.')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['baseline', 'check'])
    ap.add_argument('--root', required=True)
    ap.add_argument('--cmd', action='append'); ap.add_argument('--probe', action='append')
    ap.add_argument('--out', default='base.json'); ap.add_argument('--base'); ap.add_argument('--scan')
    ap.add_argument('--names', nargs='*'); ap.add_argument('--old', nargs='*')
    ap.add_argument('--expect-files', nargs='*'); ap.add_argument('--allow-any-files', action='store_true')
    ap.add_argument('--allow-probe-change', nargs='*', type=int); ap.add_argument('--allow-empty-probe', action='store_true')
    ap.add_argument('--no-import-check', action='store_true'); ap.add_argument('--no-auto-typecheck', action='store_true')
    ap.add_argument('--substring', action='store_true')
    ap.add_argument('--ledger'); ap.add_argument('--rollback-on-fail', action='store_true'); ap.add_argument('--timeout', type=int, default=900)
    a = ap.parse_args()
    (baseline if a.mode == 'baseline' else check)(a)

if __name__ == '__main__':
    main()
