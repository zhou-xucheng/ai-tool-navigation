#!/usr/bin/env python3
"""Validate the public AI tool catalogue using only Python's standard library."""

from __future__ import annotations

import argparse
import json
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlparse

ALLOWED_PRICE_MODES = {"free", "paid", "free+paid", "unknown"}
ALLOWED_STATUSES = {"verified", "needs_verification", "archived"}
REQUIRED_FIELDS = {
    "id", "name", "english_name", "category", "price_mode", "summary",
    "icon", "scenes", "tags", "features", "official_url", "source_url",
    "verified_at", "status",
}
FRESHNESS_WINDOW = timedelta(days=180)


def _valid_http_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def validate_tools(tools: object) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(tools, list):
        return ["root: expected an array"], warnings

    ids: set[object] = set()
    names: set[str] = set()
    urls: set[str] = set()
    for index, tool in enumerate(tools):
        label = f"tools[{index}]"
        if not isinstance(tool, dict):
            errors.append(f"{label}: expected an object")
            continue

        missing = sorted(REQUIRED_FIELDS - tool.keys())
        if missing:
            errors.append(f"{label}: missing fields: {', '.join(missing)}")

        tool_id = tool.get("id")
        if not isinstance(tool_id, int) or tool_id <= 0:
            errors.append(f"{label}.id: expected a positive integer")
        elif tool_id in ids:
            errors.append(f"{label}.id: duplicate id {tool_id}")
        ids.add(tool_id)

        name = str(tool.get("name") or "").strip()
        if not name:
            errors.append(f"{label}.name: cannot be empty")
        elif name.casefold() in names:
            errors.append(f"{label}.name: duplicate name {name}")
        names.add(name.casefold())

        official_url = tool.get("official_url")
        source_url = tool.get("source_url")
        if not _valid_http_url(official_url):
            errors.append(f"{label}.official_url: invalid HTTP(S) URL")
        elif official_url in urls:
            warnings.append(f"{label}.official_url: reused URL {official_url}")
        urls.add(str(official_url))
        if not _valid_http_url(source_url):
            errors.append(f"{label}.source_url: invalid HTTP(S) URL")

        if tool.get("price_mode") not in ALLOWED_PRICE_MODES:
            errors.append(f"{label}.price_mode: unsupported value {tool.get('price_mode')!r}")
        if tool.get("status") not in ALLOWED_STATUSES:
            errors.append(f"{label}.status: unsupported value {tool.get('status')!r}")

        verified_at = tool.get("verified_at")
        if verified_at is not None:
            try:
                parsed_date = date.fromisoformat(verified_at)
                if parsed_date > date.today():
                    errors.append(f"{label}.verified_at: cannot be in the future")
                elif date.today() - parsed_date > FRESHNESS_WINDOW:
                    warnings.append(f"{label}.verified_at: older than 180 days")
            except (TypeError, ValueError):
                errors.append(f"{label}.verified_at: expected YYYY-MM-DD or null")
        if tool.get("status") == "verified" and verified_at is None:
            errors.append(f"{label}: verified items require verified_at")
        if tool.get("status") == "needs_verification" and verified_at is not None:
            errors.append(f"{label}: needs_verification items must not carry verified_at")
        if verified_at is None:
            warnings.append(f"{label}: content still needs source verification")

        evidence_urls = tool.get("evidence_urls")
        if evidence_urls is not None:
            if not isinstance(evidence_urls, list) or not evidence_urls:
                errors.append(f"{label}.evidence_urls: expected a non-empty array")
            elif any(not _valid_http_url(url) for url in evidence_urls):
                errors.append(f"{label}.evidence_urls: every item must be a valid HTTP(S) URL")
            elif len(evidence_urls) != len(set(evidence_urls)):
                errors.append(f"{label}.evidence_urls: duplicate URL")
        if tool.get("status") == "verified":
            if not evidence_urls:
                errors.append(f"{label}: verified items require evidence_urls")
            elif source_url not in evidence_urls:
                errors.append(f"{label}: source_url must be included in evidence_urls")

        summary = str(tool.get("summary") or "").strip()
        if not 12 <= len(summary) <= 500:
            errors.append(f"{label}.summary: expected 12-500 characters")

        for field in ("tags", "scenes", "features"):
            value = tool.get(field, [])
            if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
                errors.append(f"{label}.{field}: expected an array of strings")

    return errors, warnings


def load_tools(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate AI tool catalogue data")
    parser.add_argument("path", nargs="?", default="data/tools.json")
    parser.add_argument("--strict-warnings", action="store_true", help="Return non-zero when warnings exist")
    args = parser.parse_args()
    path = Path(args.path)
    tools = load_tools(path)
    errors, warnings = validate_tools(tools)
    for warning in warnings:
        print(f"WARNING {warning}")
    for error in errors:
        print(f"ERROR {error}")
    print(f"Validated {len(tools)} tools: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors or (args.strict_warnings and warnings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
