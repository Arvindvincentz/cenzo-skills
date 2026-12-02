#!/usr/bin/env python3
"""Exact, fail-loud edits that preserve line endings.

  python safe_replace.py replace --file F --old "text" --new "text"
  python safe_replace.py swap    --file F --a "block A" --b "block B"      # swap two blocks
  python safe_replace.py swap    --file F --a-file a.txt --b-file b.txt    # blocks read from files

Each target must occur EXACTLY ONCE or nothing is written. Writes atomically (temp + rename).
Use \\n in args for newlines; they are converted to the file's own EOL (CRLF/LF).
"""
import argparse, os, sys, tempfile

def load(p):
    b = open(p, 'rb').read()
    eol = '\r\n' if b'\r\n' in b else '\n'
    return b.decode('utf-8'), eol

def norm(s, eol, unescape=False):
    if unescape:
        s = s.replace('\\n', '\n').replace('\\t', '\t')
    return s.replace('\r\n', '\n').replace('\n', eol)

def once(text, needle, label):
    c = text.count(needle)
    if c != 1:
        sys.exit(f'REFUSED: {label} found {c} times (need exactly 1). Nothing written.')

def save(p, t):
    d = os.path.dirname(os.path.abspath(p))
    fd, tmp = tempfile.mkstemp(dir=d)
    with os.fdopen(fd, 'wb') as f: f.write(t.encode('utf-8'))
    os.replace(tmp, p)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['replace', 'swap'])
    ap.add_argument('--file', required=True)
    ap.add_argument('--old'); ap.add_argument('--new')
    ap.add_argument('--old-file'); ap.add_argument('--new-file')
    ap.add_argument('--a'); ap.add_argument('--b')
    ap.add_argument('--a-file'); ap.add_argument('--b-file')
    ap.add_argument('--unescape', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    x = ap.parse_args()
    t, eol = load(x.file)
    if x.mode == 'replace':
        old_raw = open(x.old_file, encoding='utf-8').read() if x.old_file else x.old
        new_raw = open(x.new_file, encoding='utf-8').read() if x.new_file else x.new
        if old_raw is None or new_raw is None: sys.exit('need --old/--new or --old-file/--new-file')
        o, n = norm(old_raw, eol, x.unescape), norm(new_raw, eol, x.unescape)
        once(t, o, 'old text'); t = t.replace(o, n)
    else:
        A = open(x.a_file, encoding='utf-8').read() if x.a_file else x.a
        B = open(x.b_file, encoding='utf-8').read() if x.b_file else x.b
        if A is None or B is None: sys.exit('need --a/--b or --a-file/--b-file')
        A, B = norm(A, eol, x.unescape), norm(B, eol, x.unescape)
        once(t, A, 'block A'); once(t, B, 'block B')
        if A in B or B in A: sys.exit('REFUSED: blocks overlap/nest.')
        ph = '\x00SWAP\x00'
        t = t.replace(A, ph).replace(B, A).replace(ph, B)
    if x.dry_run:
        import difflib
        orig, _ = load(x.file)
        print(''.join(difflib.unified_diff(orig.splitlines(True), t.splitlines(True), 'before', 'after')) or 'no change'); return
    save(x.file, t)
    print('OK', x.mode, x.file, 'eol=' + ('CRLF' if eol == '\r\n' else 'LF'))

if __name__ == '__main__':
    main()
