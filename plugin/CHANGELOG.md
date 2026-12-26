# Changelog

All notable changes to Shorts SEO Studio are recorded here. The format follows Keep a
Changelog and the project uses semantic versioning.

## [1.0.0] — 2026-12-26

### Added

- First public release of the Claude Code plugin bundle (Markdown-only, read tools only).
- Skill `shorts-pack`: ten Korean and English title candidates, two-second hook check,
  description, two to four hashtags, five to eight tags, pinned comment, thumbnail line,
  compliance checks, Packaging Score, and a READY or NEEDS FIX verdict.
- Skill `shorts-batch`: a folder of scripts to one upload-ready metadata JSON per script.
- Skill `shorts-audit`: lint existing metadata with rule IDs, score, and verdict.
- All three skills run as slash commands such as `/shorts-seo-studio:shorts-pack`.
- Read-only subagent `seo-reviewer` for a second-pass review.
- Reference library: platform limits, title formulas, hook rules, description and hashtag
  rules, disclosure rules, claim patterns, scoring, report template, metadata schema, audit
  steps.
- Antigravity plugin manifest and Gemini CLI extension manifest for cross-tool use.
- Bundled standard-library linter `tools/shorts_seo_lint.py` with a unit test suite in the
  repository (outside the plugin bundle).
