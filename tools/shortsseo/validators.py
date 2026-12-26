"""Rule checks for title, hook, description, tags, and disclosures.

Each ``check_*`` function appends ``Finding`` objects to the list it is given. Severity is
one of high, medium, or low. Rule IDs match the plugin reference documents.
"""

from __future__ import annotations

import re
from collections import Counter
from typing import Any, Dict, List

from .limits import (
    ALLCAPS_WORDS_MAX,
    EMOJI_MAX,
    HASHTAG_IGNORED_OVER,
    HASHTAG_RECOMMEND_MAX,
    HASHTAG_RECOMMEND_MIN,
    HOOK_WORDS_MAX,
    HOOK_WORDS_SOFT,
    KEYWORD_FRONT_WINDOW,
    PLATFORM_DESC_MAX,
    SLOW_OPENER_WINDOW,
    TAGS_COMFORT_MAX,
    TAGS_MIN_RECOMMENDED,
    TAGS_TOTAL_MAX,
    TAGS_WARN_OVER,
    TITLE_REPEAT_LIMIT,
    TITLE_SOFT_MAX,
    YOUTUBE_TITLE_MAX,
)
from .models import Finding
from .patterns import (
    AFFILIATE_DISCLOSURE_PHRASES,
    AFFILIATE_MARKERS,
    AI_DISCLOSURE_PHRASES,
    BANNED_CLAIM_PATTERNS,
    CREDIT_MARKERS,
    GENERIC_TAGS,
    PAID_DISCLOSURE_PHRASES,
    SLOW_OPENERS,
    find_all,
    find_first,
)
from .textutil import (
    count_allcaps_words,
    count_emoji,
    extract_hashtags,
    find_keyword,
    word_tokens,
    words,
)

_STACKED_PUNCT = re.compile(r"[!?]{2,}|[.~]{4,}")


def _add(findings: List[Finding], rule: str, severity: str, field: str, message: str,
         hint: str = "") -> None:
    findings.append(Finding(rule=rule, severity=severity, field=field,
                            message=message, hint=hint))


# ---------------------------------------------------------------------------------------
# Title (T-01 .. T-09)
# ---------------------------------------------------------------------------------------
def check_title(meta: Dict[str, Any], findings: List[Finding]) -> None:
    title = meta["title"].strip()
    kw = meta["primaryKeyword"]

    if not title:
        _add(findings, "T-01", "high", "title",
             "Title is empty.",
             "Write a title with the searched phrase first and the reason to watch.")
    else:
        n = len(title)
        if n > YOUTUBE_TITLE_MAX:
            _add(findings, "T-01", "high", "title",
                 f"Title is {n} characters, over the {YOUTUBE_TITLE_MAX}-character limit.",
                 "Cut the title to 70 characters or fewer.")
        elif n > TITLE_SOFT_MAX:
            _add(findings, "T-01", "low", "title",
                 f"Title is {n} characters; over {TITLE_SOFT_MAX} can be cut off on mobile.",
                 "Trim to the searched phrase plus a short reason to watch.")

    if kw and title:
        pos = find_keyword(title, kw)
        if pos < 0:
            _add(findings, "T-02", "medium", "title",
                 f"Primary keyword '{kw}' is not in the title.",
                 "Put the searched phrase in the title.")
        elif pos >= KEYWORD_FRONT_WINDOW:
            _add(findings, "T-02", "medium", "title",
                 f"Primary keyword starts at character {pos + 1}, after the first "
                 f"{KEYWORD_FRONT_WINDOW} characters.",
                 "Move the searched phrase to the front of the title.")

    title_tags = extract_hashtags(title)
    if title_tags:
        _add(findings, "T-03", "medium", "title",
             f"{len(title_tags)} hashtag(s) in the title: {' '.join(title_tags)}.",
             "Move hashtags to the end of the description.")

    claims = find_all(BANNED_CLAIM_PATTERNS, title)
    if claims:
        _add(findings, "T-04", "high", "title",
             f"Guarantee or absolute claim in the title: '{claims[0]}'.",
             "State what the video teaches or shows instead of a guaranteed outcome.")

    caps = count_allcaps_words(title)
    if len(caps) > ALLCAPS_WORDS_MAX:
        _add(findings, "T-05", "low", "title",
             f"{len(caps)} ALL-CAPS words in the title: {', '.join(caps[:3])}.",
             "Use sentence case; shouting reads as spam.")

    emoji = count_emoji(title)
    if emoji > EMOJI_MAX:
        _add(findings, "T-06", "low", "title",
             f"{emoji} emoji in the title (keep {EMOJI_MAX} or fewer).",
             "Remove extra emoji; the title is a search entry.")

    if "\n" in title or "\r" in title:
        _add(findings, "T-07", "medium", "title",
             "The title contains a line break.",
             "Keep the title on one line.")

    if _STACKED_PUNCT.search(title):
        _add(findings, "T-08", "low", "title",
             "Stacked punctuation in the title (for example !! or ? or ....).",
             "Use one mark; stacked punctuation reads as clickbait.")

    tokens = [w.lower() for w in words(title) if len(w) >= 2]
    repeated = [w for w, c in Counter(tokens).items() if c >= TITLE_REPEAT_LIMIT]
    if repeated:
        _add(findings, "T-09", "medium", "title",
             f"A word repeats {TITLE_REPEAT_LIMIT}+ times in the title: '{repeated[0]}'.",
             "Say the keyword once; remove the repeated word.")


