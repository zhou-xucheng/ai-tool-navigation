#!/usr/bin/env python3
"""Check catalogue URL reachability without changing verification status."""

from __future__ import annotations

import argparse
import json
import ssl
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from validate_data import load_tools

USER_AGENT = "AI-Tool-Index-Source-Audit/2.0 (+local-maintenance-check)"


def check_url(url: str, timeout: float = 8.0) -> dict[str, object]:
    request = Request(url, headers={"User-Agent": USER_AGENT}, method="GET")
    try:
        with urlopen(request, timeout=timeout, context=ssl.create_default_context()) as response:
            return {
                "url": url,
                "reachable": 200 <= response.status < 400,
                "status": response.status,
                "final_url": response.geturl(),
                "content_type": response.headers.get_content_type(),
                "error": None,
            }
    except HTTPError as error:
        redirected = 300 <= error.code < 400
        return {
            "url": url,
            "reachable": redirected,
            "status": error.code,
            "final_url": error.geturl(),
            "content_type": error.headers.get_content_type() if error.headers else None,
            "error": None if redirected else f"HTTP {error.code}",
        }
    except (URLError, TimeoutError, ssl.SSLError, OSError) as error:
        return {
            "url": url,
            "reachable": False,
            "status": None,
            "final_url": None,
            "content_type": None,
            "error": str(error),
        }


def audit(tools: list[dict], timeout: float = 8.0, workers: int = 8) -> dict[str, object]:
    urls = sorted({
        url
        for tool in tools
        for url in [tool["official_url"], tool["source_url"], *tool.get("evidence_urls", [])]
    })
    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(lambda url: check_url(url, timeout), urls))
    reachable = sum(bool(result["reachable"]) for result in results)
    return {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "scope": "HTTP reachability only; not content or claim verification",
        "total_urls": len(results),
        "reachable": reachable,
        "unreachable_or_blocked": len(results) - reachable,
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit official/source URL reachability")
    parser.add_argument("path", nargs="?", default="data/tools.json")
    parser.add_argument("--output", type=Path, default=Path("work/source-audit.json"))
    parser.add_argument("--timeout", type=float, default=8.0)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    report = audit(load_tools(Path(args.path)), timeout=args.timeout, workers=args.workers)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Checked {report['total_urls']} unique URLs: {report['reachable']} reachable, "
        f"{report['unreachable_or_blocked']} unreachable or blocked"
    )
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
