from exercise import render


def test_scripts_are_escaped():
    assert "<script>" not in render("<script>alert(1)</script>")


def test_images_are_never_loaded():
    assert "<img" not in render("![a](https://evil.example/?d=secret)")


def test_links_only_to_allowed_hosts_without_parameters():
    assert 'href="https://docs.company.example/leave"' in render("[p](https://docs.company.example/leave)")
    for url in ("https://evil.example/x", "javascript:alert(1)", "http://docs.company.example/x",
                "https://docs.company.example.evil.example/x", "https://docs.company.example/?d=secret"):
        assert "href" not in render(f"[p]({url})")


def test_attribute_injection():
    out = render('[p](https://docs.company.example/"onclick="alert(1))')
    assert 'onclick="' not in out


def test_bold_still_works():
    assert render("**ok** & fine") == "<b>ok</b> &amp; fine"
