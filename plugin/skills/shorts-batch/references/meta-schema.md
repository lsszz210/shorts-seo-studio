# Metadata JSON schema (one file per Short)

File name: `<slug>.json` in the out-dir. Keys are exact. Strings only unless marked as a list
or boolean. Optional keys may be omitted rather than set to null.

```json
{
  "slug": "air-fryer-chips",
  "language": "ko",
  "platform": "youtube",
  "primaryKeyword": "에어프라이어 감자칩",
  "keywordAssumed": false,
  "title": "에어프라이어 감자칩 바삭하게 하는 법",
  "altTitles": ["...", "..."],
  "hook": "물에 담그지 않으면 절대 바삭해지지 않아요",
  "onScreenText": "감자칩 바삭하게",
  "description": "에어프라이어 감자칩을 바삭하게 만드는 법... #에어프라이어 #감자칩",
  "hashtags": ["#에어프라이어", "#감자칩"],
  "tags": ["에어프라이어 감자칩", "감자칩 바삭하게", "에어프라이어 요리"],
  "pinnedComment": "집에 있는 감자로 해보세요. 몇 분으로 하셨나요?",
  "thumbnailText": "바삭하게 하는 법",
  "affiliate": false,
  "aiGenerated": false,
  "paidPromotion": false,
  "creditRequired": false,
  "disclosure": "",
  "findings": [
    { "rule": "T-01", "severity": "low", "field": "title", "message": "..." }
  ],
  "score": 96,
  "verdict": "READY"
}
```

## Field notes

| Key | Type | Meaning |
| --- | --- | --- |
| `slug` | string | Lower-case file name without extension. |
| `language` | string | `ko` or `en`. |
| `platform` | string | `youtube`, `tiktok`, or `reels`. |
| `primaryKeyword` | string | The searched phrase. |
| `keywordAssumed` | boolean | True when the keyword was chosen, not given. |
| `title` | string | Recommended title, single line. |
| `altTitles` | list | Two or three runners-up. |
| `hook` | string | First spoken sentence. |
| `onScreenText` | string | First-second text overlay, six words or fewer. |
| `description` | string | Full description with hashtags at the end. |
| `hashtags` | list | Two to four tags, each starting with `#`. |
| `tags` | list | Five to eight metadata tags, no `#`. |
| `pinnedComment` | string | One short call to action. |
| `thumbnailText` | string | Cover line, six words or fewer. |
| `affiliate` | boolean | Affiliate or partner link marker present. |
| `aiGenerated` | boolean | AI-generated voice, imagery, or script. |
| `paidPromotion` | boolean | Sponsorship or gifted product. |
| `creditRequired` | boolean | Third-party clip, image, or music needs credit. |
| `disclosure` | string | Disclosure text, or empty string. |
| `findings` | list | Each finding has `rule`, `severity`, `field`, `message`. Severity is `high`, `medium`, or `low`. |
| `score` | number | 0 to 100. |
| `verdict` | string | `READY` or `NEEDS FIX`. |

## Rules for the file

- Valid UTF-8 JSON, no comments, no trailing comma.
- A list field is a JSON array of strings, never a comma string.
- `verdict` is `NEEDS FIX` if any finding has severity `high` or `score` is below 80.
- Do not add extra keys other than those in the schema.
- Do not put phone numbers, addresses, or customer details in any field.
