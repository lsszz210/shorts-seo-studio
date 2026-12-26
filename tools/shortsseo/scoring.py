"""Packaging Score and verdict calculation.

Weights mirror ``references/scoring.md``:

    Search fit 25 · Hook 25 · Clarity and trust 20 · Description and hashtags 15 · Compliance 15

Items that depend on a primary keyword are skipped (not scored) when the keyword is absent,
and the total is normalised over the points that were possible.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

from .limits import (
    EMOJI_MAX,
    HASHTAG_RECOMMEND_MAX,
    HASHTAG_RECOMMEND_MIN,
    HOOK_WORDS_MAX,
    HOOK_WORDS_SOFT,
    KEYWORD_FRONT_WINDOW,
    PLATFORM_DESC_MAX,
    SCORE_READY_MIN,
    SCORE_STRICT_MIN,
    TAGS_SPECIFIC_MIN,
    YOUTUBE_TITLE_MAX,
)
from .models import Finding, ScorePart
from .patterns import (
    AFFILIATE_DISCLOSURE_PHRASES,
    AI_DISCLOSURE_PHRASES,
    BANNED_CLAIM_PATTERNS,
    CREDIT_MARKERS,
    GENERIC_TAGS,
    PAID_DISCLOSURE_PHRASES,
    SLOW_OPENERS,
    find_first,
)
from .textutil import (
    count_allcaps_words,
    count_emoji,
    extract_hashtags,
    find_keyword,
    word_tokens,
)

_STACKED_PUNCT = re.compile(r"[!?]{2,}|[.~]{4,}")


def _any_claim(text: str) -> bool:
    return any(rx.search(text) for rx in BANNED_CLAIM_PATTERNS)


def _affiliate_triggered(meta: Dict[str, Any]) -> bool:
    from .patterns import AFFILIATE_MARKERS

    if meta["affiliate"]:
        return True
    haystack = "\n".join(
        [meta["title"], meta["description"], meta["hook"], " ".join(meta["tags"]),
         " ".join(meta["hashtags"]), meta["pinnedComment"]]
    )
    return find_first(AFFILIATE_MARKERS, haystack) is not None


def compute_score(meta: Dict[str, Any]) -> List[ScorePart]:
    """Return the five score parts with earned and possible points."""
    title = meta["title"].strip()
    hook = meta["hook"].strip()
    desc = meta["description"].strip()
    kw = meta["primaryKeyword"]
    zone = meta["description"] + "\n" + meta["disclosure"]
    limit = PLATFORM_DESC_MAX.get(meta["platform"], PLATFORM_DESC_MAX["youtube"])

    # 1. Search fit (25)
    fit = ScorePart("Search fit")
    if kw:
        pos = find_keyword(title, kw)
        if pos < 0:
            fit.add(0, 10)
        elif pos < KEYWORD_FRONT_WINDOW:
            fit.add(10, 10)
        else:
            fit.add(5, 10)
    if not title:
        fit.add(0, 5)
    elif len(title) > YOUTUBE_TITLE_MAX:
        fit.add(2, 5)
    else:
        fit.add(5, 5)
    fit.add(0 if extract_hashtags(title) else 5, 5)
    specific = [t for t in meta["tags"]
                if t.strip() and t.strip().casefold() not in GENERIC_TAGS]
    fit.add(5 if len(specific) >= TAGS_SPECIFIC_MIN else 0, 5)

    # 2. Hook (25)
    hk = ScorePart("Hook")
    hk.add(5 if hook else 0, 5)
    if hook:
        hk.add(0 if find_first(SLOW_OPENERS, hook[:40]) else 5, 5)
        n = len(word_tokens(hook))
        if n <= HOOK_WORDS_SOFT:
            hk.add(5, 5)
        elif n <= HOOK_WORDS_MAX:
            hk.add(2, 5)
        else:
            hk.add(0, 5)
        if kw:
            hk.add(5 if find_keyword(hook, kw) >= 0 else 0, 5)
        hk.add(0 if _any_claim(hook) else 5, 5)

    # 3. Clarity and trust (20)
    ct = ScorePart("Clarity and trust")
    anywhere = "\n".join(
        [meta["title"], hook, meta["description"], meta["disclosure"],
         meta["pinnedComment"], meta["thumbnailText"], " ".join(meta["tags"])]
    )
    ct.add(0 if _any_claim(anywhere) else 10, 10)
    noisy = bool(_STACKED_PUNCT.search(title)) or len(count_allcaps_words(title)) > 1
    ct.add(0 if noisy else 5, 5)
    ct.add(0 if count_emoji(title) > EMOJI_MAX else 5, 5)

    # 4. Description and hashtags (15)
    dh = ScorePart("Description and hashtags")
    dh.add(5 if desc and len(desc) <= limit else 0, 5)
    in_desc = extract_hashtags(desc)
    effective = len(in_desc) if in_desc else len([t for t in meta["hashtags"] if str(t).strip()])
    dh.add(5 if HASHTAG_RECOMMEND_MIN <= effective <= HASHTAG_RECOMMEND_MAX else 0, 5)
    if kw and desc:
        dh.add(5 if find_keyword(desc[:100], kw) >= 0 else 0, 5)

    # 5. Compliance (15)
    cp = ScorePart("Compliance")
    aff = (not _affiliate_triggered(meta)) or (
        find_first(AFFILIATE_DISCLOSURE_PHRASES, zone) is not None)
    cp.add(6 if aff else 0, 6)
    ai_ok = (not meta["aiGenerated"]) or (find_first(AI_DISCLOSURE_PHRASES, zone) is not None)
    cp.add(3 if ai_ok else 0, 3)
    paid_ok = (not meta["paidPromotion"]) or (
        find_first(PAID_DISCLOSURE_PHRASES, zone) is not None)
    cp.add(3 if paid_ok else 0, 3)
    credit_ok = (not meta["creditRequired"]) or (find_first(CREDIT_MARKERS, zone) is not None)
    cp.add(3 if credit_ok else 0, 3)

    return [fit, hk, ct, dh, cp]


def total_score(parts: List[ScorePart]) -> int:
    earned = sum(p.earned for p in parts)
    possible = sum(p.possible for p in parts)
    if possible <= 0:
        return 0
    return int(round(100.0 * earned / possible))


def decide_verdict(score: int, findings: List[Finding], strict: bool = False) -> str:
    """NEEDS FIX on any High finding or a low score; --strict also blocks Medium."""
    if any(f.severity == "high" for f in findings):
        return "NEEDS FIX"
    threshold = SCORE_STRICT_MIN if strict else SCORE_READY_MIN
    if score < threshold:
        return "NEEDS FIX"
    if strict and any(f.severity == "medium" for f in findings):
        return "NEEDS FIX"
    return "READY"
