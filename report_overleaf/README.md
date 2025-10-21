# ELEC6910K HotSpot Lab Report Bundle

This directory is ready for Overleaf (LuaLaTeX) and contains:

- `main.tex`: the full report for Hua Xu (21184392).
- `figures/`: all PNG figures referenced by the report.
- `data/`: CSV exports (Task 2 peak-temperature table and Task 3 sweep).

To compile locally:

```bash
cd report_overleaf
lualatex main.tex
```

Compile twice if you update cross-references. All figures are embedded via relative paths and require no additional packages beyond those included in TeX Live.
