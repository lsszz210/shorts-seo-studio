"""Hook rules H-01 .. H-05."""

from __future__ import annotations

import unittest

from tests.helpers import find, has_rule, lint, meta_with


class HookTests(unittest.TestCase):
    def test_clean_hook_passes(self):
        res = lint(meta_with())
        self.assertFalse(has_rule(res, "H-01"))
        self.assertFalse(has_rule(res, "H-02"))

    def test_h01_missing_hook_is_low(self):
        res = lint(meta_with(hook=""))
        self.assertEqual(find(res, "H-01").severity, "low")

    def test_h02_korean_greeting_is_high(self):
        res = lint(meta_with(hook="안녕하세요 오늘은 에어프라이어 감자칩을 바삭하게 만드는 법을 알려드릴게요"))
        self.assertEqual(find(res, "H-02").severity, "high")
        self.assertEqual(res.verdict, "NEEDS FIX")

    def test_h02_english_intro_is_high(self):
        res = lint(meta_with(hook="Hey guys, welcome back to the channel"))
        self.assertEqual(find(res, "H-02").severity, "high")

    def test_h02_greeting_after_window_passes(self):
        hook = "에어프라이어 감자칩을 바삭하게 만드는 물의 온도 차이가 정말 큽니다 여러분"
        res = lint(meta_with(hook=hook))
        self.assertFalse(has_rule(res, "H-02"))

    def test_h03_long_hook_is_medium(self):
        hook = " ".join(["에어프라이어"] + ["아주"] * 15) + " 감자칩"
        res = lint(meta_with(hook=hook))
        self.assertEqual(find(res, "H-03").severity, "medium")

    def test_h03_soft_long_hook_is_low(self):
        hook = "에어프라이어 감자칩 " + " ".join(["진짜"] * 8) + " 바삭하게"
        res = lint(meta_with(hook=hook))
        self.assertEqual(find(res, "H-03").severity, "low")

    def test_h04_keyword_missing_from_hook_is_medium(self):
        res = lint(meta_with(hook="물에 담그지 않으면 바삭해지지 않아요"))
        self.assertEqual(find(res, "H-04").severity, "medium")

    def test_h04_skipped_without_keyword(self):
        res = lint(meta_with(primaryKeyword="", hook="물에 담그지 않으면 바삭해지지 않아요"))
        self.assertFalse(has_rule(res, "H-04"))

    def test_h05_banned_claim_in_hook_is_high(self):
        res = lint(meta_with(hook="에어프라이어 감자칩, 이 방법이면 조회수 보장이에요"))
        self.assertEqual(find(res, "H-05").severity, "high")


if __name__ == "__main__":
    unittest.main()
