"""Text helper tests."""

from __future__ import annotations

import unittest

from tests.helpers import TOOLS_DIR  # noqa: F401  (adds tools/ to sys.path)
from shortsseo.textutil import (
    count_allcaps_words,
    count_emoji,
    detect_language,
    extract_hashtags,
    find_keyword,
    strip_urls,
    truncate,
    word_tokens,
)


class TextUtilTests(unittest.TestCase):
    def test_language_korean(self):
        self.assertEqual(detect_language("에어프라이어 감자칩 바삭하게 하는 법"), "ko")

    def test_language_english(self):
        self.assertEqual(detect_language("Espresso tastes sour"), "en")

    def test_tokens_split_on_whitespace(self):
        self.assertEqual(len(word_tokens("에어프라이어 감자칩 바삭하게")), 3)

    def test_emoji_count(self):
        self.assertEqual(count_emoji("abc 🔥🥔"), 2)
        self.assertEqual(count_emoji("plain text"), 0)
        self.assertEqual(count_emoji("heart ❤️"), 1)

    def test_extract_hashtags_strips_trailing_punctuation(self):
        self.assertEqual(extract_hashtags("끝 #에어프라이어, #감자칩."), ["#에어프라이어", "#감자칩"])

    def test_extract_hashtags_ignores_double_hash_prefix(self):
        tags = extract_hashtags("##에어프라이어 #감자칩")
        self.assertIn("#감자칩", tags)
        self.assertTrue(all(t != "#" for t in tags))

    def test_keyword_position_case_insensitive(self):
        self.assertEqual(find_keyword("Espresso tastes sour", "espresso"), 0)
        self.assertEqual(find_keyword("no match", "espresso"), -1)
        self.assertEqual(find_keyword("anything", ""), -1)

    def test_allcaps_words(self):
        self.assertEqual(count_allcaps_words("NEVER THIS for that"), ["NEVER", "THIS"])

    def test_strip_urls(self):
        self.assertNotIn("http", strip_urls("see https://example.org/x now"))

    def test_truncate(self):
        self.assertEqual(len(truncate("가" * 100, 20)), 20)


if __name__ == "__main__":
    unittest.main()
