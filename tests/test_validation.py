import copy
import sys
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_data import load_tools, validate_tools  # noqa: E402
from audit_sources import audit, check_url  # noqa: E402
from verification_summary import summarize_verification  # noqa: E402


class ValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tools = load_tools(ROOT / "data" / "tools.json")

    def test_catalogue_has_no_schema_errors(self):
        errors, _ = validate_tools(self.tools)
        self.assertEqual([], errors)

    def test_built_page_imports_the_shared_filter_module(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("import { filterTools } from './site_logic.mjs'", html)
        self.assertIn("filterTools(tools,state)", html)

    def test_every_public_record_has_completed_official_source_verification(self):
        public = [tool for tool in self.tools if tool["status"] != "archived"]
        self.assertEqual(47, len(public))
        self.assertTrue(all(tool["status"] == "verified" for tool in public))
        self.assertTrue(all(tool.get("verified_at") for tool in public))
        self.assertTrue(all(tool.get("evidence_urls") for tool in public))

    def test_verification_freshness_summary_is_complete_as_of_release_date(self):
        from datetime import date

        summary = summarize_verification(self.tools, as_of=date(2026, 8, 31))
        self.assertEqual(50, summary["total_records"])
        self.assertEqual(47, summary["public_records"])
        self.assertEqual(3, summary["archived_records"])
        self.assertEqual(47, summary["verified_public_records"])
        self.assertEqual(47, summary["fresh_verified_public_records"])
        self.assertEqual(0, summary["stale_verified_public_records"])
        self.assertEqual(0, summary["needs_verification_public_records"])
        self.assertEqual("2026-08-30", summary["oldest_verified_at"])
        self.assertEqual("2026-08-31", summary["newest_verified_at"])
        self.assertTrue(summary["freshness_gate_passed"])

    def test_verification_freshness_summary_lists_stale_public_record(self):
        from datetime import date

        tools = copy.deepcopy(self.tools[:1])
        tools[0]["verified_at"] = "2026-01-01"
        summary = summarize_verification(tools, as_of=date(2026, 8, 31))
        self.assertEqual(1, summary["stale_verified_public_records"])
        self.assertEqual(0, summary["fresh_verified_public_records"])
        self.assertEqual(tools[0]["id"], summary["stale_items"][0]["id"])
        self.assertFalse(summary["freshness_gate_passed"])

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

    def test_unverified_item_cannot_claim_a_verification_date(self):
        tools = copy.deepcopy(self.tools[:1])
        tools[0]["status"] = "needs_verification"
        tools[0]["verified_at"] = "2026-08-30"
        errors, _ = validate_tools(tools)
        self.assertTrue(any("must not carry verified_at" in error for error in errors))

    def test_verified_item_requires_traceable_evidence_urls(self):
        tools = copy.deepcopy(self.tools[:1])
        tools[0].pop("evidence_urls")
        errors, _ = validate_tools(tools)
        self.assertTrue(any("require evidence_urls" in error for error in errors))

    def test_verified_source_must_appear_in_evidence_urls(self):
        tools = copy.deepcopy(self.tools[:1])
        tools[0]["source_url"] = "https://example.com/not-in-evidence"
        errors, _ = validate_tools(tools)
        self.assertTrue(any("source_url must be included" in error for error in errors))

    def test_source_audit_records_redirected_reachable_url(self):
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):  # noqa: N802
                if self.path == "/redirect":
                    self.send_response(302)
                    self.send_header("Location", "/ok")
                    self.end_headers()
                elif self.path == "/permanent-without-location":
                    self.send_response(308)
                    self.end_headers()
                else:
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html")
                    self.end_headers()
                    self.wfile.write(b"ok")

            def log_message(self, *_args):
                return

        server = HTTPServer(("127.0.0.1", 0), Handler)
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            result = check_url(f"http://127.0.0.1:{server.server_port}/redirect")
            self.assertTrue(result["reachable"])
            self.assertTrue(str(result["final_url"]).endswith("/ok"))
            permanent = check_url(f"http://127.0.0.1:{server.server_port}/permanent-without-location")
            self.assertTrue(permanent["reachable"])
            self.assertEqual(308, permanent["status"])
            report = audit([{
                "official_url": f"http://127.0.0.1:{server.server_port}/ok",
                "source_url": f"http://127.0.0.1:{server.server_port}/ok",
                "evidence_urls": [f"http://127.0.0.1:{server.server_port}/evidence"],
            }], timeout=1, workers=1)
            self.assertEqual(2, report["total_urls"])
            self.assertEqual(2, report["reachable"])
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
