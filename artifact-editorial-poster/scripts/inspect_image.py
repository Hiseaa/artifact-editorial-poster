#!/usr/bin/env python3
"""Report dimensions and simple tonal diagnostics for an artifact photograph."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageOps, ImageStat


def inspect(path: Path) -> dict:
    with Image.open(path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")
        width, height = image.size
        pixels = width * height
        histogram = image.histogram()
        channels = [histogram[index * 256 : (index + 1) * 256] for index in range(3)]
        clipped_black = [sum(channel[:3]) / pixels for channel in channels]
        clipped_white = [sum(channel[253:]) / pixels for channel in channels]
        stats = ImageStat.Stat(image)
        return {
            "path": str(path.resolve()),
            "format": source.format,
            "mode": source.mode,
            "width": width,
            "height": height,
            "megapixels": round(pixels / 1_000_000, 2),
            "orientation": "portrait" if height > width else "landscape" if width > height else "square",
            "channel_mean_rgb": [round(value, 2) for value in stats.mean],
            "channel_stddev_rgb": [round(value, 2) for value in stats.stddev],
            "near_black_fraction_rgb": [round(value, 6) for value in clipped_black],
            "near_white_fraction_rgb": [round(value, 6) for value in clipped_white],
            "warnings": build_warnings(width, height, clipped_black, clipped_white, stats.stddev),
        }


def build_warnings(width: int, height: int, black: list[float], white: list[float], stddev: list[float]) -> list[str]:
    warnings: list[str] = []
    if min(width, height) < 1200:
        warnings.append("Low short-edge resolution; avoid aggressive crops or large detail enlargements.")
    if max(black) > 0.03:
        warnings.append("Material shadow clipping may be present; inspect dark relief and patina before lifting shadows.")
    if max(white) > 0.02:
        warnings.append("Highlight clipping may be present; do not reconstruct detail in clipped glare.")
    if max(stddev) < 25:
        warnings.append("The image has a narrow tonal range; inspect for haze, underexposure, or flat lighting.")
    return warnings


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--output", type=Path, help="Optional JSON output path")
    args = parser.parse_args()
    report = inspect(args.image)
    encoded = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n", encoding="utf-8")
    print(encoded)


if __name__ == "__main__":
    main()
