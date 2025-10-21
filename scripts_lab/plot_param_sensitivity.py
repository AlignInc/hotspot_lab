#!/usr/bin/env python3
"""Plot peak temperature sensitivity versus a swept parameter."""

from __future__ import annotations

import argparse
import glob
import math
from pathlib import Path
from typing import List, Sequence, Tuple

import matplotlib.pyplot as plt


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Plot peak temperature vs. a swept parameter.")
    parser.add_argument("--param_name", required=True, help="X-axis label (e.g., 'R_convec (K/W)').")
    parser.add_argument(
        "--param_values",
        required=True,
        help="Comma-separated parameter values in sweep order (e.g., '0.05,0.1,0.2,0.4').",
    )
    parser.add_argument(
        "--steady_files",
        required=True,
        help="Glob or comma-separated list of .steady files matching the sweep.",
    )
    parser.add_argument("--output", required=True, type=Path, help="PNG output path.")
    return parser.parse_args()


def expand_files(spec: str) -> List[Path]:
    spec = spec.strip()
    if any(char in spec for char in "*?[]"):
        return [Path(p) for p in sorted(glob.glob(spec))]
    return [Path(part.strip()) for part in spec.split(",") if part.strip()]


def parse_values(values: str) -> List[float]:
    parsed = []
    for token in values.split(","):
        token = token.strip()
        if not token:
            continue
        parsed.append(float(token))
    if not parsed:
        raise ValueError("No parameter values provided.")
    return parsed


def read_peak_celsius(path: Path) -> float:
    peak_k = float("-inf")
    with path.open("r", encoding="ascii") as fh:
        for line in fh:
            stripped = line.strip()
            if not stripped:
                continue
            parts = stripped.split()
            if len(parts) < 2:
                continue
            peak_k = max(peak_k, float(parts[1]))
    if peak_k == float("-inf"):
        raise ValueError(f"No temperature entries in {path}")
    return peak_k - 273.15


def align(values: Sequence[float], files: Sequence[Path]) -> List[Tuple[float, float]]:
    if len(values) != len(files):
        raise ValueError(
            f"Mismatch: {len(values)} parameter values but {len(files)} steady files provided."
        )
    temps = [read_peak_celsius(path) for path in files]
    paired = list(zip(values, temps))
    paired.sort(key=lambda item: item[0])
    return paired


def format_tick(value: float) -> str:
    if math.isclose(value, round(value), rel_tol=0, abs_tol=1e-9):
        return f"{value:.0f}"
    return f"{value:g}"


def main() -> None:
    args = parse_args()
    param_values = parse_values(args.param_values)
    steady_files = expand_files(args.steady_files)
    data = align(param_values, steady_files)

    xs, ys = zip(*data)

    plt.figure(figsize=(6, 4))
    plt.plot(xs, ys, marker="o")
    plt.xlabel(args.param_name)
    plt.ylabel("Peak temperature (degC)")
    plt.title(f"Peak Temperature vs. {args.param_name}")
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.xticks(list(xs), [format_tick(x) for x in xs])
    plt.tight_layout()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(args.output, dpi=300)
    plt.close()


if __name__ == "__main__":
    main()
