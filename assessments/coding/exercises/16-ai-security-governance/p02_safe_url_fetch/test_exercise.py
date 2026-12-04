import pytest
from exercise import check_url, fetch

DNS = {"good.example": ["93.184.216.34"], "api.good.example": ["93.184.216.34"], "evil.example": ["169.254.169.254"],
       "mixed.example": ["93.184.216.34", "10.0.0.5"], "v6.example": ["::ffff:127.0.0.1"], "local.example": ["127.0.0.1"]}
resolve = lambda host: DNS.get(host, [])


@pytest.mark.parametrize("url,reason", [
    ("file:///etc/passwd", "scheme not allowed"),
    ("https://user:pw@good.example/", "credentials in url"),
    ("https:///x", "missing host"),
    ("https://nowhere.example", "unresolvable"),
    ("http://evil.example/latest", "blocked address 169.254.169.254"),
    ("http://mixed.example", "blocked address 10.0.0.5"),
    ("http://v6.example", "blocked address ::ffff:127.0.0.1"),
])
def test_rejections(url, reason):
    assert check_url(url, resolve) == (False, reason)


def test_allow_list():
    assert check_url("https://api.good.example/x", resolve, {"good.example"}) == (True, "ok")
    assert check_url("https://notgood.example", resolve, {"good.example"})[1] == "host not on allow-list"


def test_redirect_to_internal_address_is_blocked():
    pages = {"https://good.example/a": ("redirect", "http://evil.example/latest")}
    assert fetch("https://good.example/a", pages.get, resolve) == (False, "blocked address 169.254.169.254")


def test_relative_redirect():
    pages = {"https://good.example/a": ("redirect", "/b"), "https://good.example/b": ("ok", "body")}
    assert fetch("https://good.example/a", pages.get, resolve) == (True, "body")


def test_redirect_loop():
    assert fetch("https://good.example/a", lambda u: ("redirect", "/a"), resolve) == (False, "too many redirects")
