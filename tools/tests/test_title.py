"""Title rules T-01 .. T-09."""

from __future__ import annotations

import unittest

from tests.helpers import find, has_rule, lint, meta_with


class TitleTests(unittest.TestCase):
    def test_clean_title_has_no_title_findings(self):
        res = lint(meta_with())
        self.assertFalse(has_rule(res, "T-01"))
        self.assertEqual(res.verdict, "READY")

    def test_t01_empty_title_is_high(self):
        res = lint(meta_with(title=""))
        f = find(res, "T-01")
        self.assertIsNotNone(f)
        self.assertEqual(f.severity, "high")
        self.assertEqual(res.verdict, "NEEDS FIX")

    def test_t01_over_100_is_high(self):
        res = lint(meta_with(title="에어프라이어 감자칩 " + "가" * 90))
        self.assertEqual(find(res, "T-01").severity, "high")

    def test_t01_over_70_is_low(self):
        title = "에어프라이어 감자칩 " + "가" * 65
        self.assertGreater(len(title), 70)
        self.assertLessEqual(len(title), 100)
        res = lint(meta_with(title=title))
        self.assertEqual(find(res, "T-01").severity, "low")

    def test_t02_keyword_absent_is_medium(self):
        res = lint(meta_with(title="감자칩 바삭하게 하는 법"))
        self.assertEqual(find(res, "T-02").severity, "medium")

    def test_t02_keyword_late_is_medium(self):
        title = "집에서 간단하게 만드는 " + "가" * 30 + " 에어프라이어 감자칩"
        res = lint(meta_with(title=title))
        self.assertEqual(find(res, "T-02").severity, "medium")

    def test_t02_keyword_front_passes(self):
        res = lint(meta_with())
        self.assertFalse(has_rule(res, "T-02"))

    def test_t02_skipped_without_keyword(self):
        res = lint(meta_with(primaryKeyword=""))
        self.assertFalse(has_rule(res, "T-02"))

    def test_t03_hashtag_in_title_is_medium(self):
        res = lint(meta_with(title="에어프라이어 감자칩 바삭하게 하는 법 #꿀팁"))
        self.assertEqual(find(res, "T-03").severity, "medium")

    def test_t04_banned_claim_in_title_is_high(self):
        res = lint(meta_with(title="에어프라이어 감자칩 무조건 성공하는 법"))
        self.assertEqual(find(res, "T-04").severity, "high")

    def test_t04_english_guarantee_is_high(self):
        res = lint(meta_with(title="Guaranteed views for every Short"))
        self.assertEqual(find(res, "T-04").severity, "high")

    def test_t05_allcaps_is_low(self):
        res = lint(meta_with(title="Espresso tastes sour? The BEST EVER FIX to TRY"))
        self.assertEqual(find(res, "T-05").severity, "low")

    def test_t06_emoji_over_two_is_low(self):
        res = lint(meta_with(title="에어프라이어 감자칩 바삭하게 하는 법 🔥🔥🔥"))
        self.assertEqual(find(res, "T-06").severity, "low")

    def test_t06_two_emoji_passes(self):
        res = lint(meta_with(title="에어프라이어 감자칩 바삭하게 하는 법 🔥🥔"))
        self.assertFalse(has_rule(res, "T-06"))

    def test_t07_line_break_is_medium(self):
        res = lint(meta_with(title="에어프라이어 감자칩\n바삭하게 하는 법"))
        self.assertEqual(find(res, "T-07").severity, "medium")

    def test_t08_stacked_punctuation_is_low(self):
        res = lint(meta_with(title="에어프라이어 감자칩 바삭하게 하는 법!!"))
        self.assertEqual(find(res, "T-08").severity, "low")

    def test_t09_word_repeated_four_times_is_medium(self):
        res = lint(meta_with(title="에어프라이어 감자칩, 감자칩, 감자칩, 감자칩 정리"))
        self.assertEqual(find(res, "T-09").severity, "medium")

    def test_t09_three_repeats_pass(self):
        res = lint(meta_with(title="감자칩 감자칩 감자칩 정리"))
        self.assertFalse(has_rule(res, "T-09"))


if __name__ == "__main__":
    unittest.main()
