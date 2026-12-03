---
name: python-engineering
description: Unified Python development and pytest testing guide covering framework selection (FastAPI/Django/Flask), async vs. sync concurrency, PEP 8 idioms, type hints, Pydantic validation, TDD, fixtures, mocking, and coverage.
sources:
  - ECC-main/ECC-main/skills/python-patterns/SKILL.md
  - ECC-main/ECC-main/skills/python-testing/SKILL.md
  - C:/Users/mrleo/.agents/skills/python-patterns/SKILL.md
---

# Unified Python

Decision-first Python architecture, idiomatic PEP 8 patterns, typing/Pydantic validation, and TDD-driven `pytest` testing.

## When to Use

- Choosing a Python framework (FastAPI, Django, Flask), background worker (Celery, ARQ, RQ, Dramatiq, FastAPI `BackgroundTasks`), or concurrency model (`async def`, threads, multiprocessing).
- Writing, reviewing, or refactoring Python modules, type annotations, context managers, generators, dataclasses, or `pyproject.toml` package layouts.
- Building or auditing `pytest` test suites with TDD, fixtures, parametrization, mocking, async HTTP tests, and coverage gates.

## Core Workflow

1. **Select Framework, Structure & Concurrency Model**
   - **Framework fit:** FastAPI for API-first/microservices/AI serving (native async + Pydantic v2); Django for full-stack/CMS/built-in admin (Django 5.0+ ASGI/async views, `select_related`/`prefetch_related`, `.only()`); Flask for minimal apps/scripts. Use Celery/ARQ/RQ/Dramatiq for persistent/retriable jobs; reserve FastAPI `BackgroundTasks` for quick in-process fire-and-forget work.
   - **Concurrency rule:** I/O-bound -> `async def` (`httpx`, `asyncpg`, `aiofiles`, SQLAlchemy 2.0 async) or `ThreadPoolExecutor`; CPU-bound -> sync `def` + `ProcessPoolExecutor`. In FastAPI, use sync `def` for blocking libraries/sync DB drivers so FastAPI runs them in a threadpool.
   - **Layout & boundaries:** Use `src/<package>/` + `tests/` + `pyproject.toml`, separating `routes` -> `services` -> `models`/`repositories`. Raise custom domain exceptions in services and map them in handlers without exposing stack traces.

2. **Write Idiomatic, Typed Python**
   - Follow **EAFP** (`try`/`except SpecificError`) over LBYL; chain exceptions (`raise ... from e`); manage files/connections/transactions via `with` or `@contextmanager`.
   - Annotate function parameters, return types, class attributes, and public APIs (`list[T]`, `dict[K, V]`, `T | None`, `Protocol`, `TypeVar`, `Callable`). Use `@dataclass` / `NamedTuple` for internal structures and Pydantic for API/config runtime validation.
   - Keep memory/time efficient: use generators (`yield`) and generator expressions for large datasets, `"".join(...)` or `StringIO` instead of loop `+=`, `__slots__` for memory-bound classes, `pathlib.Path`, and `enumerate`.

3. **Develop with TDD & pytest**
   - Follow **RED -> GREEN -> REFACTOR**: write a failing behavior test, implement the minimal code to pass, then refactor.
   - Organize `tests/unit/`, `tests/integration/`, `tests/e2e/` with shared `conftest.py` fixtures (`yield` teardown, `function`/`module`/`session` scopes, `tmp_path` for temp files, nested transaction rollbacks for DB tests).
   - Use `@pytest.mark.parametrize(..., ids=[...])`, custom markers (`unit`, `integration`, `slow` with `--strict-markers`), `pytest.raises(Exc, match=...)`, and `unittest.mock.patch(..., autospec=True)` / `PropertyMock`.
   - For async API tests, use `pytest-asyncio` + `httpx.AsyncClient(transport=ASGITransport(...))`, wrapped in `asgi_lifespan.LifespanManager` when startup/shutdown lifespan handlers are used.

4. **Verify Formatting, Types, Security & Coverage**
   - Format & sort imports: `black .`, `isort .`
   - Lint & typecheck: `ruff check .`, `mypy .`
   - Security & deps: `bandit -r .`, `pip-audit`
   - Test & coverage: `pytest --cov=<package> --cov-report=term-missing --cov-report=html` (target **80%+** overall, **100%** on critical paths).

## Rules & Checklists

### Python Craft & Hygiene
- [ ] Framework and async/sync choice matches the workload (no sync blocking calls inside `async def`).
- [ ] Public APIs have type hints; Pydantic validates external boundaries; custom exception hierarchy handles errors cleanly.
- [ ] Imports ordered stdlib -> third-party -> local; `__init__.py` defines explicit exports (`__all__`).
- [ ] Idioms enforced: `isinstance(obj, T)` (not `type(obj) ==`), `is None` (not `== None`), explicit imports, context managers for resources.

### Testing & Coverage
- [ ] Each test verifies one behavior with descriptive names, independent state, and edge-case coverage (`None`, empty, bounds).
- [ ] Tests use `pytest.raises` (not `try`/`except`) and `autospec=True` when mocking external services.
- [ ] Slow and integration tests are marked so `pytest -m "not slow"` keeps inner-loop feedback fast; overall coverage >= 80%.

## Anti-Patterns

- Mutable default arguments (`def fn(items=[]):` — default to `None` and allocate inside).
- Bare `except:` clauses that swallow errors silently, or wildcard `from module import *`.
- Mixing sync blocking libraries into `async def` handlers, or forcing `async` on CPU-bound tasks.
- Putting business logic in routes/views, ignoring ORM N+1 queries, or concatenating strings with `+=` inside loops (`O(n^2)`).
- Testing private implementation details instead of behavior, sharing mutable state across tests, or writing brittle over-specific mocks.
