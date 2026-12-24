# Anime Endpoints
<!-- agent-hint
covers: anime pages, search, lists
source: pymal/anime.py, pymal/listing.py, pymal/search.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: index.md
-->

## get_anime(mal_id)

Fetches the full detail page for a single anime.

```py
anime = pymal.get_anime(1)
```

Returns `Anime`. All fields are documented in [models.md](models.md).

The function fetches two pages: the main anime page and the characters+staff page. Expect two HTTP requests.

---

## get_anime_episodes(mal_id)

```py
episodes = pymal.get_anime_episodes(1)
for ep in episodes:
    print(ep.number, ep.title, ep.aired)
```

Returns `List[EpisodeEntry]`. Each entry has `number`, `title`, `japanese_title`, `aired`, `discussion_url`.

---

## get_anime_reviews(mal_id)

```py
reviews = pymal.get_anime_reviews(1)
for r in reviews:
    print(r.author, r.score, r.summary[:80])
```

Returns `List[ReviewCard]`. Fetches the first page of reviews.

---

## get_anime_recommendations(mal_id)

```py
recs = pymal.get_anime_recommendations(1)
for r in recs:
    print(r.title, r.num_recommendations)
```

Returns `List[RecommendationCard]`.

---

## search_anime(query, page, type, status, score)

```py
results = pymal.search_anime("cowboy bebop")
results = pymal.search_anime("action", page=2, type=1, status=2)
```

Returns `List[AnimeCard]`. No result gives an empty list. A page that is not a search page, such as a challenge page, raises `ValueError`. For other errors, see [Errors](transport.md#errors).

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | `str` | required | Search string |
| `page` | `int` | `1` | Page number |
| `type` | `int` | `0` | Format filter (see table below) |
| `status` | `int` | `0` | Status filter (see table below) |
| `score` | `int` | `0` | Minimum score filter (1–10, 0=any) |

**Type values:**

| Value | Meaning |
|-------|---------|
| `0` | Any |
| `1` | TV |
| `2` | OVA |
| `3` | Movie |
| `4` | Special |
| `5` | ONA |
| `6` | Music |

**Status values:**

| Value | Meaning |
|-------|---------|
| `0` | Any |
| `1` | Airing |
| `2` | Finished Airing |
| `3` | Not Yet Aired |

---

## top_anime(type, page)

```py
top = pymal.top_anime()
top_movies = pymal.top_anime(type="movie", page=1)
```

Returns `List[AnimeCard]`.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `type` | `str` | `"all"` | List type (see table below) |
| `page` | `int` | `1` | Page number (50 per page) |

**Type values:**

| Value | Meaning |
|-------|---------|
| `"all"` | All anime by score |
| `"airing"` | Currently airing by score |
| `"upcoming"` | Upcoming by popularity |
| `"tv"` | TV series only |
| `"movie"` | Movies only |
| `"ova"` | OVAs only |
| `"ona"` | ONAs only |
| `"special"` | Specials only |
| `"bypopularity"` | All by member count |
| `"favorite"` | All by favorites count |

---

## seasonal_anime(year, season)

```py
spring = pymal.seasonal_anime(2025, "spring")
for a in spring:
    print(a.title, a.type, a.score)
```

Returns `List[SeasonalAnimeCard]`.

| Parameter | Type | Description |
|-----------|------|-------------|
| `year` | `int` | Year, e.g. `2025` |
| `season` | `str` | `"winter"`, `"spring"`, `"summer"`, or `"fall"` |

---

## season_schedule()

```py
for card in pymal.season_schedule()[:10]:
    print(card.title, card.score)
```

Returns one `List[SeasonalAnimeCard]` for the schedule page.

---

## anime_genre(genre_id, genre_name, page)

```py
action = pymal.anime_genre(1, "Action")
page2 = pymal.anime_genre(1, "Action", page=2)
```

Returns `List[AnimeCard]`. `genre_name` is used only in the address, and can be empty.

`iter_anime_genre(genre_id, genre_name="")` gives all pages of a genre. `top_anime` has the iterator `iter_top_anime(type="all")`.

## More pages of one anime

| Call | Result |
| :--- | :--- |
| `get_anime_stats(mal_id)` | `AnimeScoreStats`: the votes by score, and the list counts |
| `get_anime_pictures(mal_id)` | list of image addresses |
| `get_anime_videos(mal_id)` | list of `AnimeVideo` |
| `get_anime_news(mal_id)` | list of `NewsEntry` |
| `get_anime_moreinfo(mal_id)` | the text of the "More information" page |

## Studios and site feeds

| Call | Result |
| :--- | :--- |
| `get_producer_anime(producer_id, producer_name="", page=1)` | one page of `AnimeCard` |
| `iter_producer_anime(producer_id, producer_name="")` | all pages |
| `recent_reviews(type="anime", page=1)` | list of `dict`, also for `"manga"` |
| `recent_recommendations(type="anime", page=1)` | list of `dict`, also for `"manga"` |

### Anime genre ids

The address of a genre on the site holds its id: `/anime/genre/46/Award_Winning` is 46. Some ids are 1 Action, 24 Sci-Fi, 29 Space, 46 Award Winning and 50 Adult Cast.


---
[← Prev](quickstart.md) · [Home](index.md) · [Next →](manga.md)
