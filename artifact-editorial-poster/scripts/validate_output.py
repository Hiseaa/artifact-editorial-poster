#!/usr/bin/env python3
"""Run basic technical checks on a completed poster and its editorial record."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image

from editorial_record import read_record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("poster", type=Path)
    parser.add_argument("--copy", type=Path, help="Optional UTF-8 JSON editorial record")
    parser.add_argument("--min-short-edge", type=int, default=1600)
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    size = None
    try:
        with Image.open(args.poster) as image:
            image.load()
            size = image.size
            mode = image.mode
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        errors.append(f"Could not decode poster: {exc}")
    else:
        width, height = size
        if min(width, height) < args.min_short_edge:
            warnings.append(f"Short edge is {min(width, height)} px; print and small type may be fragile.")
        if mode not in ("RGB", "RGBA", "CMYK"):
            warnings.append(f"Unexpected output mode: {mode}.")
        if width == height:
            warnings.append("Square output detected; confirm that the requested poster ratio is intentional.")

    if args.copy:
        try:
            record = read_record(args.copy)
        except (OSError, ValueError) as exc:
            errors.append(f"Could not read editorial record: {exc}")
        else:
            if not record.get("source", "").strip():
                warnings.append("Editorial record has no compact source line.")
            body = record.get("body", "")
            if len(body) > 700:
                warnings.append("Body copy is unusually long for a poster; consider a companion catalog page.")
            forbidden = ("lorem ipsum", "TBD", "TODO")
            combined = json.dumps(record, ensure_ascii=False).lower()
            for token in forbidden:
                if token.lower() in combined:
                    errors.append(f"Editorial record contains placeholder text: {token}")

    report = {
        "poster": str(args.poster.resolve()),
        "size": size,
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
