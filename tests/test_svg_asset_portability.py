"""Authored DIKW diagrams retain their labels and geometry without remote fonts."""

import hashlib
import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEOMETRY = {
    "dikw-revised.svg": "fddb1f6aeb7f6feb4cbd9ef8bd1ca30c7b2d20e45d264937941871de890779fe",
    "dikw-revised-dark.svg": "688c0e39a4a0b8cfac615b783827f0a7073f688d88bc2ca74f472ba1c4809117",
}


class SvgAssetPortability(unittest.TestCase):
    def test_dikw_diagrams_preserve_geometry_and_use_local_metric_compatible_fonts(self):
        for name, expected in GEOMETRY.items():
            with self.subTest(name=name):
                source = (ROOT / "docs/assets" / name).read_text()
                self.assertFalse("<!DOCTYPE" in source, f"{name}: external DTD")
                self.assertFalse("@font-face" in source, f"{name}: embedded font registrations")
                self.assertFalse("mirostatic.com" in source, f"{name}: remote font dependency")
                rows = []
                labels = 0
                for element in ET.fromstring(source).iter():
                    self.assertFalse(
                        element.tag.endswith("}use"), f"{name}: unresolved SVG instance"
                    )
                    if element.tag.endswith("}style"):
                        continue
                    if element.tag.endswith("}text") and element.text:
                        labels += 1
                        self.assertEqual(
                            element.attrib["font-family"], "Liberation Sans, Arial, sans-serif"
                        )
                    rows.append(
                        [
                            element.tag,
                            sorted((k, v) for k, v in element.attrib.items() if k != "font-family"),
                            element.text if element.tag.endswith("}text") else None,
                        ]
                    )
                self.assertEqual(labels, 15)
                self.assertEqual(
                    hashlib.sha256(
                        json.dumps(rows, ensure_ascii=False, sort_keys=True).encode()
                    ).hexdigest(),
                    expected,
                )

    def test_home_flow_keeps_the_original_two_row_panel_in_both_themes(self):
        for name in ("method-home-flow.svg", "method-home-flow-dark.svg"):
            with self.subTest(name=name):
                image = ET.parse(ROOT / "docs/diagrams/fletcher" / name).getroot()
                _, _, width, height = map(float, image.attrib["viewBox"].split())
                self.assertGreater(height / width, 0.5, "expected the two-row flow panel")
