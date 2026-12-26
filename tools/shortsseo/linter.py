"""Public entry: normalise a metadata dict, run every check, score, and decide a verdict."""

from __future__ import annotations

from typing import Any, Dict, List

from .limits import PLATFORM_DESC_MAX
from .models import Finding, LintResult, ScorePart
from .scoring import compute_score, decide_verdict, total_score
from .textutil import detect_language
from .validators import (
    check_description,
    check_disclosures,
    check_hook,
    check_tags,
    check_title,
)

_ALLOWED_PLATFORMS = tuple(PLATFORM_DESC_MAX.keys())


class MetaError(ValueError):
    """Raised when a metadata object cannot be linted."""


def _as_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, (int, float)):
        return str(value)
    raise MetaError(f"expected text, got {type(value).__name__}")


def _as_bool(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"true", "yes", "1", "y"}
    return bool(value)


def _as_list(value: Any) -> List[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value] if value.strip() else []
    if isinstance(value, list):
        out: List[str] = []
        for item in value:
            if isinstance(item, str):
                out.append(item)
            elif isinstance(item, (int, float)):
                out.append(str(item))
            else:
                raise MetaError("list fields must hold text")
        return out
    raise MetaError(f"expected a list or text, got {type(value).__name__}")


def normalize_meta(raw: Dict[str, Any], default_slug: str = "") -> Dict[str, Any]:
    """Validate types and fill defaults. Unknown platforms raise MetaError."""
    if not isinstance(raw, dict):
        raise MetaError("metadata must be a JSON object")

    platform = _as_text(raw.get("platform")).lower() or "youtube"
    if platform not in _ALLOWED_PLATFORMS:
        raise MetaError(f"platform must be one of {', '.join(_ALLOWED_PLATFORMS)}")

    title = _as_text(raw.get("title"))
    description = _as_text(raw.get("description"))
    slug = _as_text(raw.get("slug")) or default_slug
    language = _as_text(raw.get("language")).lower()
    if language not in {"ko", "en"}:
        language = detect_language(title + " " + description)

    return {
        "slug": slug,
        "platform": platform,
        "language": language,
        "primaryKeyword": _as_text(raw.get("primaryKeyword") or raw.get("keyword")),
        "title": title,
        "altTitles": _as_list(raw.get("altTitles")),
        "hook": _as_text(raw.get("hook")),
        "onScreenText": _as_text(raw.get("onScreenText")),
        "description": description,
        "hashtags": _as_list(raw.get("hashtags")),
        "tags": _as_list(raw.get("tags")),
        "pinnedComment": _as_text(raw.get("pinnedComment")),
        "thumbnailText": _as_text(raw.get("thumbnailText")),
        "affiliate": _as_bool(raw.get("affiliate")),
        "aiGenerated": _as_bool(raw.get("aiGenerated")),
        "paidPromotion": _as_bool(raw.get("paidPromotion")),
        "creditRequired": _as_bool(raw.get("creditRequired")),
        "disclosure": _as_text(raw.get("disclosure")),
    }


def lint_meta(raw: Dict[str, Any], slug: str = "", path: str = "",
              strict: bool = False) -> LintResult:
    """Lint one metadata object. Raises MetaError on malformed input."""
    meta = normalize_meta(raw, default_slug=slug)
    findings: List[Finding] = []

    check_title(meta, findings)
    check_hook(meta, findings)
    check_description(meta, findings)
    check_tags(meta, findings)
    check_disclosures(meta, findings)

    parts: List[ScorePart] = compute_score(meta)
    score = total_score(parts)
    verdict = decide_verdict(score, findings, strict=strict)

    return LintResult(
        slug=meta["slug"],
        platform=meta["platform"],
        language=meta["language"],
        keyword=meta["primaryKeyword"] or None,
        findings=findings,
        parts=parts,
        score=score,
        verdict=verdict,
        path=path,
    )
