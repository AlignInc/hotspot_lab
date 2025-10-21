#!/usr/bin/env python3
"""Scale a HotSpot power trace by a constant factor.

Usage mirrors the lab guide:

    python3 scale_power.py <input.ptrace> <output.ptrace> <scale_factor>
"""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scale a HotSpot power trace.")
    parser.add_argument("input", type=Path, help="Input .ptrace file")
    parser.add_argument("output", type=Path, help="Path for the scaled trace")
    parser.add_argument(
        "scale",
        type=float,
        help="Scaling factor applied to every numeric power entry (e.g., 0.8, 1.2)",
    )
    return parser.parse_args()


def scale_trace(input_path: Path, output_path: Path, scale: float) -> None:
    with input_path.open("r", encoding="ascii") as src, output_path.open(
        "w", encoding="ascii"
    ) as dst:
        first = True
        for line in src:
            if first:
                dst.write(line)
                first = False
                continue

            stripped = line.strip()
            if not stripped:
                dst.write(line)
                continue

            values = [float(token) * scale for token in stripped.split()]
            dst.write(" ".join(f"{value:.6f}" for value in values) + "\n")


def main() -> None:
    args = parse_args()
    scale_trace(args.input, args.output, args.scale)


if __name__ == "__main__":
    main()
