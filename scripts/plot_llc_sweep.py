import csv
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
folder = ROOT / "results" / "llc_sweep"

with open(folder / "llc_sweep_summary.csv") as f:
    rows = list(csv.DictReader(f))

metrics = [
    ("IPC", "Instructions per Cycle", "llc_ipc_comparison.png"),
    ("LLC_MPKI", "LLC Load MPKI", "llc_mpki_comparison.png"),
    ("LLC_avg_miss_latency", "Average LLC Miss Latency (cycles)", "llc_latency_comparison.png")
]

sizes = ["512KB", "1MB", "2MB"]
workloads = ["bfs", "pagerank", "hpcg"]

for metric, ylabel, filename in metrics:
    fig, ax = plt.subplots(figsize=(9, 5))

    for workload in workloads:
        selected = [r for r in rows if r["workload"] == workload]
        values = [
            float(next(r[metric] for r in selected if r["LLC_size"] == size))
            for size in sizes
        ]
        ax.plot(sizes, values, marker="o", label=workload.upper())

    ax.set_xlabel("LLC Size")
    ax.set_ylabel(ylabel)
    ax.set_title(ylabel + " Across LLC Sizes")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(folder / filename, dpi=200)
    plt.close(fig)
    print("Saved:", folder / filename)

print("LLC SWEEP GRAPHS GENERATED")
