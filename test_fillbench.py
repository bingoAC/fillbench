import unittest
from decimal import Decimal
from pathlib import Path
from fillbench import cost_bps, read_vwap, vwap


class TestFillbench(unittest.TestCase):
    def test_weighted(self):
        self.assertEqual(vwap([(10, 1), (20, 3)]), Decimal("17.5"))

    def test_example(self):
        root = Path(__file__).parent
        fills = read_vwap(root / "fills.csv")
        market = read_vwap(root / "market.csv")
        self.assertEqual(cost_bps(fills, market, "buy"), 3)
        self.assertEqual(cost_bps(fills, market, "sell"), -3)

    def test_invalid_rows(self):
        for rows in [[], [(0, 1)], [(1, -1)], [("NaN", 1)], [(1, "inf")], [("", 1)]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                vwap(rows)

    def test_unknown_side(self):
        with self.assertRaises(ValueError):
            cost_bps(100, 100, "hold")
