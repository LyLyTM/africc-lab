"""Test kiểm chứng số học abstract arXiv:2612.46969."""
import unittest
from fractions import Fraction

import africc_lab as lab


class TestAfricc(unittest.TestCase):
    def test_seed_use_rate(self):
        self.assertEqual(lab.seed_use_rate(), Fraction(686, 737))
        self.assertAlmostEqual(float(lab.seed_use_rate()), 0.9308, places=4)

    def test_urls_per_contributor(self):
        self.assertEqual(lab.urls_per_contributor(), Fraction(11))

    def test_kept_share_of_index(self):
        self.assertAlmostEqual(float(lab.kept_share_of_index()) * 100,
                               0.2286, places=4)

    def test_index_pages_per_kept_doc(self):
        self.assertAlmostEqual(float(lab.index_pages_per_kept_doc()),
                               437.40, places=2)

    def test_seed_tokens(self):
        self.assertEqual(lab.seed_tokens(), Fraction(35_260_000))

    def test_seed_tokens_per_doc(self):
        self.assertAlmostEqual(
            float(lab.seed_tokens_per_doc_if_all_survive()), 536.44, places=2)

    def test_long_tail(self):
        self.assertEqual(lab.long_tail_tokens(), Fraction(211_560_000))
        self.assertAlmostEqual(float(lab.long_tail_tokens_per_language()),
                               1_042_167.49, places=2)
        self.assertEqual(lab.middle_languages(), 49)

    def test_top_vs_tail_ratio(self):
        self.assertAlmostEqual(
            float(lab.top_vs_long_tail_per_language_ratio()),
            4229.1667, places=3)

    def test_implied_review_counts(self):
        self.assertEqual(lab.implied_review_count(lab.LABEL_CORRECT), 536)
        self.assertEqual(lab.implied_review_count(lab.WOULD_KEEP), 350)

    def test_keep_rate_among_correct(self):
        self.assertEqual(lab.keep_rate_among_correct(), Fraction(350, 536))

    def test_error_rate_ratio(self):
        self.assertEqual(lab.error_rate_ratio(), Fraction(123, 40))

    def test_fineweb_share_scenarios(self):
        self.assertAlmostEqual(
            float(lab.fineweb_share_two_group(Fraction(92, 100))),
            0.3494, places=4)
        self.assertAlmostEqual(
            float(lab.fineweb_share_two_group(Fraction(1))),
            0.5610, places=4)


if __name__ == "__main__":
    unittest.main()
