"""Replay the converter follow-up and save every sampled suite."""
import csv
from pathlib import Path
from random import Random

FIXED = (32, 68, 31)
FAULTS = ("missing_parentheses", "flipped_fraction", "truncation")


def outcomes(inputs):
    caught = [False] * len(FAULTS)
    for f in inputs:
        # Independently rearranged reference: C = (5F - 160) / 9.
        expected = (5 * f - 160) / 9
        observed = (f - 32 * 5 / 9, (f - 32) * 9 / 5, int((f - 32) * 5 / 9))
        for index, value in enumerate(observed):
            if abs(value - expected) > 1e-9:
                caught[index] = True
    return caught


def main():
    rng = Random(3520)
    totals = [0] * len(FAULTS)
    with Path("results/temperature_trials.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("suite", "f1", "f2", "f3", *FAULTS))
        writer.writerow(("fixed", *FIXED, *map(int, outcomes(FIXED))))
        for trial in range(1, 1001):
            inputs = rng.sample(range(101), 3)
            caught = outcomes(inputs)
            writer.writerow((trial, *inputs, *map(int, caught)))
            for index, detected in enumerate(caught):
                totals[index] += detected
    for fault, total in zip(FAULTS, totals):
        print(f"{fault}: {total}/1000 random suites")


if __name__ == "__main__":
    main()
