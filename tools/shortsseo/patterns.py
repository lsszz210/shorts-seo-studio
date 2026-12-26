"""Literal regex patterns for claims, markers, and disclosure phrases.

These mirror ``plugin/skills/shorts-seo-studio/references/claim-patterns.md``. They are
data only (no code execution) and are compiled once at import time.
"""

from __future__ import annotations

import re
from typing import Iterable, List, Pattern, Tuple

# Banned guarantee and absolute claims (C-05 / T-04 / H-05 / D-06).
BANNED_CLAIM_PATTERNS: Tuple[Pattern[str], ...] = tuple(
    re.compile(p, re.IGNORECASE)
    for p in (
        r"조회수\s*(보장|폭발|대박|터짐)",
        r"(수익|월\s*\d+\s*만?\s*원|돈)\s*(보장|번다|벌어)",
        r"무조건\s*(성공|대박|오르|터|팔|효과|좋아|가능)",
        r"100\s*%\s*(효과|보장|성공|회복|완치|안전)",
        r"(완치|치료|치유|부작용\s*없|재발\s*없)",
        r"(원금|수익률?)\s*(보장|안전)",
        r"평생\s*(무료|보장)",
        r"절대\s*(실패|후회)\s*없",
        r"(먹기만|바르기만|쓰기만)\s*하면",
        r"(1위|최고)\s*(보장|확정)",
        r"guaranteed\s+(results?|views?|income|growth|weight\s*loss|cure|sales)",
        r"100\s*%\s*(guaranteed|effective|cure|safe)",
        r"\bcures?\b",
        r"no\s+side\s+effects",
        r"risk[-\s]?free",
        r"get\s+rich\s+quick",
        r"overnight\s+(success|wealth|results)",
        r"never\s+fails?",
        r"(lose|burn)\s+\d+\s*(kg|lbs|pounds)\s+in\s+\d+\s+(days|weeks)",
        r"(earn|make)\s+\$\d[\d,]*\s*(a|per)\s*(day|week|month)",
        r"passive\s+income\s+guaranteed",
    )
)

# Affiliate or product-link markers that trigger the C-01 check.
AFFILIATE_MARKERS: Tuple[Pattern[str], ...] = tuple(
    re.compile(p, re.IGNORECASE)
    for p in (
        r"쿠팡\s*파트너스",
        r"제휴\s*(링크|마케팅|수수료|파트너)",
        r"어필리에이트",
        r"수수료를?\s*(받|제공)",
        r"(쿠폰|할인)\s*코드",
        r"내돈내산",
        r"협찬",
        r"대가를?\s*받",
        r"파트너\s*링크",
        r"구매\s*링크",
        r"\baffiliate\b",
        r"\bcommission\b",
        r"referral\s+code",
        r"coupon\s+code",
        r"discount\s+code",
        r"partner\s+link",
        r"paid\s+link",
        r"\bsponsored\b",
        r"#ad\b",
        r"#sponsored\b",
        r"paid\s+promotion",
    )
)

# Phrases that count as an affiliate disclosure (C-01).
AFFILIATE_DISCLOSURE_PHRASES: Tuple[Pattern[str], ...] = tuple(
    re.compile(p, re.IGNORECASE)
    for p in (
        r"쿠팡\s*파트너스\s*활동의?\s*일환",
        r"일정액의?\s*수수료를?\s*제공\s*받",
        r"수수료를?\s*받을\s*수\s*있",
        r"경제적\s*이해관계",
        r"대가를?\s*받(아|고)",
        r"협찬(을)?\s*받",
        r"유료\s*(광고|프로모션)",
        r"광고\s*포함",
        r"제휴\s*링크가?\s*포함",
        r"affiliate\s+link",
        r"may\s+earn\s+(a\s+)?commission",
        r"paid\s+(partnership|promotion|sponsorship)",
        r"sponsored\s+by",
        r"thanks\s+to\s+.+\s+for\s+sponsoring",
        r"#ad\b",
        r"#sponsored\b",
        r"contains\s+affiliate",
    )
)

# AI-generated content disclosure phrases (C-02).
AI_DISCLOSURE_PHRASES: Tuple[Pattern[str], ...] = tuple(
    re.compile(p, re.IGNORECASE)
    for p in (
        r"AI\s*로?\s*(생성|제작|보이스|음성|이미지|합성)",
        r"인공지능",
        r"AI[-\s]generated",
        r"synthetic\s+(media|voice|content)",
        r"AI\s+voice",
        r"AI\s+avatar",
    )
)

# Paid promotion disclosure phrases (C-03).
PAID_DISCLOSURE_PHRASES: Tuple[Pattern[str], ...] = tuple(
    re.compile(p, re.IGNORECASE)
    for p in (
        r"유료\s*(광고|프로모션)",
        r"협찬(을)?\s*받",
        r"광고\s*포함",
        r"브랜드\s*제공",
        r"paid\s+(promotion|partnership|sponsorship)",
        r"sponsored\s+by",
        r"\bsponsorship\b",
        r"\bgifted\s+by\b",
        r"#ad\b",
    )
)

# Credit markers for third-party clips, images, or music (C-04 / D-05).
CREDIT_MARKERS: Tuple[Pattern[str], ...] = tuple(
    re.compile(p, re.IGNORECASE)
    for p in (
        r"출처",
        r"원본",
        r"ⓒ",
        r"©",
        r"Music:",
        r"Photo:",
        r"Credit:",
        r"Source:",
        r"video\s+ID",
    )
)

# Slow hook openers (H-02). Matched only against the first SLOW_OPENER_WINDOW characters.
SLOW_OPENERS: Tuple[Pattern[str], ...] = tuple(
    re.compile(p, re.IGNORECASE)
    for p in (
        r"안녕하세요",
        r"여러분",
        r"오늘은",
        r"오늘\s*알려드릴",
        r"이\s*영상에서는",
        r"구독",
        r"좋아요",
        r"처음\s*오신\s*분",
        r"^\s*hello\b",
        r"\bhi\s+guys\b",
        r"\bhey\s+guys\b",
        r"welcome\s+back",
        r"in\s+this\s+video",
        r"today\s+i\s+want\s+to",
        r"let\s+me\s+introduce",
        r"don'?t\s+forget\s+to\s+subscribe",
    )
)

# Generic tag words that pin no sub-niche (G-06).
GENERIC_TAGS = frozenset(
    {
        "gaming",
        "game",
        "funny",
        "viral",
        "shorts",
        "short",
        "youtube",
        "youtube shorts",
        "trending",
        "fyp",
        "foryou",
        "추천",
        "쇼츠",
        "숏츠",
        "유튜브",
        "인기",
        "재밌는",
        "웃긴",
    }
)

# Korean 쿠팡 파트너스 disclosure sentence that is checked verbatim in reports.
COUPANG_DISCLOSURE_SENTENCE = (
    "이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."
)


def find_first(patterns: Iterable[Pattern[str]], text: str) -> str | None:
    """Return the matched substring of the first pattern that hits, or None."""
    for rx in patterns:
        m = rx.search(text)
        if m:
            return m.group(0)
    return None


def find_all(patterns: Iterable[Pattern[str]], text: str) -> List[str]:
    """Return every distinct matched substring across all patterns, in order."""
    hits: List[str] = []
    for rx in patterns:
        for m in rx.finditer(text):
            hit = m.group(0).strip()
            if hit and hit not in hits:
                hits.append(hit)
    return hits
