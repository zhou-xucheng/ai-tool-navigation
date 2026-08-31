import hashlib
import json
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class BrowserEvidenceTests(unittest.TestCase):
    def test_manifest_binds_three_real_png_screenshots(self):
        manifest = json.loads((ROOT / "docs" / "browser-evidence.json").read_text(encoding="utf-8"))
        self.assertEqual("ai-tool-navigation-browser-evidence", manifest["format"])
        self.assertEqual(2, manifest["version"])
        self.assertEqual(3, len(manifest["screenshots"]))
        self.assertIn("do not prove GitHub Pages deployment", manifest["evidence_boundary"])
        expected_paths = {
            "docs/images/catalogue-desktop.png",
            "docs/images/catalogue-mobile.png",
            "docs/images/catalogue-filtered.png",
        }
        self.assertEqual(expected_paths, {item["path"] for item in manifest["screenshots"]})
        for item in manifest["screenshots"]:
            path = ROOT / item["path"]
            content = path.read_bytes()
            self.assertEqual(item["sha256"], hashlib.sha256(content).hexdigest())
            self.assertEqual(item["byte_length"], len(content))
            self.assertEqual(b"\x89PNG\r\n\x1a\n", content[:8])
            width, height = struct.unpack(">II", content[16:24])
            self.assertEqual((item["viewport"]["width"], item["viewport"]["height"]), (width, height))
            self.assertEqual(item["viewport"]["width"], item["layout"]["inner_width"])
            self.assertLessEqual(
                item["layout"]["document_scroll_width"], item["layout"]["inner_width"]
            )
            self.assertEqual(200, item["layout"]["http_status"])
            self.assertEqual(0, item["layout"]["console_error_count"])

        mobile = next(item for item in manifest["screenshots"] if item["path"].endswith("mobile.png"))
        self.assertGreaterEqual(mobile["layout"]["minimum_action_height"], 44)

    def test_filtered_evidence_records_shareable_url_state(self):
        manifest = json.loads((ROOT / "docs" / "browser-evidence.json").read_text(encoding="utf-8"))
        filtered = next(item for item in manifest["screenshots"] if item["path"].endswith("filtered.png"))
        self.assertEqual("/?category=video&price=free%2Bpaid", filtered["url_path"])
        self.assertIn("Runway and Pika", filtered["expected_state"])
        self.assertEqual(2, filtered["layout"]["visible_tool_count"])
        self.assertEqual("显示 2 / 47 条工具", filtered["layout"]["result_text"])


if __name__ == "__main__":
    unittest.main()
