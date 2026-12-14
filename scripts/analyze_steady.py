import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"

workloads = ["bfs", "pagerank", "hpcg"]
variants = ["baseline", "next_line", "ip_stride"]

columns = [
    "workload", "variant", "instructions", "cycles", "IPC",
    "LLC_load_misses", "MPKI", "prefetch_issued",
    "useful_prefetch", "useless_prefetch", "miss_latency"
]

rows = []

for workload in workloads:
    folder = RESULTS / ("hpcg_pilot" if workload == "hpcg" else "gapbs_pilot")

    for variant in variants:
        path = folder / f"{workload}_steady_{variant}.json"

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
            "variant": variant,
            "instructions": instructions,
            "cycles": cycles,
            "IPC": round(instructions / cycles, 4),
            "LLC_load_misses": misses,
            "MPKI": round(misses * 1000 / instructions, 4),
            "prefetch_issued": llc["prefetch issued"],
            "useful_prefetch": llc["useful prefetch"],
            "useless_prefetch": llc["useless prefetch"],
            "miss_latency": round(llc["miss latency"], 2)
        })

output = RESULTS / "steady_summary.csv"

with open(output, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved: {output}")
print(f"Experiments analyzed: {len(rows)}")
for row in rows:
    print(row["workload"], row["variant"],
          "IPC:", row["IPC"], "MPKI:", row["MPKI"])
