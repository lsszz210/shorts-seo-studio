# Shorts SEO Report layout

Write the report as Markdown with this order. Keep every heading, even when a section is empty.

```markdown
# Shorts SEO Report — <short title>

Verdict: **READY** or **NEEDS FIX**
Packaging Score: **<score> / 100**
Platform: <youtube | tiktok | reels> · Language: <ko | en | both>
Primary keyword: <keyword> (<given | assumption>)

## Recommended title

`<title>` — <characters> chars, keyword at position <n>

Three runners-up:
1. `<title>`
2. `<title>`
3. `<title>`

## Top 3 fixes

1. [<rule id> · <severity>] <what to change>
2. ...
3. ...

## Title candidates

| # | Formula | Title | Chars | Keyword pos | Reason to click | Score |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | How-to | ... | 22 | 0 | ... | 10 |
| ... |

## Hook check

- Hook: `<first spoken sentence>`
- On-screen text: `<six words or fewer>`
- `H-01` ... `H-05` results

## Description

```
<description text with hashtags>
```

## Hashtags and tags

- Hashtags: `#a` `#b`
- Tags: `a`, `b`, `c`, `d`, `e` (total <n> characters)

## Pinned comment

<one line>

## Thumbnail / cover line

<six words or fewer>

## Compliance

| Rule | Result | Note |
| --- | --- | --- |
| `C-01` | PASS / FIX / N/A | ... |
| `C-02` | ... | ... |
| `C-03` | ... | ... |
| `C-04` | ... | ... |
| `C-05` | ... | ... |
| `C-06` | ... | ... |

## All findings

| Rule | Severity | Field | Message | Fix |
| --- | --- | --- | --- | --- |
| ... | High / Medium / Low | title | ... | ... |

## Open inputs

- ...(assumptions, placeholders, or facts the user must confirm)

## Rule coverage

- References read: platform-limits, title-formulas, hook-rules, description-hashtag-rules,
  disclosure-rules, claim-patterns, scoring, report-template
- Platform limits reflect December 2026 public guides and can change.
- No promise of views, income, or ranking is made or implied.
```
