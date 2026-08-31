#!/usr/bin/env python3
"""Capture repeatable Chromium screenshots and bind them to layout metrics."""

from __future__ import annotations

import hashlib
import http.server
import json
import os
import shutil
import struct
import subprocess
import threading
from datetime import datetime, timezone
from functools import partial
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "images"
MANIFEST = ROOT / "docs" / "browser-evidence.json"
CAPTURE_HELPER = ROOT / "scripts" / "capture_page.cjs"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        return

    def copyfile(self, source, outputfile):
        try:
            super().copyfile(source, outputfile)
        except (BrokenPipeError, ConnectionResetError):
            return


def find_node() -> str:
    candidate = os.environ.get("BROWSER_EVIDENCE_NODE") or shutil.which("node")
    if not candidate or not Path(candidate).is_file():
        raise RuntimeError("Node.js not found; set BROWSER_EVIDENCE_NODE")
    return str(candidate)


def find_chromium() -> str:
    candidates = [
        os.environ.get("BROWSER_EVIDENCE_CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return str(candidate)
    raise RuntimeError("Chrome/Chromium not found; set BROWSER_EVIDENCE_CHROME")


def png_size(path: Path) -> tuple[int, int]:
    header = path.read_bytes()[:24]
    if len(header) != 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise RuntimeError(f"not a PNG file: {path}")
    return struct.unpack(">II", header[16:24])


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def capture(node: str, browser: str, base_url: str, specification: dict) -> dict:
    output = OUTPUT / specification["filename"]
    width, height = specification["viewport"]
    url = f"{base_url}{specification['path']}"
    completed = subprocess.run(
        [node, str(CAPTURE_HELPER), browser, url, str(output), str(width), str(height)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=45,
    )
    if completed.returncode != 0 or not output.is_file():
        raise RuntimeError(f"browser screenshot failed for {url}: {completed.stderr.strip()}")
    layout = json.loads(completed.stdout.strip().splitlines()[-1])
    if layout["inner_width"] != width or layout["document_scroll_width"] > width:
        raise RuntimeError(f"horizontal overflow at {width}px: {layout}")
    if layout["http_status"] != 200 or layout["console_error_count"]:
        raise RuntimeError(f"browser runtime failed for {url}: {layout}")
    if (layout["visible_tool_count"] != specification["expected_visible_tool_count"]
            or layout["result_text"] != specification["expected_result_text"]):
        raise RuntimeError(f"unexpected catalogue state for {url}: {layout}")
    if specification.get("requires_touch_targets") and layout["minimum_action_height"] < 44:
        raise RuntimeError(f"mobile action target below 44px: {layout}")
    png_width, png_height = png_size(output)
    if (png_width, png_height) != (width, height):
        raise RuntimeError(
            f"unexpected screenshot size for {output.name}: {png_width}x{png_height}"
        )
    return {
        "path": output.relative_to(ROOT).as_posix(),
        "url_path": specification["path"],
        "viewport": {"width": width, "height": height},
        "layout": layout,
        "sha256": sha256(output),
        "byte_length": output.stat().st_size,
        "expected_state": specification["expected_state"],
    }


def main() -> int:
    node = find_node()
    browser = find_chromium()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    handler = partial(QuietHandler, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base_url = f"http://127.0.0.1:{server.server_port}"
    try:
        with urlopen(f"{base_url}/", timeout=5) as response:
            if response.status != 200:
                raise RuntimeError(f"local server returned HTTP {response.status}")
        specifications = [
            {
                "filename": "catalogue-desktop.png",
                "path": "/",
                "viewport": (1440, 1000),
                "expected_state": "47 / 47 tools, unfiltered desktop list",
                "expected_visible_tool_count": 47,
                "expected_result_text": "显示 47 / 47 条工具",
            },
            {
                "filename": "catalogue-mobile.png",
                "path": "/",
                "viewport": (390, 844),
                "expected_state": "47 / 47 tools, single-column mobile controls",
                "expected_visible_tool_count": 47,
                "expected_result_text": "显示 47 / 47 条工具",
                "requires_touch_targets": True,
            },
            {
                "filename": "catalogue-filtered.png",
                "path": "/?category=video&price=free%2Bpaid",
                "viewport": (1440, 1000),
                "expected_state": "2 / 47 tools: Runway and Pika",
                "expected_visible_tool_count": 2,
                "expected_result_text": "显示 2 / 47 条工具",
            },
        ]
        screenshots = [capture(node, browser, base_url, item) for item in specifications]
        manifest = {
            "format": "ai-tool-navigation-browser-evidence",
            "version": 2,
            "captured_at": datetime.now(timezone.utc).isoformat(),
            "browser": Path(browser).name,
            "screenshots": screenshots,
            "evidence_boundary": (
                "These files prove a local generated page rendered without horizontal overflow at "
                "the recorded Chromium viewports and URLs. They do not prove GitHub Pages deployment, "
                "public reachability, other browsers, physical-device behavior, or user acceptance."
            ),
        }
        MANIFEST.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(json.dumps(manifest, ensure_ascii=False))
        return 0
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    raise SystemExit(main())
