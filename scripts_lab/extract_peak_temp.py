#!/usr/bin/env python3
"""Extract the peak temperature from a HotSpot steady-state file."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Tuple


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Report the module with the highest temperature (in degC)."
    )
    parser.add_argument("steady_file", type=Path, help="Input .steady file")
    parser.add_argument(
        "label",
        nargs="?",
        help="Optional label (e.g., power percentage) to echo in the output",
    )
    return parser.parse_args()


def read_peak(steady_file: Path) -> Tuple[str, float]:
    peak_module = None
    peak_temp_k = float("-inf")

    with steady_file.open("r", encoding="ascii") as fh:
        for line in fh:
            stripped = line.strip()
            if not stripped:
                continue
            parts = stripped.split()
            if len(parts) < 2:
                continue
            module, value = parts[0], float(parts[1])
            if value > peak_temp_k:
                peak_module = module
                peak_temp_k = value

    if peak_module is None:
        raise ValueError(f"No temperature entries found in {steady_file}")

    return peak_module, peak_temp_k - 273.15


def main() -> None:
    args = parse_args()
    module, temp_c = read_peak(args.steady_file)
    if args.label is not None:
        print(f"{args.label}\t{module}\t{temp_c:.2f} degC")
    else:
        print(f"{module}\t{temp_c:.2f} degC")


if __name__ == "__main__":
    main()
