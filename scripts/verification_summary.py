#!/usr/bin/env python3
"""Create a deterministic verification-freshness summary for the public catalogue."""

from __future__ import annotations

import argparse
import json
from datetime import date, timedelta
from pathlib import Path

try:
    from .validate_data import load_tools
except ImportError:  # Direct script execution.
    from validate_data import load_tools

DEFAULT_STALE_AFTER_DAYS = 90


def summarize_verification(
    tools: list[dict],
    *,
    as_of: date,
    stale_after_days: int = DEFAULT_STALE_AFTER_DAYS,
) -> dict:
    if stale_after_days < 1:
        raise ValueError("stale_after_days must be a positive integer")
    public = [tool for tool in tools if tool.get("status") != "archived"]
    archived = [tool for tool in tools if tool.get("status") == "archived"]
    verified = [tool for tool in public if tool.get("status") == "verified"]
    needs_verification = [tool for tool in public if tool.get("status") != "verified"]
    cutoff = as_of - timedelta(days=stale_after_days)
    dated: list[tuple[dict, date]] = []
    stale: list[tuple[dict, date]] = []
    for tool in verified:
        value = tool.get("verified_at")
        try:
            verified_at = date.fromisoformat(value)
        except (TypeError, ValueError):
            continue
        dated.append((tool, verified_at))
        if verified_at < cutoff:
            stale.append((tool, verified_at))

    stale_items = [
        {
            "id": tool.get("id"),
            "name": tool.get("name"),
            "verified_at": verified_at.isoformat(),
            "age_days": (as_of - verified_at).days,
        }
        for tool, verified_at in sorted(stale, key=lambda item: item[1])
    ]
    complete = len(verified) == len(public) and not needs_verification
    return {
        "as_of": as_of.isoformat(),
        "stale_after_days": stale_after_days,
        "total_records": len(tools),
        "public_records": len(public),
        "archived_records": len(archived),
        "verified_public_records": len(verified),
        "needs_verification_public_records": len(needs_verification),
        "fresh_verified_public_records": len(verified) - len(stale),
        "stale_verified_public_records": len(stale),
        "oldest_verified_at": min((item[1] for item in dated), default=None).isoformat() if dated else None,
        "newest_verified_at": max((item[1] for item in dated), default=None).isoformat() if dated else None,
        "public_verification_complete": complete,
        "freshness_gate_passed": complete and not stale and len(dated) == len(verified),
        "stale_items": stale_items,
        "evidence_boundary": (
            "Fresh means only that the recorded manual verification date is within the configured window; "
            "it does not prove that official pages remain reachable or product claims remain unchanged."
        ),
    }


def write_summary(summary: dict, output: Path) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize catalogue verification freshness")
    parser.add_argument("path", nargs="?", default="data/tools.json")
    parser.add_argument("--as-of", default=date.today().isoformat(), help="YYYY-MM-DD")
    parser.add_argument("--stale-days", type=int, default=DEFAULT_STALE_AFTER_DAYS)
    parser.add_argument("--output", default="work/verification-summary.json")
    args = parser.parse_args()
    tools = load_tools(Path(args.path))
    summary = summarize_verification(
        tools,
        as_of=date.fromisoformat(args.as_of),
        stale_after_days=args.stale_days,
    )
    output = write_summary(summary, Path(args.output))
    print(
        f"Verification freshness: {summary['fresh_verified_public_records']} fresh, "
        f"{summary['stale_verified_public_records']} stale, "
        f"{summary['needs_verification_public_records']} pending; wrote {output}"
    )
    return 0 if summary["freshness_gate_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
