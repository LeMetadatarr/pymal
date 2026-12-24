"""A title search tells "no match" from a page that is not a search page."""
import pytest
import requests

import pymal
from pymal import transport

NO_TITLES = """<div class="normal_header">Search Results</div>
        <div>No titles that matched your query were found.</div>"""
FOUND = """<div class="js-categories-seasonal js-block-list list"><table><tr>
<td><a href="https://myanimelist.net/{kind}/1/X"><img data-src="x.jpg"></a></td>
<td><a class="hoverinfo_trigger fw-b" href="https://myanimelist.net/{kind}/1/X"><strong>X</strong></a></td>
<td>TV</td><td>26</td><td>8.75</td></tr></table></div>"""
SEARCHES = [pymal.search_anime, pymal.search_manga]


@pytest.fixture
def answer(monkeypatch):
    """Set the page that MyAnimeList sends."""
    response = requests.Response()
    response.url = "https://myanimelist.net/"

    class Session:
        def get(self, url, **kwargs):
            return response

    def set_page(status, text):
        response.status_code, response._content = status, text.encode()

    monkeypatch.setattr(transport, "_session", Session())
    monkeypatch.setattr(transport, "_min_delay", 0.0)
    return set_page


@pytest.mark.xfail(strict=True, raises=pytest.fail.Exception, reason="pymal#25")
@pytest.mark.parametrize("status", [200, 202])
@pytest.mark.parametrize("find", SEARCHES)
def test_a_page_without_results_block_raises(answer, find, status):
    answer(status, "<html><title>Just a moment...</title></html>")
    with pytest.raises(ValueError, match="search page"):
        find("X")


@pytest.mark.xfail(strict=True, raises=requests.HTTPError, reason="pymal#25")
@pytest.mark.parametrize("find", SEARCHES)
def test_the_404_page_of_a_search_without_match_is_an_empty_answer(answer, find):
    answer(404, NO_TITLES)
    assert find("zzqxjvkwqpp") == []


@pytest.mark.parametrize("find", SEARCHES)
def test_the_200_page_of_a_search_without_match_is_an_empty_answer(answer, find):
    answer(200, NO_TITLES)
    assert find("zzqxjvkwqpp") == []


@pytest.mark.parametrize("status, text", [(404, "<html>gone</html>"), (403, NO_TITLES), (503, "")])
@pytest.mark.parametrize("find", SEARCHES)
def test_an_error_status_still_raises(answer, find, status, text):
    answer(status, text)
    with pytest.raises(requests.HTTPError):
        find("X")


@pytest.mark.parametrize("find, kind", list(zip(SEARCHES, ["anime", "manga"])))
def test_the_rows_of_a_results_block(answer, find, kind):
    answer(200, FOUND.format(kind=kind))
    assert [(card.mal_id, card.title) for card in find("X")] == [(1, "X")]
