"""Session selection with and without the optional ``unblock_requests`` package."""
import sys
import types

import pytest
import requests

from pymal import transport


class FakeCloudflare(requests.Session):
    def __init__(self, **kwargs):
        super().__init__()
        self.kwargs = kwargs


def _install(monkeypatch, cls):
    module = types.ModuleType("unblock_requests")
    module.CloudflareSession = cls
    monkeypatch.setitem(sys.modules, "unblock_requests", module)


def _remove(monkeypatch):
    monkeypatch.setitem(sys.modules, "unblock_requests", None)


def test_extra_present_selects_cloudflare_session(monkeypatch):
    _install(monkeypatch, FakeCloudflare)
    session = transport._make_session()
    assert type(session) is FakeCloudflare
    assert session.kwargs == {"env_prefix": "PYMAL", "wayback_fallback": True}
    assert session.headers["Referer"] == "https://myanimelist.net/"

def test_extra_absent_selects_fallback(monkeypatch):
    _remove(monkeypatch)
    session = transport._make_session()
    assert type(session) is not FakeCloudflare
    assert session.headers["Referer"] == "https://myanimelist.net/"

def test_construction_error_is_not_hidden(monkeypatch):
    def broken(**kwargs):
        raise ValueError("bad configuration")

    _install(monkeypatch, broken)
    with pytest.raises(ValueError, match="bad configuration"):
        transport._make_session()


def test_injected_session_wins(monkeypatch):
    def forbidden(**kwargs):
        raise AssertionError("a default session was built")

    _install(monkeypatch, forbidden)
    mine = requests.Session()
    monkeypatch.setattr(transport, "_session", mine)
    assert transport.get_session() is mine
