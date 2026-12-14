import csv
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"

with open(RESULTS / "steady_summary.csv") as f:
    rows = list(csv.DictReader(f))

metrics = [
    ("IPC", "Instructions per Cycle", "ipc_comparison.png"),
    ("MPKI", "LLC Load MPKI", "mpki_comparison.png"),
    ("miss_latency", "Average LLC Miss Latency (cycles)", "miss_latency_comparison.png")
]

workloads = ["bfs", "pagerank", "hpcg"]
variants = ["baseline", "next_line", "ip_stride"]

for metric, ylabel, filename in metrics:
    fig, ax = plt.subplots(figsize=(9, 5))
    for workload in workloads:
        selected = [r for r in rows if r["workload"] == workload]
        values = [
            float(next(r[metric] for r in selected if r["variant"] == v))
            for v in variants
        ]
        ax.plot(variants, values, marker="o", label=workload.upper())

    ax.set_ylabel(ylabel)
    ax.set_title(ylabel + " by Workload and Prefetcher")
    ax.set_xlabel("Prefetcher")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(RESULTS / filename, dpi=200)
    plt.close(fig)
    print("Saved:", RESULTS / filename)

print("THREE GRAPHS GENERATED")
