from pathlib import Path
import re


def test_multi_section_method_pages_use_the_default_outline() -> None:
    docs = Path(__file__).resolve().parents[1] / "docs"
    hidden_outlines = []
    for chapter in ("objective", "process"):
        for page in sorted((docs / chapter).rglob("*.md")):
            source = page.read_text(encoding="utf-8")
            if not source.startswith("---\n"):
                continue
            _, front_matter, body = source.split("---\n", maxsplit=2)
            section_headings = re.findall(r"^#{2,3} +\S", body, re.MULTILINE)
            if len(section_headings) > 1 and re.search(
                r"^hide:\n(?: +-[^\n]*\n)*? +- toc\s*$", front_matter, re.MULTILINE
            ):
                hidden_outlines.append(page.relative_to(docs).as_posix())

    assert hidden_outlines == []
