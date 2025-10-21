#!/usr/bin/env python3
"""Aggregate peak temperatures from HotSpot steady files into a CSV table."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Tuple


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Create a CSV listing the peak module and temperature (degC) for each .steady file."
        )
    )
    parser.add_argument(
        "paths",
        nargs="+",
        help="List of .steady files followed by the output CSV path (last argument).",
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
            temp_k = float(parts[1])
            if temp_k > peak_temp_k:
                peak_temp_k = temp_k
                peak_module = parts[0]
    if peak_module is None:
        raise ValueError(f"No temperature entries found in {steady_file}")
    return peak_module, peak_temp_k - 273.15


def main() -> None:
    args = parse_args()
    if len(args.paths) < 2:
        raise SystemExit("Provide at least one .steady file and an output CSV path.")

    steady_files = [Path(p) for p in args.paths[:-1]]
    output_csv = Path(args.paths[-1])

    rows = []
    for steady in steady_files:
        module, temp_c = read_peak(steady)
        rows.append(
            {
                "simulation": steady.stem,
                "peak_module": module,
                "peak_temp_c": f"{temp_c:.2f}",
            }
        )

    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("w", encoding="ascii", newline="") as fh:
        writer = csv.DictWriter(
            fh, fieldnames=["simulation", "peak_module", "peak_temp_c"]
        )
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print(f"{row['simulation']}\t{row['peak_module']}\t{row['peak_temp_c']} degC")


if __name__ == "__main__":
    main()
