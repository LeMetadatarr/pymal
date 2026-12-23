# Data Models
<!-- agent-hint
covers: fields of the models
source: pymal/models.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: index.md
-->

All public types are importable directly from `pymal`. This page lists every field on every model, grouped by the endpoint that returns it.

## Card vs full model pattern

Most search, top, and listing functions return "card" objects: lightweight summaries with a subset of fields. Call `.get()` on any card to fetch the full detail object. It sends one request, and two for an anime.

```py
cards = pymal.search_anime("bebop")
anime = cards[0].get()       # fetches full Anime object
```

Card types: `AnimeCard`, `MangaCard`, `CharacterCard`, `PersonCard`.

## `as_dict`

Every model exposes `.as_dict` (a property, not a method call). Nested objects are recursively serialized.

```py
d = anime.as_dict
print(d["genres"])
print(d["characters"][0]["name"])
```

---

## AnimeCard

`AnimeCard` is the summary returned by search, top, and listing functions.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL numeric ID |
| `title` | `str` | Primary title |
| `url` | `str` | MAL page URL |
| `image_url` | `str` | Cover image CDN URL |
| `score` | `Optional[float]` | Community score 1 to 10, `None` if not scored |
| `type` | `str` | Format string |
| `episodes` | `Optional[int]` | Episode count, `None` if unknown |
| `status` | `str` | Airing status |
| `season` | `str` | Season string |
| `members` | `Optional[int]` | List member count |

`.get()` returns `Anime`.

---

## Anime

`Anime` is the full detail object returned by `get_anime`. It extends everything in `AnimeCard` plus:

| Field | Type | Description |
|-------|------|-------------|
| `english_title` | `str` | English title, empty if none |
| `japanese_title` | `str` | Japanese title |
| `synonyms` | `List[str]` | Alternative titles |
| `aired_from` | `str` | First air date string |
| `aired_to` | `str` | Last air date string, empty if ongoing |
| `year` | `Optional[int]` | Premiere year |
| `broadcast` | `str` | Broadcast schedule |
| `producers` | `List[str]` | Producer names |
| `licensors` | `List[str]` | Licensor names |
| `studios` | `List[str]` | Studio names |
| `source` | `str` | Source material |
| `genres` | `List[str]` | Genre names |
| `themes` | `List[str]` | Theme names |
| `demographics` | `List[str]` | Demographic names |
| `duration` | `str` | Episode duration |
| `rating` | `str` | Age rating |
| `score` | `Optional[float]` | Score, `None` if unscored |
| `scored_by` | `Optional[int]` | Number of scorers |
| `ranked` | `Optional[int]` | All-time rank, `None` if unranked |
| `popularity` | `Optional[int]` | Popularity rank |
| `members` | `Optional[int]` | Members count |
| `favorites` | `Optional[int]` | Favorites count |
| `synopsis` | `str` | Plot synopsis |
| `background` | `str` | Background/production notes, often empty |
| `studio_ids`, `producer_ids` | `Dict[str, int]` | MAL id of each name |
| `related` | `Dict[str, List[RelatedEntry]]` | Related entries grouped by relation type |
| `characters` | `List[CharacterRole]` | Main/supporting characters with VA |
| `staff` | `List[StaffRole]` | Staff credits |
| `opening_themes` | `List[str]` | OP theme song titles |
| `ending_themes` | `List[str]` | ED theme song titles |
| `trailer_url` | `str` | YouTube trailer URL, empty if none |

---

## MangaCard

`MangaCard` is the summary returned by `search_manga`, `top_manga`, and `manga_genre`.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL numeric ID |
| `title` | `str` | Primary title |
| `url` | `str` | MAL page URL |
| `image_url` | `str` | Cover image URL |
| `score` | `Optional[float]` | Score, `None` if unscored |
| `type` | `str` | Format |
| `volumes` | `Optional[int]` | Volume count |
| `chapters` | `Optional[int]` | Chapter count |
| `status` | `str` | Publishing status |
| `members` | `Optional[int]` | Members count |

