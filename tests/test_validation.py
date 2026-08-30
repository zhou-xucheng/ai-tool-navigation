import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_data import load_tools, validate_tools  # noqa: E402


class ValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tools = load_tools(ROOT / "data" / "tools.json")

    def test_catalogue_has_no_schema_errors(self):
        errors, _ = validate_tools(self.tools)
        self.assertEqual([], errors)

    def test_duplicate_name_is_rejected(self):
        tools = copy.deepcopy(self.tools[:2])
        tools[1]["name"] = tools[0]["name"]
        errors, _ = validate_tools(tools)
        self.assertTrue(any("duplicate name" in error for error in errors))

    def test_missing_official_url_is_rejected(self):
        tools = copy.deepcopy(self.tools[:1])
        tools[0]["official_url"] = ""
        errors, _ = validate_tools(tools)
        self.assertTrue(any("official_url" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
