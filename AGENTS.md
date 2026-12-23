# pymal

<!-- agent-hint
covers: layout, rules, tests
source: pymal/__init__.py, pyproject.toml
generated: no
verify: python ../.github/scripts/check_examples.py
see: docs/index.md
-->

A reader of myanimelist.net pages and user lists, with a client of the ARM id service.

## Layout

| Path | Role |
| :--- | :--- |
| `pymal/__init__.py` | public names |
| `pymal/transport.py` | session and pause |
| `pymal/_parse.py` | parsers |
| `pymal/models.py` | models |
| `pymal/anime.py`, `manga.py`, `character.py`, `people.py`, `search.py`, `listing.py`, `user.py` | calls |
| `pymal/arm.py` | ids of other services |
| `pymal/harvest/` | manga catalogue through Jikan |
| `tests/` | tests with saved replies |

## Rules

- All requests to MyAnimeList go through `pymal/transport.py`.
- The package on PyPI with this name is another project.

## Test

```bash
uv pip install --prerelease=allow -e ".[test]"
pytest
```
