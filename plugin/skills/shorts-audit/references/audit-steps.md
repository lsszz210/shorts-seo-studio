# Audit steps and rule list

Checks run in this order. Each check returns PASS, FIX with a severity, or N/A when the field
does not exist.

## 1. Title checks

| Rule | Check | Severity |
| --- | --- | --- |
| `T-01` | Title empty: High. Over 100 characters: High. 71 to 100 characters: Low. | varied |
| `T-02` | Primary keyword given and absent from the title: Medium. Present but starts after index 40: Medium. | Medium |
| `T-03` | A hashtag (`#word`) appears in the title. | Medium |
| `T-04` | A banned guarantee claim from `claim-patterns.md` appears in the title. | High |
| `T-05` | More than one all-caps word of four or more letters. | Low |
| `T-06` | More than two emoji in the title. | Low |
| `T-07` | The title contains a line break. | Medium |
| `T-08` | Stacked punctuation (`!!`, `??`) or four or more dots or tildes. | Low |
| `T-09` | The same word of two or more characters appears four or more times. | Medium |

## 2. Hook checks

| Rule | Check | Severity |
| --- | --- | --- |
| `H-01` | No hook field or first sentence. | Low |
| `H-02` | Hook opens with a slow greeting or intro from `claim-patterns.md`. | High |
| `H-03` | Hook over 14 words or tokens: Medium. Over 10: Low. | varied |
| `H-04` | Primary keyword given and absent from the hook. | Medium |
| `H-05` | A banned guarantee claim appears in the hook. | High |

## 3. Description checks

| Rule | Check | Severity |
| --- | --- | --- |
| `D-01` | Description over 5,000 characters on YouTube (2,200 on TikTok or Reels). | High |
| `D-02` | Primary keyword given and absent from the first 100 characters. | Medium |
| `D-03` | Hashtags in the description: 0 or 1: Low. 2 to 4: PASS. 5 to 8: Low. 9 to 60: Medium. Over 60: High. | varied |
| `D-04` | Duplicate hashtag, hashtag with a space, or a double `##`. | Low |
| `D-05` | A banned guarantee claim appears in the description. | High |
| `D-06` | Description empty. | High |

## 4. Tag checks

| Rule | Check | Severity |
| --- | --- | --- |
| `G-01` | Joined tag length over 500 characters. | High |
| `G-02` | Fewer than 3 tags: Low. 3 to 12: PASS. 13 to 20: Low. Over 20: Medium. | varied |
| `G-03` | A tag starts with `#`. | Medium |
| `G-04` | Empty tag, leading or trailing space, or an empty slot. | Low |
| `G-05` | Duplicate tag. | Low |
| `G-06` | Half or more tags are generic words: Low. All generic: Medium. | varied |

## 5. Disclosure and claim checks

| Rule | Check | Severity |
| --- | --- | --- |
| `C-01` | Affiliate marker present and no disclosure phrase in description or disclosure field. A disclosure only in the pinned comment: Low. | High |
| `C-02` | AI-generated flag set and no AI disclosure phrase or disclosure field. | Medium |
| `C-03` | Paid promotion flag set and no paid promotion disclosure phrase. | High |
| `C-04` | Credit required and no credit line. | Medium |
| `C-05` | Any banned guarantee claim in any field. | High |
| `C-06` | Title or thumbnail promise cannot be checked from text alone: mark N/A and say it needs a human look. | N/A |

## Counting order and dedup

- If two rules match the same text (for example `T-04` and `C-05` on the title), report the
  field-level rule (`T-04`) and the general rule (`C-05`) once, not twice in the same field.
- A hashtag count over 60 triggers `D-03` High only; do not also add a Medium for the same
  count.
- `C-05` covers claims outside the title and hook. Title claims use `T-04`, hook claims use
  `H-05`, description claims use `D-05`; each also adds one `C-05` entry for the same claim.
