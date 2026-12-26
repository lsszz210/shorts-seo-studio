---
name: shorts-pack
description: Short-form packaging studio and pre-upload QA gate for YouTube Shorts, Instagram Reels, and TikTok in Korean and English. Turns a script, caption, or topic into ten title candidates, a two-second hook check, a description, two to four hashtags, five to eight tags, a pinned comment, and a thumbnail line, then checks platform limits, banned guarantee claims, affiliate disclosure, AI-generated content disclosure, paid promotion, and music credits. Writes a Shorts SEO Report.md with a Packaging Score and a READY or NEEDS FIX verdict. Use when asked to write or audit short-form titles, 캡션, 해시태그, 쇼츠 제목, 쇼츠 SEO, 쇼츠 대본 패키징, 업로드 전 점검, or before uploading a Short, Reel, or TikTok. Reads local files only and never calls the network.
argument-hint: "[--lang ko|en|both] [--platform youtube|tiktok|reels] [--keyword \"...\"] [--affiliate] [--ai] [--paid] [--credit] [--out <file>]"
allowed-tools: Read, Grep, Glob, LS
---

# Shorts SEO Studio

A packaging studio and pre-upload QA gate for short-form video. Given a script, caption, or
topic, produce a complete upload pack in Korean and English, check it against platform limits
and disclosure rules, write `Shorts SEO Report.md`, and return one verdict: **READY** or
**NEEDS FIX**.

## Hard rules

- **Local only.** Read local files only. Do not use network tools, open links, install anything,
  or claim a keyword volume. No account, no upload, no publishing.
- **No promises.** Never write or keep a claim that a video will get views, income, ranking, or
  sales. Flag such claims when they appear.
- **Truthful packaging only.** Titles, hooks, and thumbnails must match what the script delivers.
  If the script or product facts are missing, use a short bracketed placeholder such as
  `[제품명]` and list it under Open inputs. Never invent a number, price, or testimonial.
- **Name your assumptions.** When no primary keyword is given, choose the phrase a viewer would
  type and mark it as an assumption.
- **Read the rules first.** Before writing anything, read the reference files named in §2.
  If a reference file is missing or unreadable, say which one and do not return READY.
- **No raw personal data.** Do not add phone numbers, addresses, or customer details to any
  metadata field. Mask them if they appear in the source.

## 1. Parse arguments and collect the source

| Flag | Meaning | Default |
| --- | --- | --- |
| `--lang ko` | Korean pack only. | `both` |
| `--lang en` | English pack only. | `both` |
| `--lang both` | Korean and English title sets. | Default |
| `--platform youtube` | YouTube Shorts limits (title 100, description 5,000, hashtags 60 ignored over). | Default |
| `--platform tiktok` | TikTok caption and hashtag rules. | Off |
| `--platform reels` | Instagram Reels caption and hashtag rules. | Off |
| `--keyword "..."` | Primary search phrase. | Choose and mark as assumption |
| `--affiliate` | Force the affiliate disclosure check on. | Auto-detect from markers |
| `--ai` | Mark the video as AI-generated or AI-voiced. | Off |
| `--paid` | Mark the video as a paid promotion or sponsorship. | Off |
| `--credit` | A third-party clip, image, or music track needs a credit line. | Off |
| `--out <file>` | Report path. | `Shorts SEO Report.md` at project root |

The source is the script, caption, or topic the user pasted or named. If the user gave only a
topic with no detail, ask one short question for the facts that matter (what the video shows,
who it is for, any product or affiliate link). If the request names a file or folder, read it
with Read / Glob / LS. If a flag is malformed or unknown, stop, show the `argument-hint` line,
and ask again.

## 2. Load the rule references

Read these files next to this skill before writing:

- `references/platform-limits.md` — field limits and what each platform reads
- `references/title-formulas.md` — title shapes, keyword placement, anti-patterns
- `references/hook-rules.md` — first two seconds, slow openers, keyword in the first sentence
- `references/description-hashtag-rules.md` — description, hashtags, tags
- `references/disclosure-rules.md` — affiliate, AI, paid promotion, music credit, banned claims
- `references/claim-patterns.md` — literal patterns to search and flag
- `references/scoring.md` — Packaging Score weights and verdict thresholds
- `references/report-template.md` — required report layout

Read `platform-limits.md`, `claim-patterns.md`, and `scoring.md` on every run. Read the rest
only when the request touches that field, except `report-template.md`, which is always read.

## 3. Analyse the source

1. **Facts.** One line: what the video shows, who it is for, the outcome or answer.
2. **Primary keyword.** Use `--keyword` if given. Otherwise pick the short phrase a viewer would
   type (two to five words) and label it `가정 / assumption`.
3. **Hook.** Take the first spoken sentence (or the first caption line) as the hook. Note the
   first-second on-screen text if the script shows one.
