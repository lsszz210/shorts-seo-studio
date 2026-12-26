---
name: shorts-audit
description: Lint existing short-form video metadata (title, description, hashtags, tags, hook, disclosures) against platform limits and disclosure rules. Reports findings by rule ID with severity, a Packaging Score out of 100, and a READY or NEEDS FIX verdict, plus the exact lines to change. Use when asked to audit, check, or lint a Shorts, Reels, or TikTok upload pack, to 점검 쇼츠 메타데이터, to check affiliate or AI disclosure before upload, or when a video is underperforming and the metadata needs a review. Local files only, no network.
argument-hint: "[--path <file|dir>] [--platform youtube|tiktok|reels] [--keyword \"...\"] [--out <file>]"
allowed-tools: Read, Grep, Glob, LS
---

# Shorts Meta Audit

Check metadata that already exists. Do not rewrite the whole pack unless the user asks; return
findings, the score, the verdict, and the exact line to change.

## Hard rules

- **Local only.** Local files only. No network, no account, no upload.
- **Do not change the source file.** The only file written is the audit report at `--out` or
  `Shorts SEO Audit.md`.
- **Evidence only.** Every finding cites the rule ID, the field, and the exact offending text
  or position (character count, character index, hashtag count).
- **No promises.** Never tell the user that fixing the metadata will bring views or income.
- **Rule files first.** Read:
  - `../shorts-pack/references/platform-limits.md`
  - `../shorts-pack/references/claim-patterns.md`
  - `../shorts-pack/references/scoring.md`
  - `../shorts-pack/references/disclosure-rules.md`
  - `references/audit-steps.md` (this skill)

If a reference is missing or unreadable, say which one and do not return READY.

## 1. Find the metadata

- `--path <file>`: one JSON metadata file, or one text file that contains title, description,
  and tags in labelled lines.
- `--path <dir>`: every `.json` metadata file under the folder (sorted by name); skip hidden
  files and folders, files over 256 KiB, and record skips.
- A JSON file follows the schema in the batch skill's `references/meta-schema.md`.
- A text file: look for labels `title:`, `description:`, `tags:`, `hashtags:`, `hook:`,
  `pinned comment:`, `제목:`, `설명:`, `태그:`, `해시태그:`, `훅:`. If no label exists, treat
  the first line as the title and the rest as the description.
- If nothing usable is found, stop and say what is missing rather than guessing.

## 2. Run the checks

Apply every rule in `references/audit-steps.md` in this order: title, hook, description,
hashtags, tags, disclosures and claims. Mark each rule PASS, FIX (with severity), or N/A.

## 3. Score and verdict

- Compute the Packaging Score from `scoring.md`. Items that depend on a keyword that is not
  provided are `not scored`; state that and divide by the possible points.
- **READY**: no High finding and score 80 or higher. Otherwise **NEEDS FIX**.

## 4. Write the audit report

Use this layout:

```markdown
# Shorts SEO Audit — <file name>

Verdict: **READY** or **NEEDS FIX**
Packaging Score: **<score> / 100**
Platform: <platform> · Primary keyword: <keyword or "not provided">

## Findings

| Rule | Severity | Field | Evidence | Fix |
| --- | --- | --- | --- | --- |

## Score breakdown

| Part | Earned | Possible |
| --- | --- | --- |

## Not scored

- ...
```

For a directory, write one section per file in the same report and add a summary table at the
top: `file | score | verdict | high findings`.

## 5. Reply

Reply with the verdict, the score, the count of High, Medium, and Low findings, the top three
fixes, and the report path. Keep the reply short and do not paste the whole report.
