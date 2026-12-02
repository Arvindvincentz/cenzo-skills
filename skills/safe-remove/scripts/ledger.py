#!/usr/bin/env python3
"""Removal ledger: every BLOCKER / RISK / PATCHABLE hit needs a recorded decision."""
import argparse, hashlib, json, os, sys


def load(p):
    return json.load(open(p, encoding='utf-8'))


def save(p, d):
    json.dump(d, open(p, 'w', encoding='utf-8'), indent=1)


def make_id(f, occ, text):
    return hashlib.sha1(f'{f}\0{occ}\0{text}'.encode('utf-8')).hexdigest()[:10]


def init(a):
    sc = load(a.scan)
    items = {}
    occ_counts = {}
    for it in sc.get('items', []):
        f, l, tier, text = it['file'], it['line'], it['tier'], it.get('text', '')
        k = f'{f}:{l}'
        if k not in items:
            occ = occ_counts.get((f, text), 0) + 1
            occ_counts[(f, text)] = occ
            items[k] = {'id': make_id(f, occ, text), 'file': f, 'line': l, 'tier': tier, 'text': text, 'status': 'pending', 'note': ''}
    save(a.out, {'items': list(items.values())})
    print(f'{len(items)} ledger items -> {a.out} (all pending)')


def sett(a):
    d = load(a.ledger)
    n = 0
    if not a.status:
        sys.exit('REFUSED: --status required')
    if a.status in ('no-change', 'human') and not a.note:
        sys.exit('REFUSED: --note required for no-change/human')
    if a.all_in_file and not a.note:
        sys.exit('REFUSED: --note required with --all-in-file')
    if not a.id:
        if not a.file:
            sys.exit('REFUSED: --id or --file required')
        if a.line is None and not a.all_in_file:
            sys.exit('REFUSED: --line or --id required (pass --all-in-file --note "..." to bulk-mark)')
    for it in d['items']:
        match = (it.get('id') == a.id) if a.id else (it['file'] == a.file and (a.all_in_file or it['line'] == a.line))
        if match:
            it['status'], it['note'] = a.status, a.note or ''
            n += 1
    if not n:
        sys.exit('REFUSED: no matching ledger item.')
    save(a.ledger, d)
    print(f'updated {n} item(s)')


def show(a):
    for it in load(a.ledger)['items']:
        print(f"[{it['status']:9}] {it['tier']:9} {it.get('id', '-'):10} {it['file']}:{it['line']}  {it['note']}")


def find_stale_no_change(items, root):
    stale = []
    cache = {}
    for it in items:
        if it['status'] != 'no-change' or not it.get('text'):
            continue
        fp = os.path.join(root, it['file'])
        if fp not in cache:
            try:
                with open(fp, encoding='utf-8', errors='replace') as fh:
                    cache[fp] = [ln.strip() for ln in fh]
            except OSError:
                cache[fp] = None
        lines = cache[fp]
        if lines is None or not any(it['text'] in ln for ln in lines):
            stale.append(it)
    return stale


def check(a):
    d = load(a.ledger)['items']
    pend = [i for i in d if i['status'] == 'pending']
    hum = [i for i in d if i['status'] == 'human']
    stale = find_stale_no_change(d, a.root) if a.root else []
    print(f"{len(d)} items: {len(pend)} pending, {len(hum)} human" + (f", {len(stale)} stale" if a.root else ""))
    for i in pend[:20]:
        print('  PENDING', i.get('id', '-'), i['tier'], f"{i['file']}:{i['line']}")
    for i in hum:
        print('  HUMAN  ', i.get('id', '-'), f"{i['file']}:{i['line']}", i['note'])
    for i in stale[:20]:
        print('  STALE  ', i.get('id', '-'), f"{i['file']}:{i['line']}")
    if pend or hum or stale:
        sys.exit(1)
    print('LEDGER COMPLETE')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['init', 'set', 'show', 'check'])
    ap.add_argument('--scan')
    ap.add_argument('--out', default='ledger.json')
    ap.add_argument('--ledger', default='ledger.json')
    ap.add_argument('--root')
    ap.add_argument('--id')
    ap.add_argument('--file')
    ap.add_argument('--line', type=int)
    ap.add_argument('--all-in-file', action='store_true')
    ap.add_argument('--status', choices=['patched', 'deleted', 'no-change', 'human'])
    ap.add_argument('--note')
    a = ap.parse_args()
    {'init': init, 'set': sett, 'show': show, 'check': check}[a.mode](a)
