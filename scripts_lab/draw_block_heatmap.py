#!/usr/bin/env python3
"""Render a block-model heatmap from a HotSpot steady-state file."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import PatchCollection
from matplotlib.patches import Rectangle


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Draw a block-model heatmap.")
    parser.add_argument("floorplan", type=Path, help="Floorplan (.flp) file")
    parser.add_argument("steady_file", type=Path, help="Steady-state temperature file")
    parser.add_argument("output", type=Path, help="PNG output path")
    parser.add_argument("--vmin", type=float, default=None, help="Color scale minimum in degC")
    parser.add_argument("--vmax", type=float, default=None, help="Color scale maximum in degC")
    parser.add_argument("--title", type=str, default=None, help="Optional plot title")
    return parser.parse_args()


def load_floorplan(path: Path) -> List[Tuple[str, float, float, float, float]]:
    blocks = []
    with path.open("r", encoding="ascii") as fh:
        for line in fh:
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            parts = stripped.split()
            if len(parts) < 5:
                continue
            name, width, height, left, bottom = parts[:5]
            blocks.append((name, float(width), float(height), float(left), float(bottom)))
    if not blocks:
        raise ValueError(f"No blocks parsed from {path}")
    return blocks


def load_temperatures(path: Path) -> Dict[str, float]:
    temps = {}
    with path.open("r", encoding="ascii") as fh:
        for line in fh:
            stripped = line.strip()
            if not stripped:
                continue
            parts = stripped.split()
            if len(parts) < 2:
                continue
            temps[parts[0]] = float(parts[1]) - 273.15
    if not temps:
        raise ValueError(f"No temperature entries in {path}")
    return temps


def draw_heatmap(blocks, temps, output: Path, vmin, vmax, title) -> None:
    patches = []
    values = []
    max_x = 0.0
    max_y = 0.0

    for name, width, height, left, bottom in blocks:
        if name not in temps:
            raise KeyError(f"Module '{name}' missing from steady-state data")
        patches.append(Rectangle((left, bottom), width, height))
        values.append(temps[name])
        max_x = max(max_x, left + width)
        max_y = max(max_y, bottom + height)

    fig, ax = plt.subplots(figsize=(6, 5))
    collection = PatchCollection(patches, cmap="inferno", edgecolor="black", linewidth=0.5)
    collection.set_array(np.array(values))
    if vmin is not None or vmax is not None:
        collection.set_clim(vmin, vmax)

    ax.add_collection(collection)
    for (name, width, height, left, bottom), value in zip(blocks, values):
        ax.text(
            left + width / 2,
            bottom + height / 2,
            f"{name}\n{value:.1f}C",
            ha="center",
            va="center",
            fontsize=7,
        )

    ax.set_xlim(0, max_x)
    ax.set_ylim(0, max_y)
    ax.set_aspect("equal", adjustable="box")
    ticks_x = np.linspace(0, max_x, num=5)
    ticks_y = np.linspace(0, max_y, num=5)
    ax.set_xticks(ticks_x)
    ax.set_xticklabels([f"{tick * 1e3:.1f}" for tick in ticks_x])
    ax.set_yticks(ticks_y)
    ax.set_yticklabels([f"{tick * 1e3:.1f}" for tick in ticks_y])
    ax.set_xlabel("Width (mm)")
    ax.set_ylabel("Height (mm)")

    cbar = fig.colorbar(collection, ax=ax)
    cbar.set_label("Temperature (degC)")

    if title:
        ax.set_title(title)
    else:
        ax.set_title("Block Thermal Map")

    plt.tight_layout()
    output.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output, dpi=300)
    plt.close(fig)


def main() -> None:
    args = parse_args()
    blocks = load_floorplan(args.floorplan)
    temps = load_temperatures(args.steady_file)
    draw_heatmap(blocks, temps, args.output, args.vmin, args.vmax, args.title)


if __name__ == "__main__":
    main()
