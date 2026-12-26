#!/usr/bin/env python3
"""Compute WCAG contrast ratios. Usage: python3 contrast.py "#1a1a1a" "#ffffff" [text background ...]"""
import sys


def luminance(color):
    h = color.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"color must be #RGB or #RRGGBB: {color}")
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def main(args):
    if len(args) < 2 or len(args) % 2:
        print(__doc__)
        return 2
    failed = False
    for fg, bg in zip(args[::2], args[1::2]):
        try:
            r = ratio(fg, bg)
        except ValueError as e:
            print(f"Error: {e}")
            return 2
        normal, large = r >= 4.5, r >= 3
        failed |= not normal
        # Truncated, not rounded, so 4.499 is not shown as 4.50.
        print(f"{fg} on {bg}: {int(r * 100) / 100:.2f}:1 | "
              f"normal text {'PASS' if normal else 'FAIL'} | "
              f"large text and UI {'PASS' if large else 'FAIL'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
