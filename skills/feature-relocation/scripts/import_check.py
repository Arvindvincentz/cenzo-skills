#!/usr/bin/env python3
"""Verify relative and configured path-alias imports in JS/TS and Python files."""
import argparse, json, os, re, sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan as S

JS_EXTS = ('.js', '.jsx', '.ts', '.tsx', '.mjs', '.cjs')
JS_PAT = re.compile(
    r"""(?:import|export)\s+(?:[^'"]*?\s+from\s+)?['"]([^'"]+)['"]|require\(\s*['"]([^'"]+)['"]\s*\)"""
)
PY_REL_PAT = re.compile(r'^\s*from\s+(\.+)([A-Za-z0-9_.]*)\s+import\b', re.M)
PY_ABS_PAT = re.compile(r'^\s*(?:from\s+([A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)+)\s+import\b|import\s+([A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)+))', re.M)


def _strip_js_comments(text: str) -> str:
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
    return re.sub(r'(?<!:)//[^\n]*', '', text)


def _load_tsconfig_aliases(root_path: Path) -> tuple[Path, dict[str, list[str]]]:
    for name in ('tsconfig.json', 'jsconfig.json'):
        cfg = root_path / name
        if not cfg.is_file():
            continue
        try:
            raw = cfg.read_text(encoding='utf-8', errors='ignore')
            cleaned = re.sub(r',\s*([}\]])', r'\1', _strip_js_comments(raw))
            data = json.loads(cleaned)
            co = data.get('compilerOptions', {})
            base_url = (root_path / co.get('baseUrl', '.')).resolve()
            paths = co.get('paths', {})
            if isinstance(paths, dict) and paths:
                return base_url, {k: v for k, v in paths.items() if isinstance(v, list)}
        except (OSError, json.JSONDecodeError, TypeError):
            continue
    return root_path, {}


def _resolve_js(base_dir: Path, spec: str) -> bool:
    clean = spec.split('?', 1)[0].split('#', 1)[0]
    target = (base_dir / clean).resolve()
    if target.is_file():
        return True
    for ext in JS_EXTS:
        if target.with_suffix(ext).is_file():
            return True
    if target.is_dir():
        for ext in JS_EXTS:
            if (target / f'index{ext}').is_file():
                return True
    return False


def _resolve_alias_js(base_url: Path, paths: dict[str, list[str]], spec: str) -> bool | None:
    clean = spec.split('?', 1)[0].split('#', 1)[0]
    for pat, targets in paths.items():
        if '*' in pat:
            prefix, suffix = pat.split('*', 1)
            if clean.startswith(prefix) and clean.endswith(suffix):
                mid = clean[len(prefix):len(clean) - len(suffix) if suffix else None]
                return any(_resolve_js(base_url, t.replace('*', mid)) for t in targets)
        elif clean == pat:
            return any(_resolve_js(base_url, t) for t in targets)
    return None


def _resolve_py_rel(file_path: Path, dots: str, mod: str) -> bool:
    parent = file_path.parent
    for _ in range(len(dots) - 1):
        parent = parent.parent
    if not mod:
        return (parent / '__init__.py').is_file() or any(parent.glob('*.py'))
    rel = parent.joinpath(*mod.split('.'))
    return rel.with_suffix('.py').is_file() or (rel / '__init__.py').is_file()


def _local_py_roots(root_path: Path) -> tuple[dict[str, Path], list[Path]]:
    roots = [root_path]
    if (root_path / 'src').is_dir():
        roots.append(root_path / 'src')
    pkgs: dict[str, Path] = {}
    for base in roots:
        for child in base.iterdir():
            if child.is_dir() and (child / '__init__.py').is_file():
                pkgs.setdefault(child.name, base)
    return pkgs, roots


def check_imports(root: str) -> list[str]:
    root_path = Path(root).resolve()
    base_url, paths = _load_tsconfig_aliases(root_path)
    py_pkgs, _ = _local_py_roots(root_path)
    errors: list[str] = []
    for p, lines in S.iter_files(root_path):
        f = Path(p)
        ext = f.suffix.lower()
        rel_file = f.relative_to(root_path).as_posix()
        text = '\n'.join(lines)
        if ext in JS_EXTS:
            cleaned = _strip_js_comments(text)
            for m in JS_PAT.finditer(cleaned):
                spec = m.group(1) or m.group(2)
                if not spec:
                    continue
                if spec.startswith('.'):
                    if not _resolve_js(f.parent, spec):
                        errors.append(f'{rel_file}: unresolved relative import {spec!r}')
                elif paths:
                    matched = _resolve_alias_js(base_url, paths, spec)
                    if matched is False:
                        errors.append(f'{rel_file}: unresolved alias import {spec!r}')
        elif ext == '.py':
            for m in PY_REL_PAT.finditer(text):
                dots, mod = m.group(1), m.group(2)
                if not _resolve_py_rel(f, dots, mod):
                    errors.append(f'{rel_file}: unresolved relative import {dots}{mod}')
            for m in PY_ABS_PAT.finditer(text):
                mod = m.group(1) or m.group(2)
                top = mod.split('.', 1)[0]
                if top in py_pkgs:
                    target = py_pkgs[top].joinpath(*mod.split('.'))
                    if not (target.with_suffix('.py').is_file() or (target / '__init__.py').is_file()):
                        errors.append(f'{rel_file}: unresolved local import {mod!r}')
    return errors


def main():
    ap = argparse.ArgumentParser(description='Verify relative and path-alias imports in JS/TS and Python files.')
    ap.add_argument('--root', default='.')
    a = ap.parse_args()
    errs = check_imports(a.root)
    for e in errs:
        print(e)
    print(f'import_check: {len(errs)} unresolved import(s)')
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
