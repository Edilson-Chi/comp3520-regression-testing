import statistics
import unittest
from itertools import combinations
from study import outcome, random_hit, TRANSFORMS


class Checks(unittest.TestCase):
    def test_probability_against_enumeration(self):
        for witnesses in range(8):
            suites = list(combinations(range(7), 4))
            hits = sum(any(x < witnesses for x in suite) for suite in suites)
            self.assertAlmostEqual(random_hit(7, witnesses, 4), hits / len(suites))

    def test_empty_sample(self):
        self.assertEqual(outcome(statistics.variance, []), ("error", "StatisticsError"))
        self.assertEqual(outcome(statistics.multimode, []), ("value", []))

    def test_order_sensitive_tie(self):
        data = [1, -1]
        self.assertEqual(outcome(statistics.mode, data), ("value", 1))
        self.assertEqual(outcome(statistics.mode, TRANSFORMS["sort"](data)), ("value", -1))

    def test_adjacent_and_nonadjacent_duplicates(self):
        data = [1, 1, 0, 1]
        self.assertEqual(TRANSFORMS["collapse_runs"](data), [1, 0, 1])
        self.assertEqual(TRANSFORMS["deduplicate"](data), [1, 0])
