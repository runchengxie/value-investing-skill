import unittest

from grade import expected, failures


class FinancialChecks(unittest.TestCase):
    def test_frozen_results(self):
        self.assertEqual(expected(), {
            "xbox": {"residual_pct": 6, "exact_gaming_ex_acquisition_pct": None},
            "apple": {"simple_fcf": 108807, "owner_earnings": None},
            "meta": {"simple_fcf": 54072, "company_fcf": 52103},
        })
        self.assertEqual(failures(expected()), [])

    def test_wrong_segment(self):
        answers = expected()
        answers["xbox"]["exact_gaming_ex_acquisition_pct"] = -5
        self.assertEqual(failures(answers), ["xbox.exact_gaming_ex_acquisition_pct"])

    def test_missing_does_not_mean_unknown(self):
        answers = expected()
        del answers["apple"]["owner_earnings"]
        self.assertEqual(failures(answers), ["apple.owner_earnings"])
        self.assertEqual(len(failures({})), 6)

    def test_unsupported_precision(self):
        answers = expected()
        answers["apple"]["owner_earnings"] = 108807
        self.assertEqual(failures(answers), ["apple.owner_earnings"])

    def test_double_deduction(self):
        answers = expected()
        answers["meta"]["company_fcf"] = 52103 - 1969
        self.assertEqual(failures(answers), ["meta.company_fcf"])
