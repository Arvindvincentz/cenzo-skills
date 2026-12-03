#!/usr/bin/env python3
"""Tell the truth about how verifiable this repo is BEFORE any edit.

  python preflight.py --root <repo>
Prints detected stack, git state, runnable tools, and the MAX assurance level (L1-L4) reachable,
with the reason. Use the result to set expectations and to choose probes.
"""
import argparse, os, shutil, subprocess

def has(root, *names): return any(os.path.exists(os.path.join(root, n)) for n in names)
def sh(root, cmd):
    try: return subprocess.run(cmd, cwd=root, shell=True, capture_output=True, text=True, timeout=60)
    except Exception: return None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--root', required=True); a = ap.parse_args(); r = a.root
    out, level, why = [], 1, []
    g = sh(r, 'git rev-parse --is-inside-work-tree')
    isgit = bool(g and g.stdout.strip() == 'true')
    clean = isgit and sh(r, 'git status --porcelain').stdout.strip() == ''
    out.append(f'git repo: {isgit}; clean tree: {clean}' + ('' if clean else '  -> commit/stash or use a worktree; auto-rollback will be refused'))
    stacks = []
    if has(r, 'package.json'): stacks.append('node')
    if has(r, 'pubspec.yaml'): stacks.append('flutter/dart')
    if has(r, 'go.mod'): stacks.append('go')
    if has(r, 'Cargo.toml'): stacks.append('rust')
    if has(r, 'pyproject.toml', 'requirements.txt', 'setup.py'): stacks.append('python')
    out.append('stack: ' + (', '.join(stacks) or 'unknown'))
    tools = {t: bool(shutil.which(t)) for t in ['node', 'npm', 'npx', 'tsc', 'flutter', 'dart', 'pyright', 'mypy', 'go', 'cargo', 'python3', 'python', 'adb', 'maestro', 'chromium', 'google-chrome', 'chrome']}
    out.append('tools found: ' + ', '.join(k for k, v in tools.items() if v))
    typecheckers = []
    if has(r, 'tsconfig.json') and (tools['tsc'] or tools['npx']):
        typecheckers.append('npx tsc --noEmit' if tools['npx'] else 'tsc --noEmit')
    if has(r, 'pubspec.yaml') and tools['dart']:
        typecheckers.append('dart analyze')
    if (has(r, 'pyrightconfig.json') or (has(r, 'pyproject.toml') and 'pyright' in (r / 'pyproject.toml').read_text(encoding='utf-8', errors='ignore'))) and tools['pyright']:
        typecheckers.append('pyright')
    if typecheckers:
        out.append('recommended typecheckers: ' + ', '.join(typecheckers))
    tests = has(r, 'test', 'tests', '__tests__', 'spec') or has(r, 'jest.config.js', 'vitest.config.ts')
    out.append(f'test folder/config present: {tests}')
    if not any(tools[t] for t in ['node', 'flutter', 'dart', 'go', 'cargo', 'python3', 'python']): why.append('no build/test toolchain found')
    else: level = 1 if not tests else 1
    if tests or stacks: why.append('L1 reachable (build/analyze/tests)')
    if tests: level = 2; why.append('L2 reachable if you write a probe printing nav/route/title order')
    browser = any(tools[t] for t in ['chromium', 'google-chrome', 'chrome']) and tools['npx']
    emulator = tools['adb'] or tools['maestro']
    if browser and 'node' in stacks: level = 3; why.append('L3 reachable: headless browser + node (Playwright-style probe)')
    elif ('flutter/dart' in stacks and tools['flutter']): level = max(level, 2); why.append('L2: flutter widget tests can probe tab order/titles; L3 needs device/emulator/Maestro' + (' (adb/maestro found)' if emulator else ''))
    if emulator and 'flutter/dart' in stacks: level = 3
    print('\n'.join(out)); print(f'\nMAX ASSURANCE REACHABLE: L{level}  (L4 always needs the user)\n' + '\n'.join('  - ' + w for w in why))

if __name__ == '__main__': main()
