#!/usr/bin/env python3
"""Sensitivity of the paper's misranking statistic to the no-Finish rule.

The protocol grades a run that never calls Finish as 0. This recomputes the
one-run-per-question bootstrap (10,000 seeded iterations) under that rule and
under the alternative that drops never-Finish runs from both the pooled
ordering and the sampling (a cell with no finished run contributes 0).

Usage: censoring.py --table tables/wad_replication.verdicts.csv.gz
                    --status tables/wad_replication_status.csv.gz
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import random
from collections import defaultdict
from pathlib import Path

BOOT_ITERS = 10_000


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--table", type=Path, required=True)
    ap.add_argument("--status", type=Path, required=True)
    args = ap.parse_args()
    status = {}
    for r in csv.DictReader(gzip.open(args.status, "rt")):
        status[(r["model"], r["item_id"], r["draw_id"])] = r["status"]
    cells: dict[tuple[str, str], list[tuple[str, int]]] = defaultdict(list)
    for r in csv.DictReader(gzip.open(args.table, "rt")):
        key = (r["model"], r["item_id"], r["draw_id"])
        cells[(r["model"], r["item_id"])].append((status[key], int(r["verdict"])))
    models = sorted({m for m, _ in cells})
    items = sorted({i for _, i in cells})

    def run(mode: str) -> tuple[float, tuple[str, ...], int]:
        keep = (lambda st: True) if mode == "graded0" else (lambda st: st == "finished")
        pooled = {}
        for m in models:
            draws = [v for i in items for st, v in cells[(m, i)] if keep(st)]
            pooled[m] = sum(draws) / len(draws)
        truth = tuple(sorted(models, key=lambda m: (-pooled[m], m)))
        empty = sum(1 for m in models for i in items
                    if not any(keep(st) for st, _ in cells[(m, i)]))
        seed = int.from_bytes(hashlib.sha256(f"wad-censoring-{mode}".encode()).digest()[:8], "big")
        rng = random.Random(seed)
        mis = 0
        for _ in range(BOOT_ITERS):
            means = {}
            for m in models:
                s = 0
                for i in items:
                    draws = [v for st, v in cells[(m, i)] if keep(st)]
                    s += draws[rng.randrange(len(draws))] if draws else 0
                means[m] = s / len(items)
            if tuple(sorted(models, key=lambda m: (-means[m], m))) != truth:
                mis += 1
        return mis / BOOT_ITERS, truth, empty

    for mode in ("graded0", "drop"):
        p, truth, empty = run(mode)
        print(f"{mode:8s} misrank={p:.1%}  pooled ordering={[t.split('-')[0] for t in truth]}"
              f"  cells-without-finished-run={empty}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
