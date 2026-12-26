"""Render lint results as text, Markdown, or JSON."""

from __future__ import annotations

from typing import Any, Dict, List

from .models import LintResult


def render_text(res: LintResult) -> str:
    lines = [
        f"[{res.verdict}] {res.slug or '(untitled)'} — score {res.score}/100",
        f"platform: {res.platform} · keyword: {res.keyword or 'not provided'}",
        "score parts: " + ", ".join(f"{p.name} {p.earned}/{p.possible}" for p in res.parts),
        f"findings: high {res.counts['high']} · medium {res.counts['medium']} · low {res.counts['low']}",
    ]
    for f in res.sorted_findings():
        hint = f" → {f.hint}" if f.hint else ""
        lines.append(f"  {f.severity:<6} {f.rule:<4} [{f.field}] {f.message}{hint}")
    if not res.findings:
        lines.append("  no findings")
    return "\n".join(lines)


def render_markdown(results: List[LintResult]) -> str:
    out: List[str] = ["# Shorts SEO Audit (linter)", ""]
    if len(results) > 1:
        out.append("| file | score | verdict | high | medium | low |")
        out.append("| --- | --- | --- | --- | --- | --- |")
        for r in results:
            c = r.counts
            out.append(f"| {r.path or r.slug} | {r.score} | {r.verdict} | {c['high']} | {c['medium']} | {c['low']} |")
        out.append("")

    for r in results:
        out.append(f"## {r.path or r.slug}")
        out.append("")
        out.append(f"Verdict: **{r.verdict}** · Packaging Score: **{r.score} / 100**")
        out.append("")
        out.append(f"Platform: {r.platform} · Primary keyword: {r.keyword or 'not provided'}")
        out.append("")
        out.append("| Rule | Severity | Field | Message | Hint |")
        out.append("| --- | --- | --- | --- | --- |")
        for f in r.sorted_findings():
            msg = f.message.replace("|", "\\|")
            hint = (f.hint or "").replace("|", "\\|")
            out.append(f"| {f.rule} | {f.severity.capitalize()} | {f.field} | {msg} | {hint} |")
        if not r.findings:
            out.append("| — | — | — | No findings | — |")
        out.append("")
        out.append("| Part | Earned | Possible |")
        out.append("| --- | --- | --- |")
        for p in r.parts:
            out.append(f"| {p.name} | {p.earned} | {p.possible} |")
        out.append("")
    return "\n".join(out)


def to_json_payload(results: List[LintResult]) -> Dict[str, Any]:
    return {
        "files": [r.to_dict() for r in results],
        "summary": {
            "files": len(results),
            "ready": sum(1 for r in results if r.verdict == "READY"),
            "needs_fix": sum(1 for r in results if r.verdict != "READY"),
            "high": sum(r.counts["high"] for r in results),
            "medium": sum(r.counts["medium"] for r in results),
            "low": sum(r.counts["low"] for r in results),
        },
    }
