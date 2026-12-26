# Shorts SEO Studio

**Packaging QA for short-form video, built for the pre-upload step.** Shorts SEO Studio turns
a script, caption, or topic into an upload-ready pack for YouTube Shorts, Instagram Reels, and
TikTok in Korean and English: ten title candidates, a two-second hook check, a description,
two to four hashtags, five to eight tags, a pinned comment, and a thumbnail line. It then
checks platform limits, banned guarantee claims, affiliate disclosure, AI-generated content
disclosure, paid promotion, and music credits, scores the pack out of 100, and returns one
verdict: **READY** or **NEEDS FIX**.

Shorts SEO Studio is a Markdown-only Claude Code plugin bundle (also loadable in Antigravity
and Gemini CLI). It contains no scripts, hooks, MCP servers, binaries, or telemetry. Everything
runs inside your session against local files only; nothing is uploaded, stored remotely, or
sent anywhere by the plugin.

## Install

Add the marketplace and install the plugin:

```text
claude plugin marketplace add lsszz210/shorts-seo-studio
claude plugin install shorts-seo-studio@human-api-lab
```

To load a local checkout for one session without installing:

```text
claude --plugin-dir ./plugin
```

Start a new session after installing, then run one of the skills as a slash command:

```text
/shorts-seo-studio:shorts-pack
/shorts-seo-studio:shorts-batch
/shorts-seo-studio:shorts-audit
```

You can also ask in plain language — "이 쇼츠 대본으로 제목·설명·해시태그 만들어서 점검해줘"
or "audit this Shorts title and description before I upload" — and the matching skill
triggers on its description.

## Skills and slash commands

| Invoke | What it does |
| --- | --- |
| `/shorts-seo-studio:shorts-pack` | One script, caption, or topic → complete upload pack and `Shorts SEO Report.md`. |
| `/shorts-seo-studio:shorts-batch --dir scripts/` | Every script in a folder → one upload-ready metadata JSON per script in `meta/`, plus a summary table. |
| `/shorts-seo-studio:shorts-audit --path meta/` | Existing metadata (JSON or labelled text) → findings by rule ID, score, verdict, exact lines to change. |

Flags for `shorts-pack`: `--lang ko|en|both`, `--platform youtube|tiktok|reels`,
`--keyword "..."`, `--affiliate`, `--ai`, `--paid`, `--credit`, `--out <file>`.

The plugin also ships a read-only subagent, `seo-reviewer`, for a second-pass review of a
named pack. It returns findings, a score, and a verdict recommendation without editing
anything.

## What it checks

**Platform limits** (December 2026 public guides)

- YouTube Shorts: title 100 characters, keyword inside the first 40 characters, description
  5,000 characters, hashtags over 60 are all ignored, up to 3 hashtags appear beside the
  title, tags 500 characters in total. TikTok and Reels captions: 2,200 characters.
- Two to four specific hashtags in the description, none in the title. Five to eight specific
  metadata tags plus common misspellings.
- The first two seconds: a subject or result in the first frame, no slow greeting, about ten
  spoken words, the primary keyword in the first sentence.

**Claims and disclosure**

- Banned guarantee and absolute claims in Korean and English (for example view, income, or
  ranking promises, `무조건`, `100% 효과`, `부작용 없음`, `guaranteed results`, `cures`).
- Affiliate disclosure when a partner or product-link marker is present, including the full
  Korean 쿠팡 파트너스 sentence.
- AI-generated content disclosure plus a reminder to switch on the platform's synthetic
  content setting at upload.
- Paid promotion and sponsorship disclosure.
- Credit lines for third-party clips, images, and music.
- Honest packaging: the title and thumbnail must not promise what the script does not show.

**Packaging Score (100)**

- Search fit 25 · Hook 25 · Clarity and trust 20 · Description and hashtags 15 · Compliance 15.
- **READY** when no High finding exists and the score is 80 or higher; otherwise **NEEDS FIX**.

## Rule IDs

Findings carry stable rule IDs so a review, a report, and the bundled linter agree:
`T-01` to `T-09` (title), `H-01` to `H-05` (hook), `D-01` to `D-06` (description and
hashtags), `G-01` to `G-06` (tags), `C-01` to `C-06` (disclosure and claims).

## What it never does

- No network calls, no accounts, no uploads, no publishing.
- No promise of views, income, or ranking. It flags those claims instead of writing them.
- No invented facts. Missing details stay as named placeholders.
- No edits to your source files; the only file written is the report or, for the batch
  command, the metadata JSON files you asked for.

## Limits

- This is a packaging check, not legal advice. For regulated products (health, finance,
  cosmetics, supplements), confirm the wording against the current rules before publishing.
- Keyword checks need a primary keyword. When none is given, the skill picks the phrase a
  viewer would type, marks it as an assumption, and says so.
- Platform limits and settings come from the December 2026 public guides and can change.
- The plugin cannot change account settings such as the synthetic content disclosure; it tells
  you where to switch it on.

## Optional command-line linter

The repository also includes a standard-library Python linter (`tools/shorts_seo_lint.py`)
that applies the same rule IDs and thresholds to metadata JSON files, with a unit test suite.
It is not part of the plugin bundle and the plugin never runs it. See the repository root
README for usage.

## Privacy and licence

- Privacy: [PRIVACY.md](PRIVACY.md)
- Changes: [CHANGELOG.md](CHANGELOG.md)
- Licence: MIT, © 2026 Sangseon Lee / Human API Lab
- Support: https://github.com/lsszz210/shorts-seo-studio/issues
