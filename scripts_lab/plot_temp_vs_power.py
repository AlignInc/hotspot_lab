#!/usr/bin/env python3
"""Plot peak temperature (°C) versus power scaling."""

from __future__ import annotations

import argparse
import glob
import re
from pathlib import Path
from typing import List, Tuple

import matplotlib.pyplot as plt

POWER_PATTERN = re.compile(r"_p(?P<power>\d+(?:\.\d+)?)")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Plot peak temperature (°C) versus power scaling from .steady files."
    )
    parser.add_argument(
        "steady_glob",
        help="Glob matching .steady files (e.g., outputs/task1_p*.steady)",
    )
    parser.add_argument(
        "output",
        type=Path,
        help="PNG output path (e.g., ../../results/temp_vs_power.png)",
    )
    return parser.parse_args()


def read_peak_celsius(steady: Path) -> float:
    peak = float("-inf")
    with steady.open("r", encoding="ascii") as fh:
        for line in fh:
            stripped = line.strip()
            if not stripped:
                continue
            parts = stripped.split()
            if len(parts) < 2:
                continue
            peak = max(peak, float(parts[1]))
    if peak == float("-inf"):
        raise ValueError(f"No temperature entries in {steady}")
    return peak - 273.15


def power_from_name(path: Path) -> float:
    match = POWER_PATTERN.search(path.stem)
    if not match:
        raise ValueError(
            f"Cannot infer power scaling from filename '{path.name}'. Expected pattern *_pXX.steady"
        )
    return float(match.group("power"))


def collect_data(paths: List[str]) -> List[Tuple[float, float]]:
    data = []
    for entry in paths:
        path = Path(entry)
        data.append((power_from_name(path), read_peak_celsius(path)))
    data.sort(key=lambda item: item[0])
    return data


def main() -> None:
    args = parse_args()
    matched = sorted(glob.glob(args.steady_glob))
    if not matched:
        raise SystemExit(f"No files matched pattern {args.steady_glob!r}")

    data = collect_data(matched)
    powers, temps = zip(*data)

    plt.figure(figsize=(6, 4))
    plt.plot(powers, temps, marker="o")
    plt.xlabel("Power scaling (%)")
    plt.ylabel("Peak temperature (°C)")
    plt.title("Peak Temperature vs. Power")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(args.output, dpi=300)


if __name__ == "__main__":
    main()