# ---------------------------------------------------------------------------------------
# Hook (H-01 .. H-05)
# ---------------------------------------------------------------------------------------
def check_hook(meta: Dict[str, Any], findings: List[Finding]) -> None:
    hook = meta["hook"].strip()
    kw = meta["primaryKeyword"]

    if not hook:
        _add(findings, "H-01", "low", "hook",
             "No hook field; the first spoken sentence is missing.",
             "Add the first spoken sentence as the hook.")
        return

    window = hook[:SLOW_OPENER_WINDOW]
    opener = find_first(SLOW_OPENERS, window)
    if opener:
        _add(findings, "H-02", "high", "hook",
             f"Hook opens with a slow greeting or intro: '{opener}'.",
             "Open with the subject, result, or problem in the first two seconds.")

    n = len(word_tokens(hook))
    if n > HOOK_WORDS_MAX:
        _add(findings, "H-03", "medium", "hook",
             f"Hook is {n} words or tokens, over {HOOK_WORDS_MAX}.",
             "Cut the hook to about 10 spoken words.")
    elif n > HOOK_WORDS_SOFT:
        _add(findings, "H-03", "low", "hook",
             f"Hook is {n} words or tokens; aim for {HOOK_WORDS_SOFT} or fewer.",
             "Trim filler words so the hook fits two seconds.")

    if kw and find_keyword(hook, kw) < 0:
        _add(findings, "H-04", "medium", "hook",
             f"Primary keyword '{kw}' is not in the first sentence.",
             "Say the searched phrase out loud in the first sentence.")

    claims = find_all(BANNED_CLAIM_PATTERNS, hook)
    if claims:
        _add(findings, "H-05", "high", "hook",
             f"Guarantee or absolute claim in the hook: '{claims[0]}'.",
             "Replace the promise with what the video shows.")


