import unittest
from fractions import Fraction as F
from unittest.mock import patch

from src.g3_windows import (compare, correlations, doubled_ranks, load_blocks, match, select,
                            spearman, split_days, summarize)


def candidate(n, amount, tx, cls="C1"):
    return dict(block_number=n, slot=n, offset_s=0, delivered_wei=amount, broad_l1_tx=tx,
                narrow_l1_tx=0, block_class=cls)


class WindowTests(unittest.TestCase):
    def test_half_open_and_support(self):
        rows = [{"offset_s": x} for x in (-660, -600, -60, 0, 540, 600)]
        self.assertEqual(select(rows, "decline"), rows[1:3])
        self.assertEqual(select(rows, "after"), rows[3:5])
        self.assertEqual(select(rows, "focus", -60), rows[:4])
        for shift in (-300, 60):
            with self.assertRaises(ValueError):
                select(rows, "full", shift)

    def test_weekly_mean_and_direction(self):
        r = compare(2, [1, 1, 2, 5], 1)
        self.assertEqual((r["control_mean"], r["difference"], r["reversed"]), (F(9, 4), F(-1, 4), 1))
        tied = compare(2, [2]*4, -1)
        self.assertEqual((tied["sign"], tied["sign_changed"], tied["reversed"]), (0, 1, 0))
        with self.assertRaises(ValueError):
            compare(1, [0, 0, 0], -1)

    def test_q5_c1_only_tie_and_tolerance(self):
        rows = [candidate(10, 100, 21), candidate(11, 500, 21, "C3"),
                candidate(12, 60, 23), candidate(5, 80, 19)]
        pair, audit = match(rows)
        self.assertEqual([r["block_number"] for r in pair], [10, 12])
        self.assertEqual(audit[0]["max_l1_distance"], F(21, 10))
        self.assertEqual(len(match([rows[0], candidate(15, 5, 24)])[0]), 1)
        with self.assertRaises(ValueError):
            match(rows + [candidate(8, 5, 19)])

    def test_threshold_and_midrank(self):
        self.assertEqual(doubled_ranks([5, 2, 2, 4]), [8, 3, 3, 6])
        self.assertEqual(spearman([1, 2, 2], [9, 4, 4]), -1)
        self.assertIsNone(spearman([1]*3, [3, 2, 4]))
        rows = [dict(candidate(n, n, n), v_wei=n) for n in range(31)]
        with patch("src.g3_windows.spearman", side_effect=AssertionError):
            self.assertTrue(all(r["rho"] is None for r in correlations(rows[:-1])))
        stats = correlations(rows)
        self.assertEqual((stats[0]["positive_l1_c1"], stats[0]["c1_n"], stats[0]["rho"]), (30, 31, 1))
        self.assertIsNone(stats[-1]["rho"])

    def test_canonical_totals_and_relay_subsets(self):
        days = split_days(load_blocks())
        full = next(iter(days.values()))
        focus = select(full, "focus")
        stat = summarize(focus)
        self.assertEqual((stat["blocks"], stat["C1"]), (100, 83))
        self.assertEqual((stat["br_adopted_n_pk_obs"], stat["br_start_gap_obs"]), (17, 86))
        self.assertEqual(stat["c1_negative_net"], 1)
        self.assertEqual(stat["net_ratio"], stat["c1_pay_eth"] / stat["c1_net_eth"])
        self.assertEqual(stat["broad_l1_dep_share"], stat["broad_l1_dep_eth"] / stat["dep_eth"])
        self.assertEqual(sum(summarize(select(full, p))["v_sum_eth"] for p in ("decline", "after")),
                         stat["v_sum_eth"])
        self.assertEqual([r["block_number"] for r in match(focus)[0]], [26559917, 26559932])
