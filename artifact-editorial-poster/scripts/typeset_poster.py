#!/usr/bin/env python3
"""Typeset verified UTF-8 museum copy into a reserved poster panel."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont, ImageOps

from editorial_record import read_record


def parse_color(value: str) -> tuple[int, int, int, int]:
    rgb = ImageColor.getrgb(value)
    return (*rgb[:3], 255)


def load_font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    if not path.exists():
        raise FileNotFoundError(f"Font not found: {path}")
    return ImageFont.truetype(str(path), size=size)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, width: int) -> list[str]:
    def fits(line: str) -> bool:
        left, _, right, _ = draw.textbbox((0, 0), line, font=font)
        return right - min(0, left) <= width

    lines: list[str] = []
    for paragraph in text.splitlines() or [""]:
        if not paragraph:
            lines.append("")
            continue
        current = ""
        tokens = paragraph.split(" ") if " " in paragraph else list(paragraph)
        separator = " " if " " in paragraph else ""
        for token in tokens:
            candidate = token if not current else current + separator + token
            if fits(candidate):
                current = candidate
                continue
            if current:
                lines.append(current)
            if fits(token):
                current = token
                continue
            # A long identifier or a run of CJK text can exceed a line on its own.
            current = ""
            for char in token:
                if not fits(current + char):
                    if not fits(char):
                        raise SystemExit("A character is wider than the text panel. Enlarge the panel.")
                    lines.append(current)
                    current = ""
                current += char
        if current:
            lines.append(current)
    return lines


def line_height(font: ImageFont.FreeTypeFont, leading: float) -> int:
    box = font.getbbox("Ag国")
    return max(1, round((box[3] - box[1]) * leading))


def draw_lines(draw: ImageDraw.ImageDraw, xy: tuple[int, int], lines: list[str], font: ImageFont.FreeTypeFont,
               fill: tuple[int, int, int, int], leading: float) -> int:
    x, y = xy
    step = line_height(font, leading)
    for line in lines:
        if line:
            left = draw.textbbox((0, 0), line, font=font)[0]
            draw.text((x - min(0, left), y), line, font=font, fill=fill)
        y += step
    return y


def panel_box(size: tuple[int, int], placement: str, fraction: float, margin: int) -> tuple[int, int, int, int]:
    width, height = size
    if placement == "bottom":
        panel_height = round(height * fraction)
        return margin, height - panel_height + margin, width - margin, height - margin
    panel_width = round(width * fraction)
    return width - panel_width + margin, margin, width - margin, height - margin


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plate", type=Path, help="Text-safe visual plate")
    parser.add_argument("copy", type=Path, help="UTF-8 JSON editorial record")
    parser.add_argument("output", type=Path)
    parser.add_argument("--font", required=True, type=Path, help="TTF/OTF font with required glyph coverage")
    parser.add_argument("--metadata-font", type=Path, help="Optional metadata font; defaults to --font")
    parser.add_argument("--placement", choices=("bottom", "side"), default="bottom")
    parser.add_argument("--panel-fraction", type=float, default=0.34)
    parser.add_argument("--panel-color", default="#EFE8D8")
    parser.add_argument("--text-color", default="#27231F")
    parser.add_argument("--accent-color", default="#8B2E23")
    parser.add_argument("--panel-opacity", type=int, default=242)
    args = parser.parse_args()

    if not 0.2 <= args.panel_fraction <= 0.6:
        parser.error("--panel-fraction must be between 0.2 and 0.6")
    if not 0 <= args.panel_opacity <= 255:
        parser.error("--panel-opacity must be between 0 and 255")

    try:
        record = read_record(args.copy)
    except (OSError, ValueError) as exc:
        parser.error(f"Could not read editorial record: {exc}")

    with Image.open(args.plate) as plate:
        image = ImageOps.exif_transpose(plate).convert("RGBA")
    width, height = image.size
    margin = max(24, round(min(width, height) * 0.035))
    box = panel_box(image.size, args.placement, args.panel_fraction, margin)
    left, top, right, bottom = box
    inner = max(18, round(min(width, height) * 0.022))
    if min(right - left, bottom - top) <= inner * 2:
        parser.error("The panel has no space for text. Enlarge the panel or canvas.")
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    panel_fill = parse_color(args.panel_color)[:3] + (args.panel_opacity,)
    overlay_draw.rectangle(box, fill=panel_fill)
    composed = Image.alpha_composite(image, overlay)
    draw = ImageDraw.Draw(composed)

    x, y = left + inner, top + inner
    available_width = right - left - inner * 2
    available_height = bottom - top - inner * 2
    base = min(width, height)
    sizes = {
        "title": max(24, round(base * 0.048)),
        "subtitle": max(15, round(base * 0.022)),
        "body": max(14, round(base * 0.019)),
        "meta": max(12, round(base * 0.015)),
        "source": max(10, round(base * 0.012)),
    }
    metadata_path = args.metadata_font or args.font
    fonts = {
        "title": load_font(args.font, sizes["title"]),
        "subtitle": load_font(args.font, sizes["subtitle"]),
        "body": load_font(args.font, sizes["body"]),
        "meta": load_font(metadata_path, sizes["meta"]),
        "source": load_font(metadata_path, sizes["source"]),
    }
    text = parse_color(args.text_color)
    accent = parse_color(args.accent_color)
    gap = max(8, round(base * 0.012))

    title_lines = wrap_text(draw, str(record["title"]), fonts["title"], available_width)
    y = draw_lines(draw, (x, y), title_lines, fonts["title"], accent, 1.15) + gap

    subtitle = str(record.get("subtitle", "")).strip()
    if subtitle:
        y = draw_lines(draw, (x, y), wrap_text(draw, subtitle, fonts["subtitle"], available_width),
                       fonts["subtitle"], text, 1.25) + gap

    body = str(record.get("body", "")).strip()
    if body:
        y = draw_lines(draw, (x, y), wrap_text(draw, body, fonts["body"], available_width),
                       fonts["body"], text, 1.45) + gap

    metadata = record.get("metadata", [])
    for item in metadata:
        y = draw_lines(draw, (x, y), wrap_text(draw, str(item), fonts["meta"], available_width),
                       fonts["meta"], text, 1.3)
    if metadata:
        y += gap

    source = str(record.get("source", "")).strip()
    if source:
        y = draw_lines(draw, (x, y), wrap_text(draw, source, fonts["source"], available_width),
                       fonts["source"], text, 1.25)

    if y > top + inner + available_height:
        raise SystemExit("Copy does not fit the reserved panel. Shorten it, enlarge the panel, or use a larger canvas.")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    composed.convert("RGB").save(args.output, quality=95)
    print(json.dumps({"output": str(args.output.resolve()), "panel": box, "copy_bottom": y}, ensure_ascii=False))


if __name__ == "__main__":
    main()
