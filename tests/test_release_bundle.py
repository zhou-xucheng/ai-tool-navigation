import json
import sys
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.package_release import package_release, verify_release  # noqa: E402


class ReleaseBundleTests(unittest.TestCase):
    def test_pages_workflow_builds_verified_dist_before_upload(self):
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        for expected in (
            "branches: [main]",
            "actions/checkout@v6",
            "actions/setup-python@v6",
            "python3 scripts/package_release.py package dist",
            "python3 scripts/package_release.py verify dist",
            "actions/configure-pages@v5",
            "actions/upload-pages-artifact@v4",
            "path: dist",
            "actions/deploy-pages@v4",
            "pages: write",
            "id-token: write",
        ):
            self.assertIn(expected, workflow)
        self.assertLess(
            workflow.index("python3 scripts/package_release.py verify dist"),
            workflow.index("actions/upload-pages-artifact@v4"),
        )

    def test_release_bundle_contains_runtime_files_data_and_checksums(self):
        with TemporaryDirectory() as temporary:
            output = Path(temporary) / "release"
            manifest = package_release(output, as_of=date(2026, 8, 31))
            self.assertEqual(
                {"index.html", "site_logic.mjs", "data/tools.json", "release-manifest.json"},
                {path.relative_to(output).as_posix() for path in output.rglob("*") if path.is_file()},
            )
            self.assertTrue(manifest["catalogue"]["freshness_gate_passed"])
            self.assertEqual(47, manifest["catalogue"]["public_records"])
            self.assertTrue(verify_release(output)["valid"])

    def test_release_verifier_rejects_changed_or_unexpected_files(self):
        with TemporaryDirectory() as temporary:
            output = Path(temporary) / "release"
            package_release(output, as_of=date(2026, 8, 31))
            (output / "site_logic.mjs").write_text("changed\n", encoding="utf-8")
            (output / "unexpected.txt").write_text("extra\n", encoding="utf-8")
            result = verify_release(output)
            self.assertFalse(result["valid"])
            self.assertIn("sha256 changed: site_logic.mjs", result["issues"])
            self.assertIn("unexpected files: unexpected.txt", result["issues"])

    def test_manifest_does_not_claim_hosting_proof(self):
        with TemporaryDirectory() as temporary:
            output = Path(temporary) / "release"
            package_release(output, as_of=date(2026, 8, 31))
            manifest = json.loads((output / "release-manifest.json").read_text(encoding="utf-8"))
            self.assertIn("does not prove a hosting upload", manifest["evidence_boundary"])


if __name__ == "__main__":
    unittest.main()
