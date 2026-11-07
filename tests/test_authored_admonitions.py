"""Authored callout bodies must survive the Markdown structure."""

from pathlib import Path

import markdown


def test_capture_knowledge_result_has_a_title_and_body() -> None:
    source = Path("docs/objective/capture-knowledge.md").read_text()
    html = markdown.markdown(source, extensions=["admonition"])
    start = html.index('<div class="admonition success">')
    callout = html[start : html.index("</div>", start)]
    assert '<p class="admonition-title">The Result: A New League of Use Cases</p>' in callout
    assert "By capturing" in callout
    assert "Intelligence" in callout
    assert 'href="strategic-usecases.md#complex-construction-project-quotations"' in callout