4. **Risk flags.** Scan the source text for the patterns in `claim-patterns.md` using Grep when
   the source is a file. Mark affiliate, AI, paid, and credit flags from the text and flags.
   Affiliate markers include 쿠팡 파트너스, 제휴, 협찬, 쿠폰 코드, 할인 코드, affiliate,
   sponsored, commission, referral code, coupon code, paid promotion.

## 4. Check the hook (first two seconds)

Apply `hook-rules.md` and record:

- Hook present? If not, write one from the script's first fact.
- Does it open with a slow greeting or intro (`H-02`)?
- Word or token count over the limit (`H-03`)?
- Does the primary keyword appear in the first sentence (`H-04`)?
- Any banned guarantee claim in the hook (`H-05`)?
- On-screen text for the first second: give one line of six words or fewer.

## 5. Write the titles

Write **ten candidates** per language set: five Korean and five English for `both`. Use each
formula once, in this order:

1. How-to / search phrase first
2. Mistake / warning
3. Number or concrete result
4. Question people actually ask
5. Comparison or swap

Rules for every candidate:

- The primary keyword sits inside the first 40 characters (`T-02`) and the whole title stays at
  or under 100 characters (`T-01`). Aim for 40 to 70 characters on mobile.
- One idea per title. No hashtags in the title (`T-03`). No guarantee claim (`T-04`).
- No all-caps shouting (`T-05`), two emoji at most (`T-06`), no stacked punctuation (`T-08`),
  and no word repeated four or more times (`T-09`).
- The title is the search entry, not the hook. Do not copy the spoken first line into the title.

Show a small table: `# | title | chars | keyword pos | formula | reason to click | title score`.
Then mark the **top three** and pick one **recommended title** with a one-line reason. Copy
three runners-up into `altTitles`.

## 6. Write the description, hashtags, and tags

Follow `description-hashtag-rules.md`:

- **Description**: one or two plain sentences with the primary keyword in the first 100
  characters, the concrete facts a viewer needs, the credit line if `--credit`, and the
  disclosure lines required in §7. Add two to four specific hashtags at the end of the
  description. Stay under 5,000 characters (`D-01`) for YouTube.
- **Hashtags**: two to four specific tags, never in the title. No spaces inside a hashtag, no
  unrelated or generic tags, no more than 60 (`D-03`). Do not add `#Shorts` unless the user asks.
- **Tags** (YouTube metadata tags): five to eight specific tags that pin the sub-niche, plus one
  or two common misspellings of the topic. Total under 500 characters (`G-01`). No `#` prefix.
  Avoid generic words alone such as gaming, funny, viral, or shorts.

## 7. Compliance checks

Apply `disclosure-rules.md` and list each rule ID with PASS, FIX, or N/A:

| Rule | Check |
| --- | --- |
| `C-01` | Affiliate or product-link marker present: a disclosure phrase is in the description or `disclosure` field. |
| `C-02` | AI-generated or AI-voiced: an AI disclosure line or the platform's synthetic-content setting is noted. |
| `C-03` | Paid promotion or sponsorship: a paid-promotion disclosure line is present. |
| `C-04` | Third-party clip or music requires credit: a credit line with source and identifier is in the description or the disclosure field. |
| `C-05` | Banned guarantee or absolute claims from `claim-patterns.md` in any field. |
| `C-06` | Promise matches the script: the title and thumbnail do not promise something the script does not deliver. |

For an affiliate video, include the full Korean disclosure sentence when the marker is 쿠팡
파트너스, and state that the link is an affiliate link. For AI-generated content, add a short
line in the user's language and note that the platform's own AI-content setting must be set at
upload; this plugin cannot change account settings.

## 8. Score and verdict

Compute the **Packaging Score** with `scoring.md` out of 100:

- Search fit 25 · Hook 25 · Clarity and trust 20 · Description and hashtags 15 · Compliance 15.
- Skip a keyword-dependent item and state `not scored` when no keyword exists, then divide by
  the points that were possible.

Verdict:

- **NEEDS FIX** when any High finding exists (`T-01` empty or over 100, `T-04`, `H-02`, `H-05`,
  `D-01`, `D-03` over 60, `D-05`, `D-06`, `G-01`, `C-01`, `C-03`, `C-05`, `C-06`), or the
  score is below 80.
- **READY** when there is no High finding and the score is 80 or higher.

## 9. Write the report

Write `Shorts SEO Report.md` at the project root, or at `--out`. Use the layout in
`report-template.md`: verdict and score first, then recommended title and top three fixes,
the title table, hook notes, description, hashtags, tags, pinned comment, thumbnail line,
compliance table, open inputs, and rule coverage. Never overwrite a different existing report
without telling the user which path you replaced.

## 10. Reply

Reply with: the verdict, the score out of 100, the recommended title, the top three fixes,
and the report path. Keep the reply short. Do not print the whole report in chat. Do not claim
that any title will bring views or income. State that platform limits reflect the December
2026 public guides and can change.
