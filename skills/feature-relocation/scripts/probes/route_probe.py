#!/usr/bin/env python3
"""Deterministic route-manifest probe for Next.js file-based routes or router files."""
import argparse, os, re, sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import scan as S

PAGE_EXTS = {'.js', '.jsx', '.ts', '.tsx', '.mdx'}


def _next_app_route(rel_parts: tuple[str, ...]) -> str:
    segs = [p for p in rel_parts[:-1] if not (p.startswith('(') and p.endswith(')'))]
    return '/' + '/'.join(segs) if segs else '/'


def _next_pages_route(rel_parts: tuple[str, ...]) -> str | None:
    stem = Path(rel_parts[-1]).stem
    if stem.startswith('_') or (len(rel_parts) > 1 and rel_parts[0] == 'api'):
        return None
    segs = list(rel_parts[:-1]) + ([] if stem == 'index' else [stem])
    return '/' + '/'.join(segs) if segs else '/'


def discover_next_routes(root: Path) -> list[str]:
    routes: set[str] = set()
    for base in (root / 'app', root / 'src' / 'app'):
        if base.is_dir():
            for p, _ in S.iter_files(base):
                f = Path(p)
                if f.stem == 'page' and f.suffix.lower() in PAGE_EXTS:
                    routes.add(_next_app_route(f.relative_to(base).parts))
    for base in (root / 'pages', root / 'src' / 'pages'):
        if base.is_dir():
            for p, _ in S.iter_files(base):
                f = Path(p)
                if f.suffix.lower() in PAGE_EXTS:
                    r = _next_pages_route(f.relative_to(base).parts)
                    if r:
                        routes.add(r)
    return sorted(routes)


def discover_pattern_routes(files: list[Path], pattern: str) -> list[str]:
    pat = re.compile(pattern)
    found: set[str] = set()
    for f in files:
        if f.is_file():
            text = f.read_text(encoding='utf-8', errors='ignore')
            for m in pat.finditer(text):
                found.add(m.group(1) if m.lastindex else m.group(0))
    return sorted(found)


def main():
    ap = argparse.ArgumentParser(description='Print sorted route manifest.')
    ap.add_argument('--root', default='.')
    ap.add_argument('--file', action='append', default=[], help='Router file(s) to scan with --pattern')
    ap.add_argument('--pattern', default=r"""path\s*[:=]\s*['"]([^'"]+)['"]""")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    if a.file:
        routes = discover_pattern_routes([root / f for f in a.file], a.pattern)
    else:
        routes = discover_next_routes(root)
    if not routes:
        print('route_probe: no routes found', file=sys.stderr)
        sys.exit(1)
    for r in routes:
        print(r)


if __name__ == '__main__':
    main()
