# pymal
<!-- agent-hint
covers: what the package does, install, one example, links
source: pymal/__init__.py, pymal/transport.py, pyproject.toml
generated: no
verify: python ../.github/scripts/check_examples.py
see: docs/index.md
-->

pymal reads [MyAnimeList](https://myanimelist.net). It parses the public pages of anime, manga, characters, people and users, and reads the JSON of user lists. It needs no API key.

## Install

Python 3.11 or later. Do not install `pymal` from PyPI: that is another project.

```bash
git clone https://github.com/LeMetadatarr/pymal
cd pymal
uv venv
source .venv/bin/activate
uv pip install --prerelease=allow ".[stealth]"
```

The extra `stealth` adds `curl-cffi`. With `PYMAL_TRANSPORT=unblock`, requests go through `unblock_requests`: see [transport](docs/transport.md).

## Use

This code sends requests to MyAnimeList.

```py
import pymal

card = pymal.search_anime("cowboy bebop")[0]
anime = card.get()
print(anime.title, anime.score)

for card in pymal.top_anime(type="tv")[:5]:
    print(card.title)
```

The pause between requests is 1.5 seconds. `pymal.set_delay(seconds)` changes it.

## Without the network

The converter of the [ARM](docs/arm.md) reply works on a `dict`. This one is made up.

```python
from pymal import arm

ids = arm.to_external_ids({"myanimelist": 1, "imdb": "tt0000001", "kitsu": 2})
print(ids.mal_id, ids.imdb, ids.extra)
```

```text
1 tt0000001 {'kitsu': '2'}
```

## Documentation

| Page | Content |
| :--- | :--- |
| [Index](docs/index.md) | The reading order |
| [Quickstart](docs/quickstart.md) | first calls |
| [Anime](docs/anime.md) | anime pages, search, lists |
| [Manga](docs/manga.md) | manga pages, search, lists |
| [Characters and people](docs/characters_people.md) | characters and people |
| [Users](docs/user.md) | profiles and lists of users |
| [Models](docs/models.md) | fields of the models |
| [Transport](docs/transport.md) | session, pause, errors |
| [Ids of other services](docs/arm.md) | ids of other services |
| [Recipes](docs/recipes.md) | longer tasks |

[`examples/`](examples/) has scripts.

## Manga catalogue

The extra `harvest` adds the command `pymal-harvest`. It reads the manga catalogue of the [Jikan](https://api.jikan.moe) v4 API into a JSON Lines file, and continues after a stop. It takes `--output`, `--limit` and `--delay`. `--output` is a folder. The default is `~/.cache/metadatarr/scrapers`. It uses [harvestkit](https://github.com/LeMetadatarr/harvestkit).

```bash
uv pip install --prerelease=allow ".[harvest]"
pymal-harvest --limit 100
```

## Terms

You are responsible for the terms of MyAnimeList.

## Licence

Apache-2.0.
