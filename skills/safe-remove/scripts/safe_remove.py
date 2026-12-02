#!/usr/bin/env python3
"""Safe removal executor: --dry-run by default; --execute patches first and deletes last."""
import argparse, json, os, subprocess, sys, tempfile
from pathlib import Path


def _atomic_patch(path: Path, old: str, new: str):
    raw = path.read_bytes()
    eol = '\r\n' if b'\r\n' in raw else '\n'
    text = raw.decode('utf-8').replace('\r\n', '\n')
    old_n, new_n = old.replace('\r\n', '\n'), new.replace('\r\n', '\n')
    cnt = text.count(old_n)
    if cnt != 1:
        sys.exit(f'REFUSED: patch target in {path} matched {cnt} times (expected 1).')
    updated = text.replace(old_n, new_n, 1).replace('\n', eol).encode('utf-8')
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix='.safe_remove_')
    try:
        os.write(fd, updated)
        os.close(fd)
        os.replace(tmp, path)
    except Exception:
        os.close(fd)
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


def _delete_file(root: Path, rel: str):
    fp = root / rel
    if not fp.exists():
        return
    tracked = subprocess.run(['git', 'ls-files', '--error-unmatch', rel], cwd=root, capture_output=True).returncode == 0
    if tracked:
        subprocess.run(['git', 'rm', '-f', '--', rel], cwd=root, check=True, capture_output=True)
    else:
        fp.unlink()
    parent = fp.parent
    while parent != root and parent.is_dir():
        try:
            parent.rmdir()
            parent = parent.parent
        except OSError:
            break


def main():
    ap = argparse.ArgumentParser(description='Safely remove targets (dry-run by default).')
    ap.add_argument('--root', required=True)
    ap.add_argument('--scan', required=True)
    ap.add_argument('--ledger')
    ap.add_argument('--targets', nargs='*', default=[])
    ap.add_argument('--patch', action='append', default=[], help='Format: rel/path:::old:::new')
    ap.add_argument('--execute', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    dry_run = a.dry_run or not a.execute
    root = Path(a.root).resolve()
    sc = json.load(open(a.scan, encoding='utf-8'))
    target_files = sorted(set(sc.get('target_files', []) + [t.replace('\\', '/') for t in a.targets]))
    items = sc.get('items', [])

    ledger_map = {}
    if a.ledger and Path(a.ledger).is_file():
        for it in json.load(open(a.ledger, encoding='utf-8')).get('items', []):
            ledger_map[(it['file'], it['line'])] = it['status']

    unresolved_blockers = [
        it for it in items
        if it['tier'] == 'BLOCKER' and ledger_map.get((it['file'], it['line']), 'pending') in ('pending', 'human')
    ]

    print(f"== SAFE REMOVE PLAN ({'DRY-RUN' if dry_run else 'EXECUTE'}) ==")
    print('Target files to delete:', target_files or '(none)')
    print(f'Unresolved BLOCKERs: {len(unresolved_blockers)}')
    for b in unresolved_blockers[:10]:
        print(f"  BLOCKER {b['file']}:{b['line']}  {b['text']}")
    print(f'Patches queued: {len(a.patch)}')

    if unresolved_blockers:
        print('\nHALT: resolve BLOCKER references before removing targets.')
        sys.exit(1)

    if dry_run:
        print('\nDRY-RUN COMPLETE: pass --execute (without --dry-run) to apply.')
        return

    for spec in a.patch:
        parts = spec.split(':::', 2)
        if len(parts) != 3:
            sys.exit(f'INVALID --patch format (expected file:::old:::new): {spec}')
        _atomic_patch(root / parts[0], parts[1], parts[2])
        print('patched:', parts[0])

    for rel in target_files:
        _delete_file(root, rel)
        print('deleted:', rel)

    print('EXECUTE COMPLETE')


if __name__ == '__main__':
    main()
