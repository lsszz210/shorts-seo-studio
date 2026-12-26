# Disclosure and compliance rules

These checks cover what the markup must say. They do not replace a legal review, and the
plugin cannot change account settings on any platform. When a check needs an in-app setting,
say so and let the user change it.

## Rule table

| Rule | When it applies | Required in the metadata | Severity |
| --- | --- | --- | --- |
| `C-01` | An affiliate, partner, or product-link marker appears in the title, description, tags, or script. | One of the affiliate disclosure phrases below, in the description or the disclosure field. | High |
| `C-02` | The video is AI-generated or uses an AI voice or avatar (`--ai` or a voice/tool marker). | An AI disclosure line in the description, and a note that the platform's synthetic or altered content setting must be switched on at upload. | Medium |
| `C-03` | The video is a paid promotion, sponsorship, or gifted product (`--paid` or a sponsorship marker). | A paid-promotion disclosure phrase in the description. | High |
| `C-04` | A third-party clip, image, or music track needs a credit (`--credit`). | A credit line with the source name, the original title or track, and an identifier such as a video ID where the source asks for it. | Medium |
| `C-05` | A banned guarantee or absolute claim appears in any field. | Remove or soften the claim. | High |
| `C-06` | The title, hook, or thumbnail promises something the script does not deliver. | Rewrite the promise or add the missing part to the video. | High (needs judgement) |

## Affiliate markers (`C-01`)

Korean: `쿠팡 파트너스`, `제휴`, `어필리에이트`, `수수료`, `링크 포함`, `쿠폰 코드`, `할인 코드`,
`내돈내산`, `협찬`, `대가`, `파트너 링크`, `구매 링크`.

English: `affiliate`, `commission`, `referral code`, `coupon code`, `discount code`,
`partner link`, `paid link`, `sponsored`, `#ad`, `#sponsored`, `paid promotion`.

## Required disclosure phrases

### Affiliate — Korean

For a 쿠팡 파트너스 product video, use this sentence in full, at the top of the description:

> 이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.

For other affiliate links, a plain line is enough: `이 영상에는 제휴 링크가 포함되어 있으며,
이를 통해 구매하시면 일정 수수료를 받을 수 있습니다.`

### Affiliate — English

- `This video contains affiliate links. If you buy through them I may earn a commission at no
  extra cost to you.`
- `#ad` or `#sponsored` counts as a short disclosure only when it opens the description in
  addition to the sentence above.

### AI-generated content (`C-02`)

- Korean: `이 영상은 AI로 제작된 보이스/이미지가 포함되어 있습니다.`
- English: `This video includes AI-generated voice or imagery.`
- Also tell the user to open the YouTube Studio content setting for altered or synthetic content
  and switch it on, because the setting lives in the account and not in these files.

### Paid promotion (`C-03`)

- Korean: `이 영상은 [브랜드]의 유료 광고/협찬을 포함하고 있습니다.`
- English: `This video is a paid promotion for [brand].` or `Thanks to [brand] for sponsoring
  this video.`

### Credits (`C-04`)

- Name the source, the original title or track, and the identifier the source asks for. For a
  clip from another video, add the channel name, the original title, and the video ID.
- Music: `Music: [artist] — [track] ([licence])`.
- Images: `Photo: [photographer] via [source]`.

## Banned claims (`C-05`)

See `claim-patterns.md` for the literal patterns. In short:

- View, subscriber, ranking, or income promises: `조회수 보장`, `수익 보장`, `1위 보장`,
  `guaranteed views`, `guaranteed income`, `get rich quick`.
- Absolute outcomes: `무조건`, `100% 효과`, `부작용 없음`, `완치`, `평생 무료`,
  `no side effects`, `cures`, `risk-free`.
- Medical, cosmetic, or financial claims that need evidence or approval.
- Do not replace a banned claim with a softer promise that still cannot be proven. Describe what
  the video actually shows instead.

## Honest packaging (`C-06`)

- The title, first frame, and thumbnail must promise only what the script delivers.
- If the script does not show the result the title implies, fix the title rather than adding a
  claim to the description.
- Do not write "조회수 터지는 법" or similar framing as a guarantee. Say what the video teaches.

## Limits of this check

- This is a packaging check, not legal advice. For regulated products (health, finance,
  cosmetics, food supplements) tell the user to confirm the wording against the current rules
  before publishing.
- Platform limits and settings reflect public guides as of December 2026.
