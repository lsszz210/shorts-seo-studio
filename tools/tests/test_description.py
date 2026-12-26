"""Description and hashtag rules D-01 .. D-06."""

from __future__ import annotations

import unittest

from tests.helpers import find, has_rule, lint, meta_with


class DescriptionTests(unittest.TestCase):
    def test_clean_description_passes(self):
        res = lint(meta_with())
        for rule in ("D-01", "D-02", "D-03", "D-04", "D-05", "D-06"):
            self.assertFalse(has_rule(res, rule), rule)

    def test_d06_empty_description_is_high(self):
        res = lint(meta_with(description="", hashtags=[]))
        self.assertEqual(find(res, "D-06").severity, "high")
        self.assertEqual(res.verdict, "NEEDS FIX")

    def test_d01_over_limit_is_high(self):
        res = lint(meta_with(description="에어프라이어 감자칩 " + "가" * 5000))
        self.assertEqual(find(res, "D-01").severity, "high")

    def test_d01_tiktok_limit_is_2200(self):
        desc = "에어프라이어 감자칩 " + "가" * 2300 + " #에어프라이어 #감자칩"
        res = lint(meta_with(platform="tiktok", description=desc))
        self.assertEqual(find(res, "D-01").severity, "high")

    def test_d02_keyword_not_in_first_100_is_medium(self):
        desc = "가" * 120 + " 에어프라이어 감자칩 #에어프라이어 #감자칩"
        res = lint(meta_with(description=desc))
        self.assertEqual(find(res, "D-02").severity, "medium")

    def test_d02_skipped_without_keyword(self):
        res = lint(meta_with(primaryKeyword=""))
        self.assertFalse(has_rule(res, "D-02"))

    def test_d03_zero_hashtags_is_low(self):
        desc = "에어프라이어 감자칩을 바삭하게 만드는 법입니다."
        res = lint(meta_with(description=desc, hashtags=[]))
        self.assertEqual(find(res, "D-03").severity, "low")

    def test_d03_one_hashtag_is_low(self):
        desc = "에어프라이어 감자칩을 바삭하게 만드는 법입니다. #에어프라이어"
        res = lint(meta_with(description=desc, hashtags=["#에어프라이어"]))
        self.assertEqual(find(res, "D-03").severity, "low")

    def test_d03_five_to_eight_is_low(self):
        desc = "에어프라이어 감자칩 법 #a #b #c #d #e"
        res = lint(meta_with(description=desc, hashtags=[]))
        self.assertEqual(find(res, "D-03").severity, "low")

    def test_d03_nine_is_medium(self):
        desc = "에어프라이어 감자칩 법 " + " ".join(f"#t{i}" for i in range(9))
        res = lint(meta_with(description=desc, hashtags=[]))
        self.assertEqual(find(res, "D-03").severity, "medium")

    def test_d03_over_60_is_high(self):
        desc = "에어프라이어 감자칩 법 " + " ".join(f"#t{i}" for i in range(61))
        res = lint(meta_with(description=desc, hashtags=[]))
        self.assertEqual(find(res, "D-03").severity, "high")

    def test_d04_duplicate_hashtag_is_low(self):
        desc = "에어프라이어 감자칩 법 #에어프라이어 #감자칩 #에어프라이어"
        res = lint(meta_with(description=desc, hashtags=[]))
        self.assertEqual(find(res, "D-04").severity, "low")

    def test_d04_double_hash_is_low(self):
        desc = "에어프라이어 감자칩 법 ##에어프라이어 #감자칩"
        res = lint(meta_with(description=desc, hashtags=[]))
        self.assertEqual(find(res, "D-04").severity, "low")

    def test_d04_hashtags_field_only_is_low(self):
        desc = "에어프라이어 감자칩을 바삭하게 만드는 법입니다."
        res = lint(meta_with(description=desc, hashtags=["#에어프라이어", "#감자칩"]))
        self.assertTrue(any(f.rule == "D-04" and f.field == "hashtags" for f in res.findings))

    def test_d05_banned_claim_in_description_is_high(self):
        desc = "에어프라이어 감자칩 수익 보장 방법입니다. #에어프라이어 #감자칩"
        res = lint(meta_with(description=desc))
        self.assertEqual(find(res, "D-05").severity, "high")


if __name__ == "__main__":
    unittest.main()
