"""Scoring and verdict tests."""

from __future__ import annotations

import unittest

from tests.helpers import english_meta, lint, meta_with


class ScoringTests(unittest.TestCase):
    def test_clean_korean_pack_scores_100(self):
        res = lint(meta_with())
        self.assertEqual(res.score, 100)
        self.assertEqual(res.verdict, "READY")
        self.assertEqual(res.findings, [])

    def test_clean_english_pack_is_ready(self):
        res = lint(english_meta())
        self.assertEqual(res.verdict, "READY")
        self.assertGreaterEqual(res.score, 90)

    def test_missing_keyword_drops_keyword_items_from_possible(self):
        res = lint(meta_with(primaryKeyword=""))
        self.assertTrue(all(p.possible <= 25 for p in res.parts))
        self.assertEqual(res.verdict, "READY")
        self.assertEqual(res.score, 100)

    def test_high_finding_blocks_ready_even_with_high_score(self):
        res = lint(meta_with(affiliate=True))
        self.assertGreaterEqual(res.score, 80)
        self.assertEqual(res.verdict, "NEEDS FIX")

    def test_strict_blocks_medium(self):
        res = lint(meta_with(aiGenerated=True), strict=True)
        self.assertEqual(res.verdict, "NEEDS FIX")

    def test_non_strict_allows_medium_if_score_high(self):
        res = lint(meta_with(aiGenerated=True))
        self.assertEqual(res.counts["medium"], 1)
        self.assertEqual(res.verdict, "READY")

    def test_strict_requires_90(self):
        # Low findings only: the score drops below 90 without any Medium finding.
        meta = meta_with(
            hook="",
            description="에어프라이어 감자칩 바삭하게 만드는 법입니다.",
            hashtags=[],
            title="에어프라이어 감자칩 바삭하게 하는 법 🔥🔥🔥",
        )
        normal = lint(meta)
        self.assertLess(normal.score, 90)
        self.assertEqual(normal.verdict, "READY")
        strict = lint(meta, strict=True)
        self.assertEqual(strict.verdict, "NEEDS FIX")

    def test_parts_sum_to_possible_100_with_keyword(self):
        res = lint(meta_with())
        self.assertEqual(sum(p.possible for p in res.parts), 100)
        self.assertEqual(len(res.parts), 5)

    def test_hook_items_not_scored_when_hook_missing(self):
        res = lint(meta_with(hook=""))
        hook_part = [p for p in res.parts if p.name == "Hook"][0]
        self.assertEqual(hook_part.possible, 5)
        self.assertEqual(hook_part.earned, 0)


if __name__ == "__main__":
    unittest.main()
