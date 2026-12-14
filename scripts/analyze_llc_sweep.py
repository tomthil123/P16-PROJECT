import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
folder = ROOT / "results" / "llc_sweep"

workloads = ["bfs", "pagerank", "hpcg"]
sizes = ["512KB", "1MB", "2MB"]

columns = [
    "workload", "LLC_size", "IPC",
    "LLC_load_misses", "LLC_MPKI",
    "LLC_avg_miss_latency"
]

rows = []

for workload in workloads:
    for size in sizes:
        path = (ROOT / "results" / f"llc_{size}_{workload}_baseline.json") if size == "512KB" else folder / f"{workload}_{size}.json"

        with open(path) as f:
            data = json.load(f)

        roi = data[0]["roi"]
        core = roi["cores"][0]
        llc = roi["LLC"]

        instructions = core["instructions"]
        cycles = core["cycles"]
        misses = llc["LOAD"]["miss"][0]

        rows.append({
            "workload": workload,
            "LLC_size": size,
            "IPC": round(instructions / cycles, 4),
            "LLC_load_misses": misses,
            "LLC_MPKI": round(misses * 1000 / instructions, 4),
            "LLC_avg_miss_latency": round(llc["miss latency"], 2)
        })

output = folder / "llc_sweep_summary.csv"

with open(output, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

print("Saved:", output)
print("Experiments analyzed:", len(rows))
