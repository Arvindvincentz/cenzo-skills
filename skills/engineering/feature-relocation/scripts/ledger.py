#!/usr/bin/env python3
"""Enforced touchpoint ledger: every scan.py item needs a recorded decision.

  python ledger.py init  --scan scan.json --out ledger.json
  python ledger.py set   --ledger ledger.json --file src/app.js --line 7 --status changed|no-change|human --note "why"
  python ledger.py set   --ledger ledger.json --id a1b2c3d4e5 --status changed --note "why"
  python ledger.py set   --ledger ledger.json --file src/app.js --all-in-file --status no-change --note "why"
  python ledger.py show  --ledger ledger.json
  python ledger.py check --ledger ledger.json [--root .]  # exit 1 if pending / needs human / stale no-change
"""
import argparse, hashlib, json, os, sys

def load(p): return json.load(open(p, encoding='utf-8'))
def save(p, d): json.dump(d, open(p, 'w', encoding='utf-8'), indent=1)
def make_id(f, occ, text): return hashlib.sha1(f'{f}\0{occ}\0{text}'.encode('utf-8')).hexdigest()[:10]

def init(a):
    sc = load(a.scan); items = {}; occ_counts = {}
    def add(f, l, kind, text=''):
        k = f'{f}:{l}'
        if k not in items:
            occ = occ_counts.get((f, text), 0) + 1
            occ_counts[(f, text)] = occ
            items[k] = {'id': make_id(f, occ, text), 'file': f, 'line': l, 'kinds': [], 'text': text, 'status': 'pending', 'note': ''}
        it = items[k]
        if text and not it['text']: it['text'] = text
        if kind not in it['kinds']: it['kinds'].append(kind)
    for h in sc['hits']: add(h['file'], h['line'], 'name-hit', h['text'])
    for p in sc.get('parallel', []): add(p['file'], p['line'], 'PARALLEL-LIST', p.get('text', ''))
    for i in sc.get('indexes', []): add(i['file'], i['line'], 'INDEX-LITERAL', i['text'])
    for r in sc.get('risks', []): add(r['file'], r['line'], 'RISK', r['text'])
    save(a.out, {'items': list(items.values())})
    print(f'{len(items)} ledger items -> {a.out} (all pending)')

def sett(a):
    d = load(a.ledger); n = 0
    if not a.status: sys.exit('REFUSED: --status required')
    if a.status in ('no-change', 'human') and not a.note: sys.exit('REFUSED: --note required for no-change/human')
    if a.all_in_file and not a.note: sys.exit('REFUSED: --note required with --all-in-file')
    if not a.id:
        if not a.file: sys.exit('REFUSED: --id or --file required')
        if a.line is None and not a.all_in_file:
            sys.exit('REFUSED: --line or --id required (pass --all-in-file --note "..." to bulk-mark a whole file)')
    for it in d['items']:
        if a.id:
            match = it.get('id') == a.id
        else:
            match = it['file'] == a.file and (a.all_in_file or it['line'] == a.line)
        if match:
            it['status'], it['note'] = a.status, a.note or ''; n += 1
    if not n: sys.exit('REFUSED: no matching ledger item (check id/path/line).')
    save(a.ledger, d); print(f'updated {n} item(s)')

def show(a):
    d = load(a.ledger)
    for it in d['items']:
        print(f"[{it['status']:9}] {it.get('id', '-'):10} {it['file']}:{it['line']} {','.join(it['kinds'])}  {it['note']}")

def find_stale_no_change(items, root):
    stale = []
    cache = {}
    for it in items:
        if it['status'] != 'no-change' or not it.get('text'): continue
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
    print(f"{len(d)} items: {sum(i['status']=='changed' for i in d)} changed, {sum(i['status']=='no-change' for i in d)} no-change, {len(hum)} need human, {len(pend)} pending" + (f", {len(stale)} stale" if a.root else ""))
    for i in pend[:20]: print('  PENDING', i.get('id', '-'), i['file'] + ':' + str(i['line']), ','.join(i['kinds']))
    for i in hum: print('  HUMAN  ', i.get('id', '-'), i['file'] + ':' + str(i['line']), i['note'])
    for i in stale[:20]: print('  STALE  ', i.get('id', '-'), i['file'] + ':' + str(i['line']), 'no-change text missing in file')
    if pend or hum or stale: sys.exit(1)
    print('LEDGER COMPLETE')

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('mode', choices=['init', 'set', 'show', 'check'])
    ap.add_argument('--scan'); ap.add_argument('--out', default='ledger.json'); ap.add_argument('--ledger', default='ledger.json')
    ap.add_argument('--root')
    ap.add_argument('--id'); ap.add_argument('--file'); ap.add_argument('--line', type=int)
    ap.add_argument('--all-in-file', action='store_true')
    ap.add_argument('--status', choices=['changed', 'no-change', 'human']); ap.add_argument('--note')
    a = ap.parse_args(); {'init': init, 'set': sett, 'show': show, 'check': check}[a.mode](a)
