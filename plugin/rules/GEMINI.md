# Shorts SEO Studio — Gemini CLI and Antigravity context

This extension provides a packaging studio and pre-upload QA gate for YouTube Shorts,
Instagram Reels, and TikTok in Korean and English.

When the user asks to write or check short-form titles, a description, hashtags, or tags, or
says "쇼츠 제목", "쇼츠 SEO", "쇼츠 패키징", "업로드 전 점검", "audit my Shorts metadata", or
"make an upload pack for this script" — follow:

- `skills/shorts-pack/SKILL.md` — single video pack and report
- `skills/shorts-batch/SKILL.md` — a folder of scripts to metadata JSON files
- `skills/shorts-audit/SKILL.md` — lint existing metadata

Quick facts:

- Local files only. No network, no account, no upload.
- Verdict: READY when there is no High finding and the Packaging Score is 80 or higher;
  otherwise NEEDS FIX.
- High findings: banned guarantee claims, slow hook opener, description over the platform
  limit or empty, tags over 500 characters, missing affiliate or paid promotion disclosure,
  and a title promise the script does not deliver.
- Never promise views, income, or ranking. Never invent facts; use a placeholder and list it.
- Platform limits reflect the December 2026 public guides and can change.
- The Markdown references in `skills/shorts-pack/references/` hold the rule IDs and
  thresholds.
