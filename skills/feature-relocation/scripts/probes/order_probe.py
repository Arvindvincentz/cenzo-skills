#!/usr/bin/env python3
"""Probe template: print, in file order, every regex match in a source file (tab/menu/route order).
  python order_probe.py src/app.js "id: '([a-z]+)'"        # first capture group per match
Use several of these (one per ordered list/switch) so a forgotten parallel list shows up."""
import re, sys
text = open(sys.argv[1], encoding='utf-8', errors='replace').read()
for m in re.finditer(sys.argv[2], text):
    print(m.group(1) if m.groups() else m.group(0))
