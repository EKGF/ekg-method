"""Authored DIKW diagrams retain their labels and geometry without remote fonts."""

import hashlib
import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEOMETRY = {
    "dikw-revised.svg": "bf90fc667f645f47df6dc0416c68141f9a480f2ac0e53faa2f275ec98669bd34",
    "dikw-revised-dark.svg": "154aee4524eabf19bc7fb2d10322f1d4a5eadf3d09bf2fc1a771b1de4fea83fb",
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
