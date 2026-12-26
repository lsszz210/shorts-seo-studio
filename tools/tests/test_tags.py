"""Tag rules G-01 .. G-06."""

from __future__ import annotations

import unittest

from tests.helpers import find, has_rule, lint, meta_with

SPECIFIC = ["에어프라이어 감자칩", "감자칩 바삭하게", "에어프라이어 요리", "간단 간식", "감자 요리"]


class TagTests(unittest.TestCase):
    def test_clean_tags_pass(self):
        res = lint(meta_with(tags=SPECIFIC))
        for rule in ("G-01", "G-02", "G-03", "G-04", "G-05", "G-06"):
            self.assertFalse(has_rule(res, rule), rule)

    def test_g01_over_500_chars_is_high(self):
        tags = SPECIFIC + ["가" * 100, "나" * 100, "다" * 100, "라" * 100, "마" * 100]
        res = lint(meta_with(tags=tags))
        self.assertEqual(find(res, "G-01").severity, "high")

    def test_g02_empty_is_low(self):
        res = lint(meta_with(tags=[]))
        self.assertEqual(find(res, "G-02").severity, "low")

    def test_g02_too_few_is_low(self):
        res = lint(meta_with(tags=SPECIFIC[:2]))
        self.assertEqual(find(res, "G-02").severity, "low")

    def test_g02_14_tags_is_low(self):
        tags = SPECIFIC + [f"구체 태그 {i}" for i in range(9)]
        res = lint(meta_with(tags=tags))
        self.assertEqual(find(res, "G-02").severity, "low")

    def test_g02_21_tags_is_medium(self):
        tags = SPECIFIC + [f"구체 태그 {i}" for i in range(16)]
        res = lint(meta_with(tags=tags))
        self.assertEqual(find(res, "G-02").severity, "medium")

    def test_g03_hash_prefix_is_medium(self):
        res = lint(meta_with(tags=SPECIFIC + ["#해시태그"]))
        self.assertEqual(find(res, "G-03").severity, "medium")

    def test_g04_whitespace_is_low(self):
        res = lint(meta_with(tags=SPECIFIC + [" 앞공백"]))
        self.assertEqual(find(res, "G-04").severity, "low")

    def test_g04_empty_string_is_low(self):
        res = lint(meta_with(tags=SPECIFIC + [""]))
        self.assertEqual(find(res, "G-04").severity, "low")

    def test_g05_duplicate_is_low(self):
        res = lint(meta_with(tags=SPECIFIC + ["에어프라이어 감자칩"]))
        self.assertEqual(find(res, "G-05").severity, "low")

    def test_g06_all_generic_is_medium(self):
        res = lint(meta_with(tags=["gaming", "funny", "viral", "shorts"]))
        self.assertEqual(find(res, "G-06").severity, "medium")

    def test_g06_half_generic_is_low(self):
        res = lint(meta_with(tags=["gaming", "funny", "에어프라이어 감자칩", "감자 요리"]))
        self.assertEqual(find(res, "G-06").severity, "low")

    def test_g06_one_generic_is_fine(self):
        res = lint(meta_with(tags=SPECIFIC + ["shorts"]))
        self.assertFalse(has_rule(res, "G-06"))


if __name__ == "__main__":
    unittest.main()
