"""Evaluate each fault exhaustively and calculate the exact random-suite expectation."""
from collections import Counter
import csv
import json
import statistics
from itertools import groupby, product
from math import comb, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DESIGN = json.loads((ROOT / "design.json").read_text())
TRANSFORMS = {
    "drop_first": lambda x: x[1:],
    "drop_last": lambda x: x[:-1],
    "deduplicate": lambda x: list(dict.fromkeys(x)),
    "collapse_runs": lambda x: [value for value, _ in groupby(x)],
    "sort": sorted,
    "reverse": lambda x: x[::-1],
    "discard_zero": lambda x: [v for v in x if v != 0],
    "absolute": lambda x: list(map(abs, x)),
    "empty_to_zero": lambda x: x or [0],
}


def outcome(function, values):
    try:
        return ("value", function(values))
    except statistics.StatisticsError as error:
        return ("error", type(error).__name__)


def random_hit(total, distinguishing, budget):
    return 1 - comb(total - distinguishing, budget) / comb(total, budget)


def write_csv(name, header, rows):
    with (ROOT / "results" / name).open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    (ROOT / "results").mkdir(exist_ok=True)
    domain = [list(x) for n in range(DESIGN["max_length"] + 1)
              for x in product(DESIGN["alphabet"], repeat=n)]
    suite = DESIGN["ai_suite"]
    assert len({tuple(x) for x in suite}) == len(suite) and all(x in domain for x in suite)
    sizes = Counter(map(len, domain))
    budgets = Counter(map(len, suite))
    raw, faults = [], []
    for name in DESIGN["functions"]:
        function = getattr(statistics, name)
        expected = [outcome(function, x) for x in domain]
        for operator, transform in TRANSFORMS.items():
            distinguishing = []
            for values, reference in zip(domain, expected):
                observed = outcome(function, transform(values))
                differs = reference != observed
                if differs:
                    distinguishing.append(values)
                raw.append([name, operator, json.dumps(values), json.dumps(reference),
                            json.dumps(observed), int(differs), int(values in suite)])
            count = len(distinguishing)
            hit = any(x in distinguishing for x in suite)
            lengths = Counter(map(len, distinguishing))
            matched = 1 - prod(1 - random_hit(sizes[n], lengths[n], k) for n, k in budgets.items())
            faults.append([name, operator, count, int(hit),
                           random_hit(len(domain), count, len(suite)),
                           json.dumps(distinguishing[0]) if count else "", matched])
    write_csv("observations.csv", ["function","operator","input","oracle","observed","differs","ai_input"], raw)
    write_csv("faults.csv", ["function","operator","witnesses","ai_kill","random_probability","first_witness","length_matched_probability"], faults)
    for label, subset in [(name, [r for r in faults if r[0] == name]) for name in DESIGN["functions"]] + [("TOTAL", faults)]:
        active = [r for r in subset if r[2]]
        print(f"{label:12} {len(active):2} active | AI {sum(r[3] for r in active):2} | random expected {sum(r[4] for r in active):.4f} | length-matched {sum(r[6] for r in active):.4f}")


if __name__ == "__main__":
    main()
