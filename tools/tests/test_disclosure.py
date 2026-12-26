"""Disclosure and claim rules C-01 .. C-05."""

from __future__ import annotations

import unittest

from tests.helpers import find, has_rule, lint, meta_with

COUPANG = "이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."


class DisclosureTests(unittest.TestCase):
    def test_no_flags_no_disclosure_needed(self):
        res = lint(meta_with())
        for rule in ("C-01", "C-02", "C-03", "C-04", "C-05"):
            self.assertFalse(has_rule(res, rule), rule)

    def test_c01_affiliate_flag_without_disclosure_is_high(self):
        res = lint(meta_with(affiliate=True))
        self.assertEqual(find(res, "C-01").severity, "high")
        self.assertEqual(res.verdict, "NEEDS FIX")

    def test_c01_marker_in_description_triggers(self):
        desc = "에어프라이어 감자칩 쿠팡 파트너스 링크 포함입니다. #에어프라이어 #감자칩"
        res = lint(meta_with(description=desc, affiliate=False))
        self.assertEqual(find(res, "C-01").severity, "high")

    def test_c01_coupang_sentence_passes(self):
        desc = (
            "에어프라이어 감자칩을 바삭하게 만드는 법입니다. " + COUPANG + " #에어프라이어 #감자칩"
        )
        res = lint(meta_with(description=desc, affiliate=True))
        self.assertFalse(has_rule(res, "C-01"))

    def test_c01_english_disclosure_passes(self):
        desc = ("Why espresso tastes sour and the fix. This video contains affiliate links. "
                "#espresso #homebarista")
        res = lint(meta_with(description=desc, affiliate=True))
        self.assertFalse(has_rule(res, "C-01"))

    def test_c01_disclosure_in_pinned_only_is_low(self):
        res = lint(meta_with(affiliate=True, pinnedComment=COUPANG))
        self.assertEqual(find(res, "C-01").severity, "low")

    def test_c01_disclosure_field_counts(self):
        res = lint(meta_with(affiliate=True, disclosure=COUPANG))
        self.assertFalse(has_rule(res, "C-01"))

    def test_c02_ai_flag_without_disclosure_is_medium(self):
        res = lint(meta_with(aiGenerated=True))
        self.assertEqual(find(res, "C-02").severity, "medium")

    def test_c02_ai_disclosure_passes(self):
        desc = "에어프라이어 감자칩 법입니다. 이 영상은 AI로 제작된 보이스가 포함되어 있습니다. #에어프라이어 #감자칩"
        res = lint(meta_with(aiGenerated=True, description=desc))
        self.assertFalse(has_rule(res, "C-02"))

    def test_c03_paid_without_disclosure_is_high(self):
        res = lint(meta_with(paidPromotion=True))
        self.assertEqual(find(res, "C-03").severity, "high")

    def test_c03_paid_disclosure_passes(self):
        desc = "에어프라이어 감자칩 법입니다. 이 영상은 유료 광고를 포함하고 있습니다. #에어프라이어 #감자칩"
        res = lint(meta_with(paidPromotion=True, description=desc))
        self.assertFalse(has_rule(res, "C-03"))

    def test_c04_credit_without_line_is_medium(self):
        res = lint(meta_with(creditRequired=True))
        self.assertEqual(find(res, "C-04").severity, "medium")

    def test_c04_credit_line_passes(self):
        desc = "에어프라이어 감자칩 법입니다. 출처: 원본 채널 이름. #에어프라이어 #감자칩"
        res = lint(meta_with(creditRequired=True, description=desc))
        self.assertFalse(has_rule(res, "C-04"))

    def test_c05_claim_in_pinned_comment_is_high(self):
        res = lint(meta_with(pinnedComment="이 방법이면 조회수 보장입니다"))
        self.assertEqual(find(res, "C-05").severity, "high")

    def test_c05_claim_in_thumbnail_text_is_high(self):
        res = lint(meta_with(thumbnailText="100% 효과"))
        self.assertEqual(find(res, "C-05").severity, "high")


if __name__ == "__main__":
    unittest.main()
