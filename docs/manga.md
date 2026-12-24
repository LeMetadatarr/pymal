# Manga Endpoints
<!-- agent-hint
covers: manga pages, search, lists
source: pymal/manga.py, pymal/listing.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: index.md
-->

## get_manga(mal_id)

```py
manga = pymal.get_manga(2)
print(manga.title, manga.score)
print("Authors:", [(a.name, a.role) for a in manga.authors])
```

Returns `Manga`. All fields are documented in [models.md](models.md).

---

## search_manga(query, page, type, status)

```py
results = pymal.search_manga("berserk")
results = pymal.search_manga("romance", page=2, type=1)
```

Returns `List[MangaCard]`. No result gives an empty list. A page that is not a search page, such as a challenge page, raises `ValueError`. For other errors, see [Errors](transport.md#errors).

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | `str` | required | Search string |
| `page` | `int` | `1` | Page number |
| `type` | `int` | `0` | Format filter |
| `status` | `int` | `0` | Status filter |

**Type values:**

| Value | Meaning |
|-------|---------|
| `0` | Any |
| `1` | Manga |
| `2` | Novel |
| `3` | One-shot |
| `4` | Doujinshi |
| `5` | Manhwa |
| `6` | Manhua |

**Status values:**

| Value | Meaning |
|-------|---------|
| `0` | Any |
| `1` | Publishing |
| `2` | Finished |
| `3` | Not Yet Published |

---

## top_manga(type, page)

```py
top = pymal.top_manga()
novels = pymal.top_manga(type="novels")
```

Returns `List[MangaCard]`.

**Type values:**

| Value | Meaning |
|-------|---------|
| `"all"` | All manga by score |
| `"manga"` | Standard manga only |
| `"novels"` | Light novels only |
| `"oneshots"` | One-shots only |
| `"doujin"` | Doujinshi only |
| `"manhwa"` | Manhwa only |
| `"manhua"` | Manhua only |
| `"bypopularity"` | By member count |
| `"favorite"` | By favorites count |

---

## manga_genre(genre_id, genre_name, page)

```py
action = pymal.manga_genre(1, "Action")
page2 = pymal.manga_genre(1, "Action", page=2)
```

Returns `List[MangaCard]`.

`iter_manga_genre(genre_id, genre_name="")` gives all pages of a genre. `iter_top_manga(type="all")` gives all of a top list.

## More pages and magazines

| Call | Result |
| :--- | :--- |
| `get_manga_pictures(mal_id)` | list of image addresses |
| `get_manga_news(mal_id)` | list of `NewsEntry` |
| `get_magazine_manga(magazine_id, magazine_name="", page=1)` | one page of `MangaCard` |
| `iter_magazine_manga(magazine_id, magazine_name="")` | all pages |

### Manga genre ids

The address of a genre on the site holds its id: `/manga/genre/58/Gore` is 58. The ids of manga and anime can differ.

1 Action, 2 Adventure, 4 Comedy, 6 Mythology, 7 Mystery, 8 Drama, 9 Ecchi, 10 Fantasy, 11 Strategy Game, 13 Historical, 14 Horror, 17 Martial Arts, 18 Mecha, 20 Parody, 21 Samurai, 22 Romance, 23 School, 24 Sci-Fi, 27 Shounen, 31 Super Power, 32 Vampire, 35 Harem, 37 Supernatural, 38 Military, 39 Detective, 40 Psychological, 41 Seinen, 45 Suspense, 46 Award Winning, 48 Workplace, 50 Adult Cast, 51 Anthropomorphic, 53 Childcare, 55 Delinquents, 57 Gag Humor, 58 Gore, 59 High Stakes Game, 62 Isekai, 69 Organized Crime, 73 Reincarnation, 77 Survival, 79 Time Travel, 83 Urban Fantasy.


---
[← Prev](anime.md) · [Home](index.md) · [Next →](characters_people.md)
