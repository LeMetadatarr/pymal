"""Search functions for anime, manga, characters, and people."""
from __future__ import annotations

from typing import Callable, List
from urllib.parse import quote_plus

from pymal._parse import (
    parse_anime_search,
    parse_character_search,
    parse_manga_search,
    parse_people_search,
)
from pymal.models import AnimeCard, CharacterCard, MangaCard, PersonCard
from pymal.transport import BASE_URL, get_html

_NO_TITLES = "No titles that matched your query were found"


def _title_rows(url: str, parse: Callable[[str], List[dict]]) -> List[dict]:
    """The rows of a title search. MyAnimeList says in the page that no title
    matched, and mostly sends that page with status 404. A page with neither
    rows nor that sentence raises ``ValueError``."""
    try:
        html = get_html(url)
    except OSError as exc:  # the HTTP errors of requests and curl_cffi
        response = getattr(exc, "response", None)
        if getattr(response, "status_code", None) != 404 or _NO_TITLES not in response.text:
            raise
        return []
    rows = parse(html)
    if not rows and _NO_TITLES not in html:
        raise ValueError(f"not a MyAnimeList search page: {url}")
    return rows


def search_anime(
    query: str,
    page: int = 1,
    type: int = 0,
    status: int = 0,
    score: int = 0,
) -> List[AnimeCard]:
    offset = (page - 1) * 50 + 1
    url = (
        f"{BASE_URL}/anime.php?q={quote_plus(query)}"
        f"&type={type}&score={score}&status={status}&p={offset}"
    )
    raw = _title_rows(url, parse_anime_search)
    return [
        AnimeCard(
            mal_id=r["mal_id"], title=r["title"], url=r["url"],
            image_url=r["image_url"], score=r["score"], type=r["type"],
            episodes=r["episodes"], status=r["status"],
            season=r["season"], members=r["members"],
        )
        for r in raw
    ]


def search_manga(
    query: str,
    page: int = 1,
    type: int = 0,
    status: int = 0,
) -> List[MangaCard]:
    offset = (page - 1) * 50 + 1
    url = (
        f"{BASE_URL}/manga.php?q={quote_plus(query)}"
        f"&type={type}&status={status}&p={offset}"
    )
    raw = _title_rows(url, parse_manga_search)
    return [
        MangaCard(
            mal_id=r["mal_id"], title=r["title"], url=r["url"],
            image_url=r["image_url"], score=r["score"], type=r["type"],
            volumes=r.get("volumes"), chapters=r.get("chapters"),
            status=r["status"], members=r["members"],
        )
        for r in raw
    ]


def search_characters(query: str) -> List[CharacterCard]:
    url = f"{BASE_URL}/character.php?q={quote_plus(query)}"
    html = get_html(url)
    raw = parse_character_search(html)
    return [
        CharacterCard(
            mal_id=r["mal_id"], name=r["name"], url=r["url"],
            image_url=r["image_url"], anime_count=r["anime_count"],
            manga_count=r["manga_count"], favorites=r["favorites"],
        )
        for r in raw
    ]


def search_people(query: str) -> List[PersonCard]:
    url = f"{BASE_URL}/people.php?q={quote_plus(query)}"
    html = get_html(url)
    raw = parse_people_search(html)
    return [
        PersonCard(
            mal_id=r["mal_id"], name=r["name"],
            url=r["url"], image_url=r["image_url"],
        )
        for r in raw
    ]
