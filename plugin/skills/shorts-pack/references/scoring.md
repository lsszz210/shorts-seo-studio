# Packaging Score and verdict

The score is out of 100 and has five parts. Each item is earned or zero. When an item depends
on a primary keyword that does not exist, the item is **not scored**: drop its points from the
possible total and divide earned by possible.

Packaging Score = round(100 × earned points ÷ possible points).

## 1. Search fit — 25 points

| Item | Points | Rule |
| --- | --- | --- |
| Title has the keyword inside the first 40 characters | 10 (5 if the keyword is later, 0 if absent) | `T-02` |
| Title is 100 characters or fewer | 5 (2 if 101 or more, 0 if empty; 40 to 70 is the comfortable mobile range) | `T-01` |
| No hashtag in the title | 5 | `T-03` |
| At least three specific (non-generic) tags | 5 | `G-06` |

## 2. Hook — 25 points

| Item | Points | Rule |
| --- | --- | --- |
| A hook exists | 5 | `H-01` |
| Hook does not open with a slow greeting or intro | 5 | `H-02` |
| Hook is 10 words or fewer (up to 14 gives 2) | 5 | `H-03` |
| Primary keyword appears in the hook | 5 | `H-04` |
| No banned guarantee claim in the hook | 5 | `H-05` |

## 3. Clarity and trust — 20 points

| Item | Points | Rule |
| --- | --- | --- |
| No banned guarantee claim in any field | 10 | `C-05` |
| No stacked punctuation or all-caps shouting in the title | 5 | `T-08`, `T-05` |
| Two emoji or fewer in the title | 5 | `T-06` |

## 4. Description and hashtags — 15 points

| Item | Points | Rule |
| --- | --- | --- |
| Description exists and is within the platform limit | 5 | `D-01`, `D-06` |
| Primary keyword in the first 100 characters of the description | 5 | `D-02` |
| Two to four hashtags in the description | 5 | `D-03` |

## 5. Compliance — 15 points

| Item | Points | Rule |
| --- | --- | --- |
| Affiliate disclosure present when needed | 6 | `C-01` |
| AI disclosure present when needed | 3 | `C-02` |
| Paid promotion disclosure present when needed | 3 | `C-03` |
| Credit line present when needed | 3 | `C-04` |

When a disclosure is not needed, its points count as earned.

## Verdict

- **NEEDS FIX** when any High finding exists or the score is below 80.
- **READY** when there is no High finding and the score is 80 or higher.

High findings: `T-01` (title empty or over 100), `T-04` (banned claim in title), `H-02`
(slow opener), `H-05` (banned claim in hook), `D-01` (description over limit), `D-03` (over 60
hashtags), `D-05` (banned claim in description), `D-06` (empty description), `G-01` (tags over
500 characters), `C-01` (missing affiliate disclosure), `C-03` (missing paid promotion
disclosure), `C-05` (banned claim), `C-06` (promise does not match the script).

## Severity summary

| Severity | Meaning |
| --- | --- |
| High | Must fix before upload. Blocks READY. |
| Medium | Should fix; lowers the score. |
| Low | Nice to fix; note only. |

## Worked example

A Korean cooking Short with keyword `에어프라이어 감자칩`:

- Title `에어프라이어 감자칩 바삭하게 하는 법` (20 characters) → keyword at 0, length in range,
  no hashtag: Search fit 10 + 5 + 5 = 20, plus 5 for specific tags = 25 of 25.
- Hook `물에 담그지 않으면 바삭해지지 않아요` → 6 tokens, no slow opener, no claim: 10 of 10
  scored for the items that do not need a keyword (the keyword item is skipped or, with the
  keyword in the hook, earns its 5 points).
- Clarity: no claim, clean punctuation, no emoji: 20 of 20.
- Description `에어프라이어 감자칩을 바삭하게 만드는 법... #에어프라이어 #감자칩` → keyword in
  first 100 characters, two hashtags: 15 of 15.
- Tags `에어프라이어 감자칩, 감자칩 바삭하게, 에어프라이어 요리, 간단 간식, 감자 요리` → three
  or more specific: 5 of 5.
- Compliance: no affiliate, AI, paid, or credit item needed: 15 of 15.

Total 100 of 100, no High finding → **READY**.
