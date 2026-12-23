# Quickstart
<!-- agent-hint
covers: first calls
source: pymal/__init__.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: index.md
-->

pymal is a Python scraper for [MyAnimeList](https://myanimelist.net) (MAL). It fetches and parses HTML pages and JSON list endpoints from MAL, and returns typed Python dataclasses. It needs no API key.

## Install

Install from a clone. Do not install `pymal` from PyPI: that is another project.

```bash
git clone https://github.com/LeMetadatarr/pymal
cd pymal
uv venv
source .venv/bin/activate
uv pip install --prerelease=allow .
```

For `curl-cffi`:

```bash
uv pip install --prerelease=allow ".[stealth]"   # in the clone
```

## Five-minute guide

The calls below send requests to MyAnimeList.

### Search for an anime

```py
import pymal

results = pymal.search_anime("cowboy bebop")
for card in results[:3]:
    print(card.mal_id, card.title, card.score)
```

### Get full detail

```py
anime = pymal.get_anime(1)
print(anime.title)
print(anime.synopsis[:200])
print("Genres:", anime.genres)
print("Score:", anime.score)
for char in anime.characters[:3]:
    print(f"  {char.name} ({char.role}) — VA: {char.voice_actor_name}")
```

### Search and then fetch

`AnimeCard` and `MangaCard` have a `.get()` method that fetches the full detail object:

```py
cards = pymal.search_anime("attack on titan")
first = cards[0].get()
print(first.title, first.episodes)
```

### User data

```py
profile = pymal.get_user_profile("Xinil")
print(profile.anime_stats.completed)
print([a.title for a in profile.favorites.anime])
```

### Convert to dict

Every model has the property `as_dict`:

```py
d = pymal.get_anime(1).as_dict
import json
print(json.dumps(d, indent=2, default=str))
```

## Common gotchas

**Rate limiting.** MAL blocks scrapers that send too many requests per second. The default delay between requests is 1.5 seconds. Increase it for bulk operations:

```py
pymal.set_delay(3.0)
```

**403 errors.** The extra `stealth` adds `curl-cffi`, which has the TLS fingerprint of a browser. See [transport](transport.md).

**Missing fields.** Many fields on detail pages can be `None` or an empty string when MAL has not filled them in. Guard against `None` before you use numeric fields such as `score`, `episodes`, and `ranked`.

**Pagination.** Search and top-list endpoints return one page at a time. Pass `page=2`, `page=3`, and so on to get more results. User lists paginate automatically through `iter_user_anime_list`.

---
[← Prev](index.md) · [Home](index.md) · [Next →](anime.md)
