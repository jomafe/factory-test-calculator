"""Static checks on the web page: it must stay self-contained."""

import re
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "web" / "index.html"
CSP = (
    '<meta http-equiv="Content-Security-Policy" '
    "content=\"default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'\">"
)


def _html() -> str:
    return PAGE.read_text(encoding="utf-8")


def test_page_exists_and_has_form():
    html = _html()
    assert 'id="calc-form"' in html
    assert 'id="result"' in html


def test_page_has_history_after_result():
    html = _html()
    assert 'id="history"' in html
    assert html.index('id="history"') > html.index('id="result"')


def test_page_keeps_strict_csp():
    html = _html()
    assert CSP in html
    # A meta CSP only governs what follows it: keep it first in <head>.
    head = html[html.index("<head>") + len("<head>") : html.index(CSP)]
    assert not re.search(r"<(?!meta\b)[a-z]", head, re.IGNORECASE)


def test_page_loads_nothing_external():
    html = _html()
    external = [
        r"(src|href|action|srcset|poster|data)\s*=\s*[\"']?\s*(https?:)?//",
        r"http-equiv\s*=\s*[\"']?refresh",
        r"url\(\s*[\"']?\s*(https?:)?//",
        r"@import",
        r"\bfetch\s*\(",
        r"\bimport\s*\(",
        r"XMLHttpRequest|WebSocket|EventSource|sendBeacon",
    ]
    for pattern in external:
        assert not re.search(pattern, html, re.IGNORECASE), pattern
