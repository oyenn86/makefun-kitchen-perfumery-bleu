#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe.

make.fun entry for
u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.
Writes the recipe to /output/entry.txt and prints it.
Python 3 standard library only, deterministic, no network.
"""
import os
from pathlib import Path

# Pyramid, all from the public note list, summing to exactly 30.00 g:
# top lemon 1.20 + mint 0.30, heart grapefruit 1.50 + ginger 0.90,
# base cedarwood 1.20 + sandalwood 0.60 + incense 0.30 = 6.00 g of
# fragrance (20%), carried in 24.00 g perfumer's alcohol.
# Trimmed after a local run measured 837 characters, over the 800 gate:
# shorter title and steps, same grams, pyramid, and safety note.
ENTRY = (
    "Kitchen Perfumery — original inspired-by blend, 30.00 g total\n\n"
    "Top: lemon fragrance oil 1.20 g; mint essential oil 0.30 g.\n"
    "Heart: grapefruit fragrance oil 1.50 g; ginger fragrance oil 0.90 g.\n"
    "Base: cedarwood essential oil 1.20 g; sandalwood fragrance oil 0.60 g; "
    "incense fragrance oil 0.30 g.\n"
    "Carrier: perfumer's alcohol 24.00 g.\n\n"
    "1. Put a clean glass bottle on a 0.01 g scale and tare it.\n"
    "2. Add base oils first, then heart, then top, taring between each.\n"
    "3. Pour in the alcohol, cap, and swirl gently for 30 seconds.\n"
    "4. Macerate in a cool, dark cupboard 14 days, swirling daily; rest "
    "one more day before use.\n"
    "Safety: patch-test a drop of the diluted blend on your inner arm, "
    "wait 24 hours, and do not use it if redness or itching appears."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
