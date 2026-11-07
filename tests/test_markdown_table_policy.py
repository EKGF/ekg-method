"""Table rows preserve content while paragraph wrapping stays enforced."""

import subprocess
from pathlib import Path


def test_wide_table_rows_do_not_disable_prose_line_limits(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[1]
    table = tmp_path / "table.md"
    table.write_text(
        "# Comparison\n\n| Aspect | Explanation |\n| --- | --- |\n"
        "| Meaning | " + "A complete comparison must retain every word. " * 3 + "|\n"
    )
    command = [
        str(root / "node_modules/.bin/markdownlint"),
        "--config",
        str(root / ".markdownlint.json"),
    ]
    accepted = subprocess.run(command + [str(table)], cwd=tmp_path, capture_output=True, text=True)
    assert accepted.returncode == 0, accepted.stderr
    prose = tmp_path / "prose.md"
    prose.write_text("# Prose\n\n" + "Prose paragraphs still need wrapping. " * 3 + "\n")
    rejected = subprocess.run(command + [str(prose)], cwd=tmp_path, capture_output=True, text=True)
    assert rejected.returncode != 0
    assert "MD013" in rejected.stderr
