#!/usr/bin/env python3
"""Resize images for Apple App Store screenshot submissions."""

import argparse
import sys
from pathlib import Path
from PIL import Image

# iPhone display sizes for App Store (portrait, landscape)
SIZES = {
    "6.9": [(1320, 2868), (2868, 1320)],
    "6.5": [(1242, 2688), (2688, 1242)],
    "6.3": [(1206, 2622), (2622, 1206)],
}

def get_target_size(display: str, landscape: bool) -> tuple[int, int]:
    """Get target dimensions for a display size."""
    sizes = SIZES.get(display)
    if not sizes:
        raise ValueError(f"Unknown display size: {display}. Choose from: {list(SIZES.keys())}")
    return sizes[1] if landscape else sizes[0]

def resize_with_padding(img: Image.Image, target_w: int, target_h: int, bg_color: str = "white") -> Image.Image:
    """Resize image to fit target dimensions, adding padding to preserve aspect ratio."""
    src_w, src_h = img.size
    src_ratio = src_w / src_h
    target_ratio = target_w / target_h
    
    if src_ratio > target_ratio:
        # Source is wider - fit to width
        new_w = target_w
        new_h = int(target_w / src_ratio)
    else:
        # Source is taller - fit to height
        new_h = target_h
        new_w = int(target_h * src_ratio)
    
    # Resize source image
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # Create canvas and paste centered
    canvas = Image.new("RGBA", (target_w, target_h), bg_color)
    x = (target_w - new_w) // 2
    y = (target_h - new_h) // 2
    
    # Handle transparency
    if resized.mode == "RGBA":
        canvas.paste(resized, (x, y), resized)
    else:
        canvas.paste(resized, (x, y))
    
    return canvas

def main():
    parser = argparse.ArgumentParser(description="Resize images for Apple App Store screenshots")
    parser.add_argument("input", help="Input image path")
    parser.add_argument("-o", "--output", help="Output path (default: <input>_<display>.png)")
    parser.add_argument("-d", "--display", choices=["6.9", "6.5", "6.3"], default="6.9",
                        help="Target display size (default: 6.9)")
    parser.add_argument("-l", "--landscape", action="store_true",
                        help="Output in landscape orientation")
    parser.add_argument("-a", "--auto-orientation", action="store_true",
                        help="Auto-detect orientation from source image")
    parser.add_argument("-b", "--background", default="white",
                        help="Background/padding color (default: white)")
    parser.add_argument("--all", action="store_true",
                        help="Generate all three display sizes")
    args = parser.parse_args()
    
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)
    
    img = Image.open(input_path)
    
    # Auto-detect orientation
    landscape = args.landscape
    if args.auto_orientation:
        landscape = img.size[0] > img.size[1]
    
    displays = ["6.9", "6.5", "6.3"] if args.all else [args.display]
    
    for display in displays:
        target_w, target_h = get_target_size(display, landscape)
        result = resize_with_padding(img, target_w, target_h, args.background)
        
        if args.output and not args.all:
            output_path = Path(args.output)
        else:
            orientation = "landscape" if landscape else "portrait"
            output_path = input_path.parent / f"{input_path.stem}_{display}_{orientation}.png"
        
        # Convert to RGB if saving as JPEG
        if output_path.suffix.lower() in [".jpg", ".jpeg"]:
            result = result.convert("RGB")
        
        result.save(output_path, quality=95)
        print(f"✅ {display}\" ({target_w}×{target_h}) → {output_path}")

if __name__ == "__main__":
    main()
