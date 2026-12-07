"""The authored profile illustration remains available offline."""

import hashlib
import json
from pathlib import Path


def test_modularity_portrait_is_retained_with_source_provenance() -> None:
    root = Path(__file__).resolve().parents[1]
    body = (root / "docs/objective/modularity.md").read_text()
    assert "![Flyvbjerg](../assets/bent-flyvbjerg.jpg)" in body
    asset = root / "docs/assets/bent-flyvbjerg.jpg"
    provenance = json.loads(asset.with_suffix(".source.json").read_text())
    assert provenance["source"].startswith("https://import.cdn.thinkific.com/")
    assert provenance["sha256"] == hashlib.sha256(asset.read_bytes()).hexdigest()
    assert asset.read_bytes().startswith(b"\xff\xd8\xff")


def test_business_capability_map_is_retained_with_source_provenance() -> None:
    root = Path(__file__).resolve().parents[1]
    body = (root / "docs/objective/align-with-business-strategy.md").read_text()
    assert "![Business Capability Map](../assets/business-capability-map.png)" in body
    asset = root / "docs/assets/business-capability-map.png"
    provenance = json.loads(asset.with_suffix(".source.json").read_text())
    assert provenance["source"].startswith("https://bizzdesign.com/")
    assert provenance["sha256"] == hashlib.sha256(asset.read_bytes()).hexdigest()
    assert asset.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