# ---------------------------------------------------------------------------------------
# Description and hashtags (D-01 .. D-06)
# ---------------------------------------------------------------------------------------
def check_description(meta: Dict[str, Any], findings: List[Finding]) -> None:
    desc = meta["description"].strip()
    kw = meta["primaryKeyword"]
    limit = PLATFORM_DESC_MAX.get(meta["platform"], PLATFORM_DESC_MAX["youtube"])

    if not desc:
        _add(findings, "D-06", "high", "description",
             "Description is empty.",
             "Add one or two sentences with the keyword and two to four hashtags.")
    elif len(desc) > limit:
        _add(findings, "D-01", "high", "description",
             f"Description is {len(desc)} characters, over the {limit}-character limit.",
             "Shorten the description below the platform limit.")

    if desc and kw and find_keyword(desc[:100], kw) < 0:
        _add(findings, "D-02", "medium", "description",
             f"Primary keyword '{kw}' is not in the first 100 characters of the description.",
             "Put the searched phrase in the first sentence.")

    if desc:
        claims = find_all(BANNED_CLAIM_PATTERNS, desc)
        if claims:
            _add(findings, "D-05", "high", "description",
                 f"Guarantee or absolute claim in the description: '{claims[0]}'.",
                 "Remove the claim; describe what the video covers.")

    in_desc = extract_hashtags(desc)
    field_tags = [t for t in meta["hashtags"] if str(t).strip()]
    n_desc = len(in_desc)
    effective = n_desc if n_desc else len(field_tags)

    if effective > HASHTAG_IGNORED_OVER:
        _add(findings, "D-03", "high", "description",
             f"{effective} hashtags; over {HASHTAG_IGNORED_OVER} means all hashtags are ignored.",
             f"Keep {HASHTAG_RECOMMEND_MIN} to {HASHTAG_RECOMMEND_MAX} specific hashtags.")
    elif effective >= 9:
        _add(findings, "D-03", "medium", "description",
             f"{effective} hashtags in the description is too many.",
             f"Keep {HASHTAG_RECOMMEND_MIN} to {HASHTAG_RECOMMEND_MAX} specific hashtags.")
    elif effective == 1 or 5 <= effective <= 8:
        _add(findings, "D-03", "low", "description",
             f"{effective} hashtag(s); the comfortable range is "
             f"{HASHTAG_RECOMMEND_MIN} to {HASHTAG_RECOMMEND_MAX}.",
             "Pick two to four specific hashtags for the end of the description.")
    elif effective == 0:
        _add(findings, "D-03", "low", "description",
             "No hashtags in the description.",
             f"Add {HASHTAG_RECOMMEND_MIN} to {HASHTAG_RECOMMEND_MAX} specific hashtags at the end.")

    if in_desc:
        folded = [h.casefold() for h in in_desc]
        dupes = sorted({h for h, c in Counter(folded).items() if c > 1})
        if dupes:
            _add(findings, "D-04", "low", "description",
                 f"Duplicate hashtag(s): {', '.join(dupes)}.",
                 "Remove the duplicate hashtags.")
        if "##" in desc:
            _add(findings, "D-04", "low", "description",
                 "Double hash (##) found in the description.",
                 "Use single-hash hashtags such as #topic.")
    elif field_tags:
        _add(findings, "D-04", "low", "hashtags",
             "Hashtags are listed in the hashtags field but do not appear in the description.",
             "Append the hashtags to the end of the description.")


# ---------------------------------------------------------------------------------------
# Tags (G-01 .. G-06)
# ---------------------------------------------------------------------------------------
def check_tags(meta: Dict[str, Any], findings: List[Finding]) -> None:
    tags = [str(t) for t in meta["tags"]]
    n = len(tags)

    if not n:
        _add(findings, "G-02", "low", "tags",
             "No metadata tags.",
             "Add five to eight specific tags that pin the sub-niche.")
    joined = ",".join(t.strip() for t in tags)
    if len(joined) > TAGS_TOTAL_MAX:
        _add(findings, "G-01", "high", "tags",
             f"Tags total {len(joined)} characters, over the {TAGS_TOTAL_MAX}-character limit.",
             "Keep five to eight short, specific tags.")

    if 0 < n < TAGS_MIN_RECOMMENDED:
        _add(findings, "G-02", "low", "tags",
             f"{n} tag(s); add more specific tags (aim for 5 to 8).",
             "Add specific sub-niche tags and one or two common misspellings.")
    elif TAGS_COMFORT_MAX < n <= TAGS_WARN_OVER:
        _add(findings, "G-02", "low", "tags",
             f"{n} tags is a lot; five to eight specific tags work better.",
             "Remove broad or repeated tags.")
    elif n > TAGS_WARN_OVER:
        _add(findings, "G-02", "medium", "tags",
             f"{n} tags dilutes the topic context.",
             "Cut down to five to eight specific tags.")

    hashed = [t for t in tags if t.strip().startswith("#")]
    if hashed:
        _add(findings, "G-03", "medium", "tags",
             f"{len(hashed)} tag(s) start with # (for example {hashed[0]}).",
             "Remove the # prefix from metadata tags.")

    malformed = [t for t in tags if t == "" or t != t.strip()]
    if malformed:
        _add(findings, "G-04", "low", "tags",
             f"{len(malformed)} tag(s) are empty or have surrounding spaces.",
             "Trim the tag list.")

    folded = [t.strip().casefold() for t in tags if t.strip()]
    dupes = sorted({t for t, c in Counter(folded).items() if c > 1})
    if dupes:
        _add(findings, "G-05", "low", "tags",
             f"Duplicate tag(s): {', '.join(dupes)}.",
             "Remove the duplicate tags.")

    if n:
        generic = [t for t in tags if t.strip().casefold() in GENERIC_TAGS]
        if len(generic) == n:
            _add(findings, "G-06", "medium", "tags",
                 "Every tag is a generic word.",
                 "Replace broad words such as gaming, funny, viral, or shorts with specific phrases.")
        elif len(generic) * 2 >= n:
            _add(findings, "G-06", "low", "tags",
                 f"{len(generic)} of {n} tags are generic words.",
                 "Trade broad words for three-to-five-word niche phrases.")


