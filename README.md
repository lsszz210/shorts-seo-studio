# Shorts SEO Studio

**Packaging QA for YouTube Shorts, Instagram Reels, and TikTok — Korean and English.**

Shorts SEO Studio is a Claude Code plugin bundle (also loadable in Antigravity and Gemini CLI)
that turns a script, caption, or topic into an upload-ready pack: ten title candidates, a
two-second hook check, a description, two to four hashtags, five to eight tags, a pinned
comment, and a thumbnail line. It checks platform limits, banned guarantee claims, affiliate
disclosure, AI-generated content disclosure, paid promotion, and music credits, scores the
pack out of 100, and returns one verdict: **READY** or **NEEDS FIX**.

- Plugin bundle (Claude directory target): [`plugin/`](plugin/) — Markdown-only, read tools
  only (`Read`, `Grep`, `Glob`, `LS`), no scripts, hooks, MCP servers, binaries, or telemetry.
- Optional standard-library linter and unit tests: [`tools/`](tools/)

## Install

```text
claude plugin marketplace add lsszz210/shorts-seo-studio
claude plugin install shorts-seo-studio@human-api-lab
```

Then run `/shorts-seo-studio:shorts-pack`, `/shorts-seo-studio:batch-seo`, or
`/shorts-seo-studio:meta-audit`. See [`plugin/README.md`](plugin/README.md) and
[`plugin/README.ko.md`](plugin/README.ko.md) for full usage.

## Repository layout

| Path | What it is |
| --- | --- |
| `.claude-plugin/marketplace.json` | Marketplace `human-api-lab`, plugin source `./plugin` |
| `plugin/` | The Claude directory plugin root (submit with plugin path `plugin`) |
| `plugin/skills/` | Three skills: `shorts-seo-studio`, `shorts-batch`, `shorts-meta-audit` |
| `plugin/commands/` | `/shorts-pack`, `/batch-seo`, `/meta-audit` |
| `plugin/agents/` | Read-only `seo-reviewer` subagent |
| `plugin/.antigravity-plugin/plugin.json` | Antigravity plugin manifest |
| `plugin/gemini-extension.json` + `plugin/rules/GEMINI.md` | Gemini CLI extension manifest and context |
| `tools/shorts_seo_lint.py` | Optional stdlib linter for metadata JSON |
| `tools/tests/` | 120 unit tests (rules, scoring, CLI, docs consistency) |
| `MARKET_RESEARCH.md` | Market research and selection rationale (2026-12-26) |

## Optional linter

```bash
python3 tools/shorts_seo_lint.py tools/examples/air-fryer-chips.json
python3 tools/shorts_seo_lint.py meta/ --format markdown --out audit.md
```

Exit codes: `0` READY, `1` NEEDS FIX, `2` error. See [`tools/README.md`](tools/README.md).

## Tests

```bash
cd tools && python3 -m unittest discover -s tests -t .
```

## Privacy, security, licence

- Privacy: [`plugin/PRIVACY.md`](plugin/PRIVACY.md)
- Security: [`plugin/SECURITY.md`](plugin/SECURITY.md)
- Changelog: [`plugin/CHANGELOG.md`](plugin/CHANGELOG.md)
- Licence: MIT — see [`LICENSE`](LICENSE)

No promise of views, income, or ranking is made by this project. Platform limits reflect the
December 2026 public guides and can change.
