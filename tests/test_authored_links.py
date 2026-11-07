"""Authored links keep their actual destinations across Markdown renderers."""

import re
from pathlib import Path
from urllib.parse import urlsplit

import markdown


def test_envision_infrastructure_link_is_an_external_url() -> None:
    source = Path("docs/process/plan/envision.md").read_text()
    target = re.search(r"\]\(([^)]*Infrastructure_as_code[^)]*)\)", source).group(1)
    assert urlsplit(target).scheme == "https"
    html = markdown.markdown(source)
    assert 'href="https://en.wikipedia.org/wiki/Infrastructure_as_code"' in html
