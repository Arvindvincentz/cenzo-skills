#!/usr/bin/env python3
"""Probe template: print status, redirect target and <title> for each URL (web/API moves).
  python http_probe.py http://localhost:3000/chat http://localhost:3000/settings
Use as a verify.py --probe command. Output is deterministic and sorted as given."""
import re, sys, urllib.request, urllib.error
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
op = urllib.request.build_opener(NoRedirect)
for u in sys.argv[1:]:
    try:
        r = op.open(u, timeout=15); body = r.read(200000).decode('utf-8', 'replace'); st, loc = r.status, ''
    except urllib.error.HTTPError as e:
        body, st, loc = (e.read(200000).decode('utf-8', 'replace') if e.fp else ''), e.code, e.headers.get('Location', '')
    except Exception as e:
        print(f'{u} ERROR {type(e).__name__}'); continue
    t = re.search(r'<title[^>]*>(.*?)</title>', body, re.S | re.I)
    print(f'{u} {st} {loc} title={t.group(1).strip() if t else ""}')
