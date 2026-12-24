# Transport and HTTP Configuration
<!-- agent-hint
covers: session, pause, errors
source: pymal/transport.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: index.md
-->

## set_delay(seconds)

```py
pymal.set_delay(3.0)
```

Sets the minimum delay between consecutive HTTP requests. The default is 1.5 seconds. MAL can answer 429 or 403 when requests come too fast. Use a longer pause for many requests.

The pause is for all calls of pymal, except those of [`pymal.arm`](arm.md).

## Errors

An HTTP error status raises `requests.HTTPError`, or `curl_cffi.requests.exceptions.HTTPError` when `curl-cffi` is installed. Catch `OSError` for both. A parser raises no error: a page that is not the expected one, such as a block page with status 200, gives empty fields or an empty list. Check for this in a long run. `search_anime()` and `search_manga()` do this check: they raise `ValueError` for such a page. A search without match gives an empty list, also when MAL sends it with status 404.

---

## reset_session()

```py
pymal.reset_session()
```

Destroys the current HTTP session and forces a new one to be created on the next request. Use this after receiving a ban response (403/429) to get a fresh session with a new connection pool, or when switching proxy configurations at runtime.

---

## curl-cffi stealth mode

Install the optional dependency from your [clone](quickstart.md#install) of pymal:

```bash
uv pip install --prerelease=allow ".[stealth]"   # in the clone
```

When `curl-cffi` is installed, pymal uses it in place of `requests`, with the TLS fingerprint of a browser. It takes the first of `firefox120`, `firefox135`, `chrome124` and `chrome136` that the installed version has.

---

## PYMAL_TRANSPORT=unblock

pymal then uses an `unblock_requests.CloudflareSession`. Nothing selects it except this value:
an installed `unblock_requests` alone changes nothing.

```bash
uv pip install --prerelease=allow ".[stealth]"   # in the clone
export PYMAL_TRANSPORT=unblock
```

Use it when MAL answers with a challenge page that the default session cannot pass. To send
blocked pages to a [FlareSolverr](https://github.com/FlareSolverr/FlareSolverr) server, set
`PYMAL_FLARESOLVERR_URL` and `PYMAL_FLARESOLVERR_FALLBACK=1`.

Limits:

- It recognises Cloudflare and Fastly challenges and generic block pages only. It is not tested
  against a live MAL block.
- A detected challenge raises `requests.HTTPError`, and network errors raise
  `requests.ConnectionError` or `requests.Timeout`.
- A proxy from the environment, `session.proxies` or `proxies=` applies. For the order and the cases
  where a request can still go direct, see
  [proxies in unblock_requests](https://github.com/LeMetadatarr/unblock_requests/blob/dev/docs/proxies.md).
- The Wayback Machine is off. `PYMAL_WAYBACK_FALLBACK=1` turns it on, and a failed or blocked
  request can then return an old archived page.
- Without `unblock_requests`, the first request raises `ImportError`.
- `PYMAL_FLARESOLVERR_*` and `PYMAL_WAYBACK_FALLBACK` have an effect with this value only.

---

## Using proxies

pymal does not have a built-in proxy setting. Inject proxies by patching the session after creation:

```py
import pymal
from pymal.transport import get_session

session = get_session()
session.proxies = {
    "http": "http://user:pass@proxy.example.com:8080",
    "https": "http://user:pass@proxy.example.com:8080",
}
```

Call `pymal.reset_session()` before this to ensure a fresh session. Because `get_session()` is lazy, call it once to trigger creation, then mutate the returned object.

---

## Caching responses

Use `requests-cache` to cache responses to disk and avoid re-fetching pages during development:

```bash
uv pip install requests-cache
```

```py
import requests_cache
import pymal
from pymal.transport import get_session

requests_cache.install_cache("mal_cache", expire_after=3600)
session = get_session()
```

`requests-cache` patches `requests.Session`, so it takes effect automatically. This does not work when `curl-cffi` is the active session backend.

For `curl-cffi` caching, write a wrapper that serializes responses to disk and checks the cache before it calls `get_html`.

---
[← Prev](models.md) · [Home](index.md) · [Next →](arm.md)
