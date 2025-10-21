# HotSpot Lab Automation Log

## Environment setup
- Cloned `https://github.com/uvahotspot/HotSpot.git` into `~/hotspot_lab/HotSpot`.
- Built binaries with `make`; verified `hotspot` and `hotfloorplan` executables.
- Identified missing helper scripts referenced by the lab guide; re-created the toolkit under `scripts_lab/`:
  - `scale_power.py`, `extract_peak_temp.py`, `plot_temp_vs_power.py`, `draw_block_heatmap.py`,
    `create_peak_table.py`, `plot_param_sensitivity.py`, `export_param_data.py`.
- Patched `scripts/grid_thermal_map.py` to tolerate multi-layer grid dumps from HotSpot v7.0.

## Task 1 – Basic Thermal Simulation
- Ran baseline block-model example (`examples/example1`).
- Generated scaled power traces (`gcc_p80.ptrace`, `gcc_p100.ptrace`, `gcc_p120.ptrace`).
- Produced steady-state results (`outputs/task1_p80/100/120.steady`).
- Extracted peak temperatures and plotted `results/temp_vs_power.png`.
- Rendered block heatmaps at 100% and 120% power (`results/heatmap_default.png`, `results/heatmap_tuned.png`).

## Task 2 – Floorplan Optimization
- Created new floorplans and workload under `examples/task2/`.
- Ran both block and grid simulations for floorplans A and B (steady outputs saved in `examples/task2/outputs/`).
- Generated heatmaps: block (`results/A_block_heatmap.png`, `results/B_block_heatmap.png`) and grid
  (`results/A_grid_heatmap.png`, `results/B_grid_heatmap.png`).
- Compiled peak-temperature summary table (`results/peak_temp_table.csv`).

## Task 3 – Parameter Sensitivity (R_convec Sweep)
- Set up `examples/task3/outputs/` workspace.
- Swept `R_convec` over {0.05, 0.1, 0.2, 0.4} using modified configs; stored steady results.
- Plotted sensitivity curve (`results/material_sweep.png`) and exported numeric CSV (`results/material_sweep.csv`).

## Verification checklist
- All required figures reside in `results/` with consistent naming.
- Steady-state outputs referenced in the lab guide are available under `examples/example1/outputs/`,
  `examples/task2/outputs/`, and `examples/task3/outputs/`.
- Helper scripts are executable and rely only on stdlib + matplotlib.

## Next steps (for report assembly)
1. Consolidate generated figures/CSVs into the final lab report PDF.
2. Summarize quantitative findings (peak temps, trends) using the outputs above.
3. Provide rerun instructions referencing the commands logged here.
