"""Shared test helpers for the Shorts SEO Studio linter test suite."""

from __future__ import annotations

import copy
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List

TOOLS_DIR = Path(__file__).resolve().parent.parent
PLUGIN_DIR = TOOLS_DIR.parent / "plugin"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from shortsseo.linter import lint_meta  # noqa: E402


def base_meta() -> Dict[str, Any]:
    """A clean Korean YouTube Shorts pack that should score 100 and be READY."""
    return {
        "slug": "air-fryer-chips",
        "platform": "youtube",
        "language": "ko",
        "primaryKeyword": "에어프라이어 감자칩",
        "title": "에어프라이어 감자칩 바삭하게 하는 법",
        "altTitles": [],
        "hook": "에어프라이어 감자칩, 물에 담그지 않으면 바삭해지지 않아요",
        "onScreenText": "감자칩 바삭하게",
        "description": (
            "에어프라이어 감자칩을 바삭하게 만드는 법입니다. 물에 담갔다가 물기를 빼고 굽습니다. "
            "#에어프라이어 #감자칩"
        ),
        "hashtags": ["#에어프라이어", "#감자칩"],
        "tags": [
            "에어프라이어 감자칩",
            "감자칩 바삭하게",
            "에어프라이어 요리",
            "간단 간식",
            "감자 요리",
        ],
        "pinnedComment": "집에 있는 감자로 해보세요. 몇 분으로 하셨나요?",
        "thumbnailText": "바삭하게 하는 법",
        "affiliate": False,
        "aiGenerated": False,
        "paidPromotion": False,
        "creditRequired": False,
        "disclosure": "",
    }


def meta_with(**overrides: Any) -> Dict[str, Any]:
    m = copy.deepcopy(base_meta())
    m.update(overrides)
    return m


def english_meta() -> Dict[str, Any]:
    return {
        "slug": "espresso-sour-fix",
        "platform": "youtube",
        "language": "en",
        "primaryKeyword": "espresso tastes sour",
        "title": "Espresso tastes sour? The one fix to try",
        "hook": "Espresso tastes sour when your shot runs too fast.",
        "description": (
            "Why your espresso tastes sour and the one fix to try. "
            "#espresso #homebarista"
        ),
        "hashtags": ["#espresso", "#homebarista"],
        "tags": ["espresso tastes sour", "home barista fix", "espresso extraction", "sour shot"],
        "pinnedComment": "What dose and time are you running?",
        "thumbnailText": "Sour shot fix",
    }


def rules(res) -> List[str]:
    return [f.rule for f in res.findings]


def has_rule(res, rule: str) -> bool:
    return any(f.rule == rule for f in res.findings)


def find(res, rule: str):
    for f in res.findings:
        if f.rule == rule:
            return f
    return None


def severities(res, rule: str) -> Iterable[str]:
    return [f.severity for f in res.findings if f.rule == rule]


def lint(meta: Dict[str, Any], **kwargs):
    return lint_meta(meta, slug=meta.get("slug", "test"), **kwargs)
