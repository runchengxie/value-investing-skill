import unittest
from decimal import Decimal as D

from grade import failures
from swx import expected_swx


class ScopeChecks(unittest.TestCase):
    def test_reconcile(self):
        results = expected_swx()
        may = results["may"]
        self.assertEqual(results["annual"]["reported_pct"], D("38.57"))
        self.assertEqual(may["residual_pct"], D("8.07"))
        self.assertEqual(may["recomputed_wan"], D("905.84") + D("416.96") - D("136.90"))
        self.assertEqual(may["recomputed_wan"] - may["disclosed_wan"], D("0.01"))
        self.assertEqual(round(may["disclosed_wan"] * 100 / D("14697.310370"), 2),
                         may["residual_pct"])

    def test_lookahead_and_wrong_base(self):
        answers = expected_swx()
        answers["annual"]["residual_pct"] = answers["may"]["residual_pct"]
        answers["may"]["legacy_pct"] = answers["may"]["residual_pct"]
        self.assertEqual(failures(answers, expected_swx()),
                         ["annual.residual_pct", "may.legacy_pct"])

    def test_omitted_and_conflated(self):
        answers = expected_swx()
        del answers["annual"]["residual_pct"]
        answers["may"]["disclosed_wan"] = answers["may"]["recomputed_wan"]
        self.assertEqual(failures(answers, expected_swx()),
                         ["annual.residual_pct", "may.disclosed_wan"])
