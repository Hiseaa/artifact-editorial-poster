#!/usr/bin/env python3
"""Run basic technical checks on a completed poster and its editorial record."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("poster", type=Path)
    parser.add_argument("--copy", type=Path, help="Optional UTF-8 JSON editorial record")
    parser.add_argument("--min-short-edge", type=int, default=1600)
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    with Image.open(args.poster) as image:
        width, height = image.size
        if min(width, height) < args.min_short_edge:
            warnings.append(f"Short edge is {min(width, height)} px; print and small type may be fragile.")
        if image.mode not in ("RGB", "RGBA", "CMYK"):
            warnings.append(f"Unexpected output mode: {image.mode}.")
        if width == height:
            warnings.append("Square output detected; confirm that the requested poster ratio is intentional.")

    record = None
    if args.copy:
        try:
            record = json.loads(args.copy.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Could not read editorial record: {exc}")
        if isinstance(record, dict):
            if not str(record.get("title", "")).strip():
                errors.append("Editorial record has no title.")
            if not str(record.get("source", "")).strip():
                warnings.append("Editorial record has no compact source line.")
            body = str(record.get("body", ""))
            if len(body) > 700:
                warnings.append("Body copy is unusually long for a poster; consider a companion catalog page.")
            forbidden = ("lorem ipsum", "TBD", "TODO")
            combined = json.dumps(record, ensure_ascii=False).lower()
            for token in forbidden:
                if token.lower() in combined:
                    errors.append(f"Editorial record contains placeholder text: {token}")

    report = {
        "poster": str(args.poster.resolve()),
        "size": [width, height],
        "errors": errors,
        "warnings": warnings,
        "passed": not errors,
        "manual_checks_required": [
            "Compare artifact evidence against the source photograph.",
            "Verify every fact against the Evidence Ledger and linked source.",
            "Inspect exact glyphs, line breaks, clipping, and contrast visually.",
            "Review the poster at normal and thumbnail scale.",
        ],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