# ---------------------------------------------------------------------------------------
# Disclosure and claims (C-01 .. C-05; C-06 needs a human)
# ---------------------------------------------------------------------------------------
def _has_affiliate_trigger(meta: Dict[str, Any]) -> bool:
    if meta["affiliate"]:
        return True
    haystack = "\n".join(
        [
            meta["title"],
            meta["description"],
            meta["hook"],
            " ".join(meta["tags"]),
            " ".join(meta["hashtags"]),
            meta["pinnedComment"],
        ]
    )
    return find_first(AFFILIATE_MARKERS, haystack) is not None


def check_disclosures(meta: Dict[str, Any], findings: List[Finding]) -> None:
    zone = meta["description"] + "\n" + meta["disclosure"]
    pinned = meta["pinnedComment"]

    # C-01 affiliate disclosure
    if _has_affiliate_trigger(meta):
        if find_first(AFFILIATE_DISCLOSURE_PHRASES, zone) is None:
            if find_first(AFFILIATE_DISCLOSURE_PHRASES, pinned) is not None:
                _add(findings, "C-01", "low", "pinnedComment",
                     "Affiliate disclosure appears only in the pinned comment.",
                     "Move the disclosure sentence into the description.")
            else:
                _add(findings, "C-01", "high", "disclosure",
                     "An affiliate or product-link marker is present but no affiliate "
                     "disclosure phrase is in the description.",
                     "Add the disclosure sentence at the top of the description.")

    # C-02 AI-generated content disclosure
    if meta["aiGenerated"] and find_first(AI_DISCLOSURE_PHRASES, zone) is None:
        _add(findings, "C-02", "medium", "disclosure",
             "AI-generated flag is set but no AI disclosure line is present.",
             "Add an AI disclosure line and switch on the platform synthetic content setting at upload.")

    # C-03 paid promotion disclosure
    if meta["paidPromotion"] and find_first(PAID_DISCLOSURE_PHRASES, zone) is None:
        _add(findings, "C-03", "high", "disclosure",
             "Paid promotion flag is set but no paid promotion disclosure line is present.",
             "Add a paid promotion disclosure sentence to the description.")

    # C-04 credit for third-party clip, image, or music
    if meta["creditRequired"] and find_first(CREDIT_MARKERS, zone) is None:
        _add(findings, "C-04", "medium", "disclosure",
             "Credit required flag is set but no credit line is present.",
             "Add a credit line with the source, original title or track, and an identifier.")

    # C-05 banned claim anywhere (aggregate; field-level rules also fire)
    haystack = "\n".join(
        [meta["title"], meta["hook"], meta["description"], meta["disclosure"],
         meta["pinnedComment"], meta["thumbnailText"], " ".join(meta["tags"])]
    )
    claims = find_all(BANNED_CLAIM_PATTERNS, haystack)
    if claims:
        _add(findings, "C-05", "high", "any",
             f"Guarantee or absolute claim found: '{claims[0]}'.",
             "Remove or soften the claim in every field where it appears.")
