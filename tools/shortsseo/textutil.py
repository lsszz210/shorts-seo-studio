"""Text helpers: language detection, token counts, emoji, hashtags, and masking.

No third-party libraries. Every helper is pure and safe on arbitrary Unicode input.
"""

from __future__ import annotations

import re
from typing import List

_HANGUL = re.compile(r"[\uac00-\ud7a3\u1100-\u11ff\u3130-\u318f]")
_WORD = re.compile(r"[A-Za-z0-9가-힣]+")
_ALLCAPS = re.compile(r"\b[A-Z]{4,}\b")
_HASHTAG = re.compile(r"#[^\s#]+")
_URL = re.compile(r"https?://\S+")

# Emoji and pictograph blocks (counted as one each; variation selectors and ZWJ ignored).
_EMOJI_RANGES = (
    (0x1F000, 0x1FAFF),
    (0x2600, 0x27BF),
    (0x1F1E6, 0x1F1FF),
    (0x2B00, 0x2BFF),
)


def is_mostly_korean(text: str) -> bool:
    """True when Hangul makes up more than 20 percent of the non-space characters."""
    compact = re.sub(r"\s+", "", text or "")
    if not compact:
        return False
    hangul = len(_HANGUL.findall(compact))
    return (hangul / len(compact)) > 0.20


def detect_language(text: str) -> str:
    return "ko" if is_mostly_korean(text) else "en"


def word_tokens(text: str) -> List[str]:
    """Whitespace tokens for hook length (works for Korean and English alike)."""
    return [t for t in re.split(r"\s+", (text or "").strip()) if t]


def words(text: str) -> List[str]:
    """Alphanumeric/Hangul word runs, used for repetition and ALL-CAPS checks."""
    return _WORD.findall(text or "")


def count_allcaps_words(text: str) -> List[str]:
    return _ALLCAPS.findall(text or "")


def count_emoji(text: str) -> int:
    n = 0
    for ch in text or "":
        cp = ord(ch)
        if 0xFE0F == cp or 0x200D == cp:
            continue
        if any(lo <= cp <= hi for lo, hi in _EMOJI_RANGES):
            n += 1
    return n


def extract_hashtags(text: str) -> List[str]:
    """Hashtags as written (trailing punctuation stripped, original case kept)."""
    out: List[str] = []
    for raw in _HASHTAG.findall(text or ""):
        tag = raw.rstrip(".,!?;:)'\"”’》」』")
        if len(tag) > 1:
            out.append(tag)
    return out


def count_links(text: str) -> int:
    return len(_URL.findall(text or ""))


def strip_urls(text: str) -> str:
    """Remove links before reporting claim evidence so no full link is echoed."""
    return _URL.sub("[link]", text or "")


def find_keyword(text: str, keyword: str) -> int:
    """Case-insensitive position of a keyword, or -1 when absent."""
    if not keyword:
        return -1
    return (text or "").lower().find(keyword.lower())


def truncate(text: str, limit: int = 60) -> str:
    text = (text or "").replace("\n", " ").strip()
    return text if len(text) <= limit else text[: limit - 1] + "…"
