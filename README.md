# P-16: Sparse HPC Kernels versus Graph Kernels

## Locality, Prefetching and the Roofline

### Research problem

HPCG and graph-processing kernels perform irregular memory accesses.
Sparse matrix-vector operations and graph algorithms can therefore
experience cache misses and memory stalls. However, they also contain
regular access patterns that may benefit from hardware prefetching.

This project studies these behaviours using Intel Pin and ChampSim.

### Objectives

1. Build HPCG and two GAPBS graph kernels.
2. Capture instruction traces from selected kernel regions using Intel Pin.
3. Compare cache and prefetcher behaviour using ChampSim.
4. Measure sensitivity to different last-level cache (LLC) sizes.
5. Examine measured HPCG performance in a roofline context.

### Workloads

| Workload | Application | Kernel |
|---|---|---|
| HPCG | HPCG benchmark | CG_ref |
| BFS | GAPBS | DOBFS |
| PageRank | GAPBS | PageRankPullGS |

GAPBS uses a synthetic graph generated with `-g 12`.
The graph contains 4096 vertices.

### Tools

- HPCG: High Performance Conjugate Gradients benchmark
- GAPBS: Graph Algorithm Benchmark Suite
- Intel Pin 4.4: Dynamic binary instrumentation and trace capture
- ChampSim: Trace-based microarchitecture simulator
- Python and Matplotlib: Result analysis and plots
- WSL2 Ubuntu: Experimental environment

### Experimental setup

The ChampSim experiments use:

- One simulated CPU core
- 64-byte cache blocks
- 2 MB baseline LLC
- 16-way LLC associativity
- LRU replacement
- No prefetcher in the baseline configuration

Two experiments were conducted.

#### 1. Prefetcher comparison

Three configurations were compared:

- Baseline: no prefetcher
- Next-Line prefetcher
- IP-Stride prefetcher

All use the same 2 MB LLC configuration.

#### 2. LLC-size sensitivity

Three LLC capacities were compared:

- 512 KB
- 1 MB
- 2 MB

All use the baseline configuration without a prefetcher.

### Trace and simulation methodology

Kernel-specific traces were captured using Intel Pin and ChampSim's
Pin tracer.

The BFS and PageRank traces were bounded using kernel start and
stop symbols. The HPCG trace is a 10-million-instruction window
starting at CG_ref; it is not bounded by a kernel stop symbol.

ChampSim pilot simulations used:

- Warmup: 100,000 instructions
- ROI: 300,000 instructions

These are pilot-scale simulation windows, not full-program simulations.

### Metrics

- IPC: Instructions per cycle
- LLC load misses: Demand load misses at the LLC
- MPKI: LLC load misses per thousand instructions
- Average LLC miss latency
- Prefetch requests issued
- Useful prefetches

The ratio of useful prefetches to issued prefetches is a useful-prefetch
fraction. It is not prefetch coverage.

### Results

The following result files are included:

- `results/steady_summary.csv`
- `results/llc_sweep/llc_sweep_summary.csv`

Comparison plots:

- `results/ipc_comparison.png`
- `results/mpki_comparison.png`
- `results/miss_latency_comparison.png`
- `results/llc_sweep/llc_ipc_comparison.png`
- `results/llc_sweep/llc_mpki_comparison.png`
- `results/llc_sweep/llc_latency_comparison.png`

The pilot results show that the best prefetcher depends on the workload.
Next-Line performs well for BFS and HPCG in the tested windows, while
IP-Stride performs well for PageRank.

LLC-size sensitivity is relatively small for these particular pilot
windows. This should not be generalized to larger workloads.

### Roofline analysis

`results/hpcg_roofline.png` contains the measured HPCG performance point.

The current plot is a preliminary measured-point visualization, not
a complete roofline model. A verified hardware compute ceiling and
memory-bandwidth ceiling are still required for a complete roofline.

The measured HPCG pilot reported:

- Performance: approximately 1.58063 GFLOP/s
- Bandwidth: approximately 12.0806 GB/s
- Arithmetic intensity: approximately 0.1308 FLOP/byte

The HPCG run lasted approximately 52 seconds. It is a pilot run and
does not meet the benchmark's official 1800-second execution requirement.

### Important limitations

1. GAPBS uses a synthetic graph at the selected pilot scale.
2. ChampSim simulations use 300,000-instruction ROI windows.
3. BFS and PageRank traces are bounded kernel traces.
4. The HPCG trace is a truncated 10-million-instruction window.
5. The results are pilot-scale and should not be treated as universal
   performance conclusions.
6. Prefetch useful/issued fraction is not prefetch coverage.
7. The roofline plot is preliminary and does not yet contain verified
   hardware ceilings.
8. The simulated memory configuration is not a measurement of the
   laptop's physical memory hardware.

### Repository structure

```text
P16_Project/
├── ChampSim/                 # ChampSim source submodule
├── gapbs/                    # GAPBS source submodule
├── hpcg/                     # HPCG source submodule
├── configs/
│   ├── baseline.json
│   ├── next_line.json
│   ├── ip_stride.json
│   └── llc_sweep/
├── results/
│   ├── gapbs_pilot/
│   ├── hpcg_pilot/
│   ├── llc_sweep/
│   ├── steady_summary.csv
│   └── comparison plots
├── .gitignore
├── .gitmodules
└── README.md

## Reproducing the analysis

Requirements: Python 3 and Matplotlib.

Install Matplotlib if needed:
`python3 -m pip install --user matplotlib`

Run these commands from the project root, in order:

1. `python3 scripts/analyze_steady.py`
2. `python3 scripts/plot_steady.py`
3. `python3 scripts/analyze_llc_sweep.py`
4. `python3 scripts/plot_llc_sweep.py`

These scripts regenerate the summary CSV files and comparison plots
from existing ChampSim JSON outputs. They do not rerun simulations.

Initialize source submodules with:
`git submodule update --init --recursive`

Raw instruction traces and local build outputs are excluded because
of their size.

## Project focus

**Project:** P-16
**Track:** HPC and AI Memory Behaviour
**Focus:** HPC kernels, graph kernels, cache locality and prefetching
