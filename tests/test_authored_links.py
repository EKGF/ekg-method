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


def test_ontology_diagram_links_have_explicit_tab_destinations() -> None:
    root = Path("docs")
    targets = set()
    for diagram in (root / "diagrams/src").glob("*.puml"):
        targets.update(re.findall(r"\[\[(/[^\]\s]+#ontology(?:-model)?)\]\]", diagram.read_text()))
    assert targets
    for target in sorted(targets):
        route, anchor = target.split("#", 1)
        route = route.strip("/")
        page = root / route / "index.md"
        if not page.exists():
            page = root / f"{route}.md"
        assert f'id="{anchor}"' in page.read_text(), target
