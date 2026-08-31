#!/usr/bin/env python3
"""Build and verify one portable static release directory."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from build_site import render_html  # noqa: E402
from scripts.validate_data import load_tools, validate_tools  # noqa: E402
from scripts.verification_summary import summarize_verification  # noqa: E402

RELEASE_FILES = ("index.html", "site_logic.mjs", "data/tools.json")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def package_release(output_directory: Path, *, as_of: date | None = None) -> dict:
    output = output_directory.resolve()
    if output.exists():
        raise FileExistsError(f"release output already exists; refusing to overwrite: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    tools = load_tools(ROOT / "data" / "tools.json")
    errors, warnings = validate_tools(tools)
    if errors:
        raise ValueError("catalogue validation failed: " + "; ".join(errors))
    effective_date = as_of or date.today()
    freshness = summarize_verification(tools, as_of=effective_date)
    if not freshness["freshness_gate_passed"]:
        raise ValueError("verification freshness gate did not pass; refresh stale records before release")

    with tempfile.TemporaryDirectory(prefix=f".{output.name}-staging-", dir=output.parent) as temporary:
        staging = Path(temporary) / output.name
        (staging / "data").mkdir(parents=True)
        (staging / "index.html").write_text(render_html(tools), encoding="utf-8")
        shutil.copyfile(ROOT / "site_logic.mjs", staging / "site_logic.mjs")
        shutil.copyfile(ROOT / "data" / "tools.json", staging / "data" / "tools.json")
        files = []
        for relative in RELEASE_FILES:
            path = staging / relative
            files.append({
                "path": relative,
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
            })
        manifest = {
            "format": "ai-tool-navigation-static-release",
            "schema_version": 1,
            "packaged_as_of": effective_date.isoformat(),
            "files": files,
            "catalogue": {
                "total_records": freshness["total_records"],
                "public_records": freshness["public_records"],
                "archived_records": freshness["archived_records"],
                "verified_public_records": freshness["verified_public_records"],
                "stale_verified_public_records": freshness["stale_verified_public_records"],
                "freshness_gate_passed": freshness["freshness_gate_passed"],
            },
            "validation_warnings": warnings,
            "evidence_boundary": (
                "This manifest proves local release-file identity and catalogue date gates only. "
                "It does not prove a hosting upload, public availability, current product claims, or user acceptance."
            ),
        }
        (staging / "release-manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        staging.rename(output)
    return manifest


def verify_release(output_directory: Path) -> dict:
    output = output_directory.resolve()
    manifest_path = output / "release-manifest.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"unable to read release manifest: {exc}") from exc
    if (
        manifest.get("format") != "ai-tool-navigation-static-release"
        or manifest.get("schema_version") != 1
        or not isinstance(manifest.get("files"), list)
    ):
        raise ValueError("unsupported or malformed release manifest")
    expected = {"release-manifest.json", *(str(item.get("path")) for item in manifest["files"])}
    actual = {
        path.relative_to(output).as_posix()
        for path in output.rglob("*")
        if path.is_file()
    }
    issues = []
    if expected != actual:
        missing = sorted(expected - actual)
        unexpected = sorted(actual - expected)
        if missing:
            issues.append("missing files: " + ", ".join(missing))
        if unexpected:
            issues.append("unexpected files: " + ", ".join(unexpected))
    for item in manifest["files"]:
        relative = str(item.get("path") or "")
        if relative not in RELEASE_FILES:
            issues.append(f"manifest contains unsupported path: {relative}")
            continue
        path = output / relative
        if not path.is_file():
            continue
        if path.stat().st_size != item.get("bytes"):
            issues.append(f"byte size changed: {relative}")
        if sha256(path) != item.get("sha256"):
            issues.append(f"sha256 changed: {relative}")
    catalogue = manifest.get("catalogue") or {}
    if catalogue.get("freshness_gate_passed") is not True:
        issues.append("catalogue freshness gate was not recorded as passed")
    return {
        "valid": not issues,
        "issues": issues,
        "file_count": len(manifest["files"]),
        "packaged_as_of": manifest.get("packaged_as_of"),
        "evidence_boundary": manifest.get("evidence_boundary"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Package or verify a static AI catalogue release")
    subparsers = parser.add_subparsers(dest="command", required=True)
    package = subparsers.add_parser("package")
    package.add_argument("output", nargs="?", default="dist")
    package.add_argument("--as-of", default=date.today().isoformat())
    verify = subparsers.add_parser("verify")
    verify.add_argument("output", nargs="?", default="dist")
    args = parser.parse_args()
    try:
        if args.command == "package":
            result = package_release(Path(args.output), as_of=date.fromisoformat(args.as_of))
        else:
            result = verify_release(Path(args.output))
        print(json.dumps(result, ensure_ascii=False))
        return 0 if result.get("valid", True) else 1
    except (OSError, ValueError) as exc:
        print(f"Release package failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
