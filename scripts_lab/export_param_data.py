#!/usr/bin/env python3
"""Export parameter sweeps (peak temperatures) to CSV."""

from __future__ import annotations

import argparse
import glob
from pathlib import Path
from typing import List, Tuple


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a CSV of parameter values versus peak temperature (degC)."
    )
    parser.add_argument(
        "steady_spec",
        help="Glob or comma-separated list of .steady files (e.g., 'outputs/r_convec_*.steady').",
    )
    parser.add_argument("output", type=Path, help="CSV output path.")
    return parser.parse_args()


def expand_files(spec: str) -> List[Path]:
    spec = spec.strip()
    if any(char in spec for char in "*?[]"):
        return [Path(p) for p in sorted(glob.glob(spec))]
    return [Path(item.strip()) for item in spec.split(",") if item.strip()]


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
        raise ValueError(f"No temperatures found in {path}")
    return peak_k - 273.15


def infer_param(path: Path) -> float:
    stem = path.stem
    if "_" not in stem:
        raise ValueError(
            f"Filename '{path.name}' does not contain a parameter suffix separated by '_'"
        )
    candidate = stem.split("_")[-1]
    try:
        return float(candidate)
    except ValueError as exc:
        raise ValueError(
            f"Could not parse parameter value from '{path.name}'."
        ) from exc


def main() -> None:
    args = parse_args()
    files = expand_files(args.steady_spec)
    if not files:
        raise SystemExit(f"No files matched specification {args.steady_spec!r}")

    rows: List[Tuple[float, float]] = []
    for path in files:
        rows.append((infer_param(path), read_peak_celsius(path)))
    rows.sort(key=lambda item: item[0])

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="ascii") as fh:
        fh.write("param_value,peak_temp_c\n")
        for value, temp_c in rows:
            fh.write(f"{value:.6g},{temp_c:.2f}\n")

    for value, temp_c in rows:
        print(f"{value:.6g} -> {temp_c:.2f} degC")


if __name__ == "__main__":
    main()
