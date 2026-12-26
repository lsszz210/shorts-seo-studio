"""Small data containers used across the linter."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

SEVERITY_ORDER = {"high": 0, "medium": 1, "low": 2}


@dataclass(frozen=True)
class Finding:
    """One rule hit. ``severity`` is high, medium, or low."""

    rule: str
    severity: str
    field: str
    message: str
    hint: str = ""

    def to_dict(self) -> Dict[str, str]:
        return {
            "rule": self.rule,
            "severity": self.severity,
            "field": self.field,
            "message": self.message,
            "hint": self.hint,
        }


@dataclass
class ScorePart:
    """Earned and possible points for one of the five Packaging Score parts."""

    name: str
    earned: int = 0
    possible: int = 0

    def add(self, earned: int, possible: int) -> None:
        self.earned += earned
        self.possible += possible

    def to_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "earned": self.earned, "possible": self.possible}


@dataclass
class LintResult:
    """Result for one metadata file."""

    slug: str
    platform: str
    language: str
    keyword: Optional[str]
    findings: List[Finding] = field(default_factory=list)
    parts: List[ScorePart] = field(default_factory=list)
    score: int = 0
    verdict: str = "READY"
    path: str = ""

    @property
    def counts(self) -> Dict[str, int]:
        out = {"high": 0, "medium": 0, "low": 0}
        for f in self.findings:
            out[f.severity] = out.get(f.severity, 0) + 1
        return out

    def sorted_findings(self) -> List[Finding]:
        return sorted(self.findings, key=lambda f: (SEVERITY_ORDER.get(f.severity, 9), f.rule))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "path": self.path,
            "slug": self.slug,
            "platform": self.platform,
            "language": self.language,
            "keyword": self.keyword,
            "score": self.score,
            "verdict": self.verdict,
            "counts": self.counts,
            "parts": [p.to_dict() for p in self.parts],
            "findings": [f.to_dict() for f in self.sorted_findings()],
        }
