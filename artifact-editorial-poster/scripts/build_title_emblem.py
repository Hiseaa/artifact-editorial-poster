#!/usr/bin/env python3
"""Build a simplified transparent title emblem from an artifact alpha channel or explicit mask."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageColor, ImageFilter, ImageOps


def odd(value: int) -> int:
    value = max(3, value)
    return value if value % 2 else value + 1


def load_mask(source: Image.Image, mask_path: Path | None) -> Image.Image:
    if mask_path:
        with Image.open(mask_path) as mask:
            return ImageOps.exif_transpose(mask).convert("L")
    rgba = source.convert("RGBA")
    if rgba.getchannel("A").getextrema() != (255, 255):
        return rgba.getchannel("A")
    raise SystemExit(
        "A reliable silhouette is required. Supply --mask or an RGBA image with real transparency; "
        "do not threshold a complex museum background automatically."
    )


def simplify(mask: Image.Image, size: int, close_radius: int, blur_radius: float) -> Image.Image:
    mask = ImageOps.autocontrast(mask)
    bbox = mask.getbbox()
    if not bbox:
        raise SystemExit("The supplied mask is empty.")
    mask = mask.crop(bbox)
    if close_radius:
        kernel = odd(close_radius)
        mask = mask.filter(ImageFilter.MaxFilter(kernel)).filter(ImageFilter.MinFilter(kernel))
    if blur_radius:
        mask = mask.filter(ImageFilter.GaussianBlur(blur_radius))
    mask = mask.point(lambda value: 255 if value >= 128 else 0)
    max_dimension = max(mask.size)
    scale = size / max_dimension
    resized = mask.resize((max(1, round(mask.width * scale)), max(1, round(mask.height * scale))), Image.Resampling.LANCZOS)
    return resized.point(lambda value: 255 if value >= 128 else 0)


def contour(mask: Image.Image, width: int) -> Image.Image:
    # The tight crop has no background at its extrema. Supply it even at zero output padding.
    padded = ImageOps.expand(mask, border=width, fill=0)
    outer = padded.filter(ImageFilter.MaxFilter(odd(width * 2 + 1)))
    inner = padded.filter(ImageFilter.MinFilter(odd(width * 2 + 1)))
    return ImageOps.crop(ImageChops.subtract(outer, inner), border=width)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Artifact image with alpha, or image paired with --mask")
    parser.add_argument("output", type=Path, help="Transparent PNG output")
    parser.add_argument("--mask", type=Path, help="Explicit grayscale silhouette mask")
    parser.add_argument("--size", type=int, default=512, help="Maximum emblem dimension")
    parser.add_argument("--line-width", type=int, default=3)
    parser.add_argument("--close-radius", type=int, default=3, help="Close small mask gaps before tracing")
    parser.add_argument("--blur-radius", type=float, default=1.0, help="Simplify noisy mask edges")
    parser.add_argument("--color", default="#2C2823")
    parser.add_argument("--padding", type=int, default=24)
    args = parser.parse_args()

    if args.size < 64 or args.line_width < 1 or args.padding < 0:
        parser.error("Use --size >= 64, --line-width >= 1, and --padding >= 0")

    with Image.open(args.image) as source:
        mask = load_mask(ImageOps.exif_transpose(source), args.mask)
    simple = simplify(mask, args.size, args.close_radius, args.blur_radius)
    edge = contour(simple, args.line_width)
    if not edge.getbbox():
        parser.error("No visible outline remains. Check the mask or reduce smoothing.")
    rgba = Image.new("RGBA", (simple.width + args.padding * 2, simple.height + args.padding * 2), (0, 0, 0, 0))
    rgb = ImageColor.getrgb(args.color)
    ink = Image.new("RGBA", simple.size, (*rgb, 255))
    rgba.paste(ink, (args.padding, args.padding), edge)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    rgba.save(args.output)
    print(json.dumps({
        "output": str(args.output.resolve()),
        "size": list(rgba.size),
        "source": "explicit-mask" if args.mask else "alpha-channel",
        "warning": "Inspect against the artifact; preserve diagnostic asymmetry and do not use a generic contour.",
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