`.get()` returns `Manga`.

---

## Manga

`Manga` is the full detail object returned by `get_manga`. It extends `MangaCard` plus:

| Field | Type | Description |
|-------|------|-------------|
| `english_title` | `str` | English title |
| `japanese_title` | `str` | Japanese title |
| `synonyms` | `List[str]` | Alternative titles |
| `published_from` | `str` | Start publish date |
| `published_to` | `str` | End publish date |
| `genres` | `List[str]` | Genres |
| `themes` | `List[str]` | Themes |
| `demographics` | `List[str]` | Demographics |
| `score` | `Optional[float]` | Score |
| `scored_by` | `Optional[int]` | Number of scorers |
| `ranked` | `Optional[int]` | Rank |
| `popularity` | `Optional[int]` | Popularity rank |
| `members` | `Optional[int]` | Members |
| `favorites` | `Optional[int]` | Favorites |
| `synopsis` | `str` | Synopsis |
| `background` | `str` | Background notes |
| `authors` | `List[AuthorRole]` | Author entries with roles |
| `author_ids` | `Dict[str, int]` | MAL id of each author |
| `serialization` | `List[str]` | Magazine names |
| `related` | `Dict[str, List[RelatedEntry]]` | Related entries |

---

## CharacterCard

`CharacterCard` is the summary returned by `search_characters`.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL character ID |
| `name` | `str` | Character name |
| `url` | `str` | Character page URL |
| `image_url` | `str` | Character image |
| `anime_count` | `int` | Number of anime appearances |
| `manga_count` | `int` | Number of manga appearances |
| `favorites` | `int` | Favorites count |

`.get()` returns `Character`.

---

## Character

`Character` is the full detail object returned by `get_character`.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL ID |
| `name` | `str` | Name |
| `url` | `str` | Page URL |
| `japanese_name` | `str` | Japanese name, empty if not provided |
| `about` | `str` | Character description, truncated at 2000 chars |
| `image_url` | `str` | Image URL |
| `anime_roles` | `List[CharacterAnimeRole]` | Anime appearances |
| `manga_roles` | `List[CharacterMangaRole]` | Manga appearances |
| `voice_actors` | `List[VoiceActorEntry]` | Voice actors by language |

---

## PersonCard

`PersonCard` is the summary returned by `search_people`.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL person ID |
| `name` | `str` | Person name |
| `url` | `str` | Profile URL |
| `image_url` | `str` | Photo URL |

`.get()` returns `Person`.

---

## Person

`Person` is the full detail object returned by `get_person`.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL ID |
| `name` | `str` | Name |
| `url` | `str` | Profile URL |
| `japanese_name` | `str` | Japanese name |
| `birthday` | `str` | Birthday string, empty if private |
| `hometown` | `str` | Hometown, empty if not listed |
| `about` | `str` | Biography, truncated at 2000 chars |
| `image_url` | `str` | Photo URL |
| `va_roles` | `List[VARole]` | Voice acting credits |
| `staff_roles` | `List[StaffAnimeRole]` | Anime staff credits |

---

## SeasonalAnimeCard

Returned by `seasonal_anime()` and `season_schedule()`.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL ID |
| `title` | `str` | Title |
| `url` | `str` | Page URL |
| `image_url` | `str` | Cover image |
| `type` | `str` | Format (TV, Movie, OVA, ONA) |
| `source` | `str` | Source material |
| `episodes` | `Optional[int]` | Episode count, `None` if unknown |
| `studios` | `List[str]` | Studios |
| `genres` | `List[str]` | Genres |
| `score` | `Optional[float]` | Score, `None` if not yet scored |
| `members` | `Optional[int]` | Members |
| `synopsis` | `str` | Short synopsis |

---

## AnimeListEntry / MangaListEntry

Returned by `get_user_anime_list` / `get_user_manga_list`.

### AnimeListEntry

