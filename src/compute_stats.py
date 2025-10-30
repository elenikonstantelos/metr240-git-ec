#!/usr/bin/env python3
import argparse, csv, math

p = argparse.ArgumentParser()
p.add_argument("-n", type=int, default=1000, help="grid size")
args = p.parse_args()

# stand-in for a model field: sin from 0..2π with n samples
field = [math.cos(2*math.pi*i/(args.n-1 if args.n>1 else 1)) for i in range(args.n)]

N = args.n
vmin = min(field) if field else float('nan')
vmax = max(field) if field else float('nan')
vmean = (sum(field)/len(field)) if field else float('nan')

stats = {"N": N, "min": float(vmin), "max": float(vmax), "mean": float(vmean)}

with open("results/summary.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=stats.keys())
    w.writeheader()
    w.writerow(stats)

print("Wrote results/summary.csv", stats)
