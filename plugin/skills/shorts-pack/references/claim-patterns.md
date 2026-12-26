# Claim and marker patterns

Literal patterns used by the `C-01` to `C-06` checks and by the bundled linter. Use Grep with
these patterns over the source text or metadata file when a file is available. Treat a hit as
a candidate and read the sentence before calling it a violation.

## Banned guarantee and absolute claims (`C-05`, High)

Korean:

- `조회수\s*(보장|폭발|대박|터짐)`
- `(수익|월\s*\d+\s*만?\s*원|돈)\s*(보장|번다|벌어)`
- `무조건\s*(성공|대박|오르|터|팔|효과|좋아|가능)`
- `100\s*%\s*(효과|보장|성공|회복|완치|안전)`
- `(완치|치료|치유|부작용\s*없|재발\s*없)`
- `(원금|수익률?)\s*(보장|안전)`
- `평생\s*(무료|보장)`
- `절대\s*(실패|후회)\s*없`
- `(먹기만|바르기만|쓰기만)\s*하면`
- `(1위|최고)\s*(보장|확정)`

English (case-insensitive):

- `guarantee(d)?\s+(results?|views?|income|growth|weight\s*loss|cure|sales)`
- `100\s*%\s*(guaranteed|effective|cure|safe)`
- `\bcures?\b`, `no\s+side\s+effects`, `risk[-\s]?free`, `get\s+rich\s+quick`
- `overnight\s+(success|wealth|results)`
- `never\s+fails?`
- `(lose|burn)\s+\d+\s*(kg|lbs|pounds)\s+in\s+\d+\s+(days|weeks)`
- `(earn|make)\s+\$\d[\d,]*\s*(a|per)\s*(day|week|month)`
- `passive\s+income\s+guaranteed`

## Affiliate markers (`C-01`)

- `쿠팡\s*파트너스`
- `제휴\s*(링크|마케팅|수수료|파트너)`
- `어필리에이트`
- `수수료를?\s*(받|제공)`
- `(쿠폰|할인)\s*코드`
- `내돈내산`, `협찬`, `대가를?\s*받`
- `affiliate`, `commission`, `referral\s+code`, `coupon\s+code`, `partner\s+link`
- `sponsored`, `paid\s+promotion`, `#ad\b`, `#sponsored`

## Recognised disclosure phrases

Korean:

- `쿠팡\s*파트너스\s*활동의?\s*일환`
- `일정액의?\s*수수료를?\s*제공\s*받`
- `수수료를?\s*받을\s*수\s*있`
- `경제적\s*이해관계`
- `대가를?\s*받(아|고)`
- `협찬(을)?\s*받`
- `유료\s*(광고|프로모션)`
- `광고\s*포함`
- `제휴\s*링크가?\s*포함`

English:

- `affiliate\s+link`
- `may\s+earn\s+(a\s+)?commission`
- `paid\s+(partnership|promotion|sponsorship)`
- `sponsored\s+by`
- `thanks\s+to\s+.+\s+for\s+sponsoring`
- `#ad\b`, `#sponsored\b`
- `contains\s+affiliate`

## AI-generated content markers (`C-02`)

- `AI\s*로?\s*(생성|제작|보이스|음성|이미지|합성)`
- `인공지능`
- `AI[-\s]generated`, `synthetic\s+(media|voice|content)`, `AI\s+voice`, `AI\s+avatar`

## Paid promotion markers (`C-03`)

- `유료\s*(광고|프로모션)`, `협찬`, `광고\s*포함`, `브랜드\s*제공`
- `paid\s+promotion`, `sponsored\s+by`, `sponsorship`, `gifted\s+by`, `#ad\b`

## Credit markers (`C-04`)

- `출처`, `원본`, `ⓒ`, `©`, `Music:`, `Photo:`, `Credit:`, `Source:`, `video\s+ID`

## Slow hook openers (`H-02`, High)

Korean: `안녕하세요`, `여러분`, `오늘은`, `오늘\s*알려드릴`, `이\s*영상에서는`, `구독`,
`좋아요`, `처음\s*오신\s*분`.

English: `^hello`, `\bhi\s+guys\b`, `\bhey\s+guys\b`, `welcome\s+back`, `in\s+this\s+video`,
`today\s+i\s+want\s+to`, `let\s+me\s+introduce`, `don'?t\s+forget\s+to\s+subscribe`.

## Generic tag words (`G-06`)

`gaming`, `game`, `funny`, `viral`, `shorts`, `short`, `youtube`, `youtube shorts`, `trending`,
`fyp`, `foryou`, `추천`, `쇼츠`, `숏츠`, `유튜브`, `인기`, `재밌는`, `웃긴`.