Each entry describes one anime on a user's list.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL ID |
| `title` | `str` | Anime title |
| `score` | `Optional[int]` | User score 1 to 10, `None` if not scored |
| `status` | `int` | Status code (see user docs) |
| `status_label` | `str` (property) | Human-readable status |
| `episodes_watched` | `int` | Episodes watched |
| `total_episodes` | `Optional[int]` | Total episodes in series |
| `image_url` | `str` | Cover image |
| `url` | `str` | MAL page URL |

### MangaListEntry

Each entry describes one manga on a user's list.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL ID |
| `title` | `str` | Manga title |
| `score` | `Optional[int]` | User score |
| `status` | `int` | Status code |
| `status_label` | `str` (property) | Human-readable status |
| `chapters_read` | `int` | Chapters read |
| `total_chapters` | `Optional[int]` | Total chapters |
| `volumes_read` | `int` | Volumes read |
| `total_volumes` | `Optional[int]` | Total volumes |
| `image_url` | `str` | Cover image |
| `url` | `str` | MAL page URL |

`status_label` maps numeric codes to strings: 1=Watching, 2=Completed, 3=On Hold, 4=Dropped, 6=Plan to Watch (or analogous manga variants).

---

## UserProfile

`UserProfile` is the full profile object returned by `get_user_profile`.

| Field | Type | Description |
|-------|------|-------------|
| `username` | `str` | MAL username |
| `url` | `str` | Profile URL |
| `image_url` | `str` | Avatar URL, empty if default |
| `about` | `str` | About text, truncated at 1000 chars |
| `last_online` | `str` | Last online string |
| `gender` | `str` | Gender, empty if not set |
| `birthday` | `str` | Birthday, empty if not set |
| `location` | `str` | Location, empty if not set |
| `website` | `str` | Website URL, empty if not set |
| `joined` | `str` | Join date string |
| `anime_stats` | `AnimeStats` | Anime statistics |
| `manga_stats` | `MangaStats` | Manga statistics |
| `favorites` | `UserFavorites` | Favorited entries |

---

## AnimeStats / MangaStats

### AnimeStats

`AnimeStats` counts a user's anime list entries by status.

| Field | Type | Description |
|-------|------|-------------|
| `watching` | `int` | Entries with status=Watching |
| `completed` | `int` | Completed entries |
| `on_hold` | `int` | On-hold entries |
| `dropped` | `int` | Dropped entries |
| `plan_to_watch` | `int` | Plan-to-watch entries |
| `total_entries` | `int` | Total list entries |
| `days_watched` | `float` | Cumulative days watched |
| `mean_score` | `float` | Mean score across scored entries |

### MangaStats

Same shape, with `reading` / `plan_to_read` / `days_read` instead of anime equivalents.

---

## UserFavorites

`UserFavorites` groups the entries a user marked as favorites, by entry type.

| Field | Type | Description |
|-------|------|-------------|
| `anime` | `List[FavoriteAnime]` | Favorite anime |
| `manga` | `List[FavoriteManga]` | Favorite manga |
| `characters` | `List[FavoriteCharacter]` | Favorite characters |
| `people` | `List[FavoritePerson]` | Favorite people |

### FavoriteAnime / FavoriteManga

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL ID |
| `title` | `str` | Title |
| `url` | `str` | Page URL |
| `image_url` | `str` | Cover image |
| `type` | `str` | Format, empty if not parsed |
| `start_year` | `Optional[int]` | Start year, `None` if not parsed |

### FavoriteCharacter

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL character ID |
| `name` | `str` | Character name |
| `url` | `str` | Character page URL |
| `image_url` | `str` | Character image |
| `anime_title` | `str` | Source anime title, empty if not parsed |
| `anime_url` | `str` | Source anime URL, empty if not parsed |

### FavoritePerson

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL person ID |
| `name` | `str` | Person name |
| `url` | `str` | Profile URL |
| `image_url` | `str` | Photo URL |

---

## Other types

