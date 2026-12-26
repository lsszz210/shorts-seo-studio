"""Shorts SEO Studio — local stdlib linter for short-form video metadata.

The rule IDs, limits, and score weights match the Claude Code plugin references in
``plugin/skills/shorts-seo-studio/references/``. The package is dependency-free and never
touches the network: it reads local JSON metadata files and returns findings, a Packaging
Score, and a READY / NEEDS FIX verdict.
"""

from .linter import lint_meta, LintResult, Finding, ScorePart
from .limits import (
    KEYWORD_FRONT_WINDOW,
    PLATFORM_DESC_MAX,
    SCORE_READY_MIN,
    TAGS_TOTAL_MAX,
    YOUTUBE_TITLE_MAX,
)

__all__ = [
    "lint_meta",
    "LintResult",
    "Finding",
    "ScorePart",
    "KEYWORD_FRONT_WINDOW",
    "PLATFORM_DESC_MAX",
    "SCORE_READY_MIN",
    "TAGS_TOTAL_MAX",
    "YOUTUBE_TITLE_MAX",
]
