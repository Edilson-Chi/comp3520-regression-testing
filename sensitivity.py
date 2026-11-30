"""Enumerate all 9,720 suites sharing the AI suite's length profile."""
from collections import Counter, defaultdict
import csv
from itertools import combinations
import json
from study import ROOT, write_csv


def main():
    masks = defaultdict(int)
    fault_ids = {}
    with (ROOT / "results/observations.csv").open() as stream:
        for row in csv.DictReader(stream):
            fault = (row["function"], row["operator"])
            index = fault_ids.setdefault(fault, len(fault_ids))
            values = tuple(json.loads(row["input"]))
            masks[values] |= int(row["differs"]) << index
    single = [value for value in masks if len(value) == 1]
    long = [value for value in masks if len(value) == 4]
    counts = Counter()
    for a in single:
        base = masks[()] | masks[a]
        for b, c in combinations(long, 2):
            counts[(base | masks[b] | masks[c]).bit_count()] += 1
    write_csv("length_matched_distribution.csv", ["kills", "suites"], sorted(counts.items()))
    print(sorted(counts.items()))
    print("At least 57:", sum(n for k,n in counts.items() if k >= 57), "/", sum(counts.values()))


if __name__ == "__main__":
    main()
