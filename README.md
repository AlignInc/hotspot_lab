# hotspot_lab

This repository packages the official [HotSpot](https://github.com/uvahotspot/HotSpot) thermal simulator together with ELEC6910K lab assets.

## Contents
- Original HotSpot source and examples (UVA upstream).
- `scripts_lab/`: helper utilities recreated for the lab guide (power scaling, plotting, heatmaps, parameter sweeps).
- `results/`: reference outputs and figures for Tasks 1--3.
- `report_overleaf/`: LuaLaTeX report bundle for Hua Xu (21184392).
- `agents.md`: reproducibility log of every command executed to generate the deliverables.

## Quick Start
```bash
git clone https://github.com/AlignInc/hotspot_lab.git
cd hotspot_lab
make               # build hotspot binaries
cd examples/example1
../../hotspot -c example.config -f ev6.flp -p gcc.ptrace -model_type block \
  -materials_file example.materials -steady_file outputs/task1_default.steady
```

Additional scripts and rerun instructions are documented in `agents.md`.
