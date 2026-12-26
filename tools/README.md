# Shorts SEO Studio — metadata linter (optional CLI)

A standard-library Python linter that applies the same rule IDs, limits, and Packaging Score
weights as the `shorts-seo-studio` Claude Code plugin. It is **not** part of the plugin bundle
and the plugin never runs it. Use it when you want a deterministic check of metadata JSON
files, for example at the end of an upload pipeline.

## Requirements

- Python 3.10 or newer. No third-party packages, no network access, no accounts.

## Usage

```bash
python3 tools/shorts_seo_lint.py tools/examples/air-fryer-chips.json
python3 tools/shorts_seo_lint.py meta/ --format markdown --out audit.md
python3 tools/shorts_seo_lint.py meta/ --format json
python3 tools/shorts_seo_lint.py meta/ --strict
```

| Flag | Meaning |
| --- | --- |
| `paths` | One or more `.json` metadata files, or a folder of them (sorted, non-recursive into hidden folders). |
| `--format text\|json\|markdown` | Output format. Default: `text`. |
| `--strict` | Also block READY on Medium findings and require a score of 90 or higher. |
| `--out <file>` | Write the report to a file instead of stdout. |

Exit codes: `0` all READY, `1` at least one NEEDS FIX, `2` usage, path, or JSON error.

## Metadata JSON

See `plugin/skills/shorts-batch/references/meta-schema.md`. The linter reads these keys:
`slug`, `platform` (`youtube`, `tiktok`, `reels`), `language` (`ko`, `en`), `primaryKeyword`,
`title`, `altTitles`, `hook`, `onScreenText`, `description`, `hashtags`, `tags`,
`pinnedComment`, `thumbnailText`, `affiliate`, `aiGenerated`, `paidPromotion`,
`creditRequired`, `disclosure`.

An example READY file is `tools/examples/air-fryer-chips.json`; an example that should be
NEEDS FIX is `tools/examples/coupang-desk-lamp-ko.json`.

## Rule IDs

`T-01`–`T-09` title · `H-01`–`H-05` hook · `D-01`–`D-06` description and hashtags ·
`G-01`–`G-06` tags · `C-01`–`C-05` disclosure and claims. `C-06` (promise matches the script)
needs judgement and is not computed by the linter.

## Tests

```bash
cd tools
python3 -m unittest discover -s tests -t .
```

The suite covers every rule, the score and verdict logic, the CLI exit codes and error paths,
and the consistency between the plugin references and the code (rule IDs, limits, read-only
tool list, versions, no code inside the plugin bundle).

## Safety guards

- Reads only the paths you pass; skips hidden folders, non-JSON files, and files over 256 KiB.
- Never follows a symlink out of the folder you pass.
- Writes only when `--out` is given.
- No network, no subprocess, no eval, no dynamic imports.
