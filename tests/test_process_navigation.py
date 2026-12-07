"""The Process chapter publishes its two views as ordinary documentation pages."""
from pathlib import Path

PROCESS = Path(__file__).resolve().parents[1] / "docs/process"


def test_process_views_have_explicit_sidebar_entries():
    nav = (PROCESS / ".pages.yaml").read_text(encoding="utf-8")
    assert "  - Steps: steps.md\n" in nav
    assert "  - Diagram: diagram.md\n" in nav
    assert [nav.index(f"  - {phase}\n") for phase in ("plan", "build", "run")] == sorted(
        nav.index(f"  - {phase}\n") for phase in ("plan", "build", "run")
    )


def test_process_landing_and_views_use_page_links():
    landing = (PROCESS / "index.md").read_text(encoding="utf-8")
    steps = (PROCESS / "steps.md").read_text(encoding="utf-8")
    diagram = (PROCESS / "diagram.md").read_text(encoding="utf-8")
    assert "[Steps](steps.md)" in landing
    assert "[Diagram](diagram.md)" in landing
    assert all('=== "' not in page for page in (landing, steps, diagram))
    assert all("  - navigation" not in page for page in (landing, steps, diagram))
    assert all(f"]({phase}/index.md)" in steps for phase in ("plan", "build", "run"))
    assert "uctm-process.svg#darkable" in diagram
