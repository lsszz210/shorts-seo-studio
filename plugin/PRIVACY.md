# Privacy Policy — Shorts SEO Studio

Last updated: 2026-12-26

Shorts SEO Studio is a local, Markdown-only plugin for Claude Code (also loadable in
Antigravity and Gemini CLI). It is published by Human API Lab (Sangseon Lee).

## What the plugin reads

- The script, caption, topic, or metadata file you name in your request.
- Local files the skill instructions tell the assistant to open with its Read, Grep, Glob, or
  LS tools inside your session, such as the rule reference files bundled with the plugin.

## What the plugin writes

- The report file you ask for, by default `Shorts SEO Report.md` or `Shorts SEO Audit.md` in
  your project root, or the path given with `--out`.
- For the batch command, one metadata JSON file per script under the output folder you ask
  for, by default `meta/`.

## What the plugin does not do

- It has no server, no network calls, no telemetry, no analytics, and no accounts.
- It does not upload, publish, or send your text anywhere.
- It does not read account credentials, cookies, messages, or files outside the scope you
  name.
- It does not collect or store personal data. There is no database and nothing is retained
  after the session.

## Data you should keep out of metadata

Do not put phone numbers, addresses, customer details, or other personal data into video
metadata or report files. If the source text contains such details, the skill instructs the
assistant to mask them and to keep them out of every metadata field.

## Platforms

Shorts SEO Studio does not connect to YouTube, TikTok, or Instagram. It only writes local
text files. Publishing and account settings, including the platform's synthetic or altered
content disclosure, are done by you in the platform's own tools.

## Your control

You can delete any report or metadata file the plugin wrote at any time. Nothing else is
stored.

## Contact

Questions or requests: https://github.com/lsszz210/shorts-seo-studio/issues
