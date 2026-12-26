---
name: shorts-batch
description: Batch short-form packaging for a folder of scripts. Reads every script file in a folder, writes one upload-ready metadata JSON per script (title, altTitles, hook, onScreenText, description, hashtags, tags, pinnedComment, thumbnailText, disclosures, score, verdict), and returns a summary table. Use when asked to package a folder of Shorts or Reels scripts, 대본 폴더 일괄 메타 생성, 쇼츠 메타 일괄, batch SEO, or to prepare metadata JSON for an upload pipeline. Local files only, no network.
argument-hint: "[--dir <folder>] [--out-dir <folder>] [--lang ko|en|both] [--platform youtube|tiktok|reels] [--force]"
allowed-tools: Read, Grep, Glob, LS
---

# Shorts Batch

Turn a folder of short-form scripts into upload-ready metadata files that an upload pipeline
can read directly. Every file is scored with the same rules as Shorts SEO Studio so the
summary table and the verdicts agree.

## Hard rules

- **Local only.** Read local files only. No network, no account, no upload.
- **Do not overwrite silently.** If a target metadata file already exists and `--force` is not
  set, skip it, keep the old file, and list it as skipped.
- **One JSON per script.** Write to `<out-dir>/<slug>.json`. Default out-dir is `meta/` under
  the project root; never write outside the project or into the source folder unless asked.
- **No promises.** Same rules as Shorts SEO Studio: no view, income, or ranking promises, and
  no invented facts. Use `[placeholder]` and add it to Open inputs.
- **Rule files first.** Read the shared references before writing:
  - `../shorts-pack/references/platform-limits.md`
  - `../shorts-pack/references/title-formulas.md`
  - `../shorts-pack/references/hook-rules.md`
  - `../shorts-pack/references/description-hashtag-rules.md`
  - `../shorts-pack/references/disclosure-rules.md`
  - `../shorts-pack/references/claim-patterns.md`
  - `../shorts-pack/references/scoring.md`
  - `references/meta-schema.md` (this skill)

If a reference is missing or unreadable, stop and say which one. Do not guess the rules.

## 1. Parse arguments

| Flag | Meaning | Default |
| --- | --- | --- |
| `--dir <folder>` | Folder of scripts. | Ask or use `scripts/` if it exists |
| `--out-dir <folder>` | Where metadata JSON files go. | `meta/` |
| `--lang ko` / `en` / `both` | Title language. | `both` |
| `--platform youtube` / `tiktok` / `reels` | Limit set. | `youtube` |
| `--force` | Overwrite an existing metadata file. | Off |

## 2. Collect the script files

1. List the folder with Glob and LS. Take `.md`, `.txt`, and `.markdown` files, sorted by name.
2. Skip hidden files, `meta/`, `node_modules/`, and files over 256 KiB; record each skip and
   why in the summary.
3. Cap one run at 100 scripts. Above that, process the first 100 and list the rest as not
   processed.
4. Never follow a symlink out of the folder.
5. For each script, read the whole file with Read. If the file is empty or has no usable text,
   skip it and record `empty`.

## 3. Extract fields for each script

From the script text, take:

- **slug**: the file name without extension, lower-cased, spaces to hyphens.
- **language**: Hangul ratio over 20 percent → `ko`, otherwise `en`.
- **primaryKeyword**: use a `keyword:` line if the script has one; otherwise choose the short
  phrase a viewer would type and mark `keywordAssumed: true`.
- **hook**: the first spoken sentence or the first line after a `hook:` label.
- **onScreenText**: a `on-screen:` line if present; otherwise write six words or fewer that
  match the hook.
- **flags**: affiliate, AI, paid, credit. Detect with the markers in `claim-patterns.md` and
  from `tags:` lines such as `affiliate`, `ai`, `paid`, `credit` if the script has them.

## 4. Build the metadata

Follow the same steps as Shorts SEO Studio for each script, but write a compact result:

1. Three title candidates and one recommended title (use the first three formulas).
2. Description (one or two sentences, keyword first, hashtags at the end, disclosure lines).
3. Two to four hashtags, five to eight tags, one pinned comment, one thumbnail line.
4. Run the rule checks: `T-01` to `T-09`, `H-01` to `H-05`, `D-01` to `D-06`, `G-01` to
   `G-06`, `C-01` to `C-05`.
5. Score with `scoring.md` and set the verdict.

Write the JSON object described in `references/meta-schema.md`. Keep the keys exact. Do not
add a trailing comma. Put the disclosure text in `disclosure` when one is required.

## 5. Verify before replying

- Re-read one written file per folder to confirm it parses as JSON and the keys match the
  schema.
- Confirm no target file was overwritten without `--force`.
- Confirm the summary verdicts match the JSON verdicts.
- If a file could not be written, record it and do not report the batch as complete.

## 6. Reply

Reply with a summary table, one row per script:

`file | slug | recommended title | score | verdict | top fix`

Then list skipped files with the reason, and the out-dir path. Do not paste the full JSON
files into chat.