| Type | Fields |
| :--- | :--- |
| `AnimeScoreStats` | `score_1` to `score_10`, `watching`, `completed`, `on_hold`, `dropped`, `plan_to_watch`. Also `total_scored` and `scores` |
| `AnimeVideo` | `title`, `url`, `thumbnail_url`, `video_type` |
| `NewsEntry` | `title`, `url`, `author`, `date`, `intro`, `image_url`, `comments` |
| `ExternalIds` | `mal_id`, `anilist_id`, `anidb_id`, `imdb`, `tmdb_tv`, `tvdb`, `extra`. See [ids of other services](arm.md) |

`ExternalIds` is in `pymal.models`.

---

## Supporting types

These types appear nested inside the models above.

### RelatedEntry

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | MAL ID |
| `title` | `str` | Title |
| `url` | `str` | Page URL |
| `entry_type` | `str` | `"anime"` or `"manga"` |

### CharacterRole (in Anime.characters)

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | Character MAL ID |
| `name` | `str` | Character name |
| `url` | `str` | Character URL |
| `image_url` | `str` | Image URL |
| `role` | `str` | `"Main"` or `"Supporting"` |
| `voice_actor_name` | `str` | Japanese VA name, empty if none |
| `va_url` | `str` | VA profile URL |
| `va_image_url` | `str` | always empty |

### StaffRole (in Anime.staff)

Each entry names one crew member and their production role.

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | Person MAL ID |
| `name` | `str` | Person name |
| `url` | `str` | Profile URL |
| `image_url` | `str` | Photo URL |
| `role` | `str` | Staff role, e.g. `"Director"` |

### AuthorRole (in Manga.authors)

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | Person MAL ID |
| `name` | `str` | Person name |
| `url` | `str` | Profile URL |
| `role` | `str` | `"Story"`, `"Art"`, or `"Story & Art"` |

### VARole (in Person.va_roles)

Each entry links one character to the anime the person voiced them in.

| Field | Type | Description |
|-------|------|-------------|
| `character_name` | `str` | Character name |
| `character_url` | `str` | Character URL |
| `anime_title` | `str` | Anime title |
| `anime_url` | `str` | Anime URL |
| `role` | `str` | `"Main"` or `"Supporting"` |

### StaffAnimeRole (in Person.staff_roles)

| Field | Type | Description |
|-------|------|-------------|
| `anime_title` | `str` | Anime title |
| `anime_url` | `str` | Anime URL |
| `role` | `str` | Staff role |

### VoiceActorEntry (in Character.voice_actors)

| Field | Type | Description |
|-------|------|-------------|
| `name` | `str` | VA name |
| `url` | `str` | Profile URL |
| `image_url` | `str` | Photo URL |
| `language` | `str` | Language, e.g. `"Japanese"` |

### EpisodeEntry

Each entry describes one aired episode, from `get_anime_episodes`.

| Field | Type | Description |
|-------|------|-------------|
| `number` | `int` | Episode number |
| `title` | `str` | English title |
| `japanese_title` | `str` | Japanese title |
| `aired` | `str` | Air date string |
| `discussion_url` | `str` | MAL episode discussion URL |

### ReviewCard

Each entry is one user review, from `get_anime_reviews`.

| Field | Type | Description |
|-------|------|-------------|
| `author` | `str` | Reviewer username |
| `author_url` | `str` | Profile URL |
| `score` | `Optional[int]` | Score given by reviewer |
| `helpful_count` | `int` | Number of helpful votes |
| `created_at` | `str` | Date string |
| `summary` | `str` | Review text, truncated at 500 chars |
| `url` | `str` | Review permalink |

### RecommendationCard

| Field | Type | Description |
|-------|------|-------------|
| `mal_id` | `int` | Recommended anime MAL ID |
| `title` | `str` | Title |
| `url` | `str` | Page URL |
| `image_url` | `str` | Cover image |
| `num_recommendations` | `int` | Number of users who recommended this |

### CharacterAnimeRole / CharacterMangaRole

Fields: `anime_title`/`manga_title`, `anime_url`/`manga_url`, `image_url`, `role`.

---
[← Prev](user.md) · [Home](index.md) · [Next →](transport.md)
