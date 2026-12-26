# Hook rules for the first two seconds

The feed decides whether to keep showing a Short from how viewers react in the first second.
The hook is spoken in the first sentence and shown on screen in the first frame. The title is
separate: it carries the search phrase.

## What the first two seconds must do

1. Show the subject, the finished result, or the problem in the first frame. No logo, no intro
   card, no greeting.
2. Say the searched phrase in the first sentence, out loud and in the burned-in caption.
3. Promise the same thing the title promises (`C-06`).
4. Stay under about 10 spoken words so it fits two seconds (`H-03`).

## Rules

| Rule | Check | Severity |
| --- | --- | --- |
| `H-01` | A hook exists (first spoken sentence or first caption line). | Low |
| `H-02` | The hook does not open with a slow greeting or intro. | High |
| `H-03` | More than 10 words or tokens: Low. More than 14: Medium. | Low / Medium |
| `H-04` | The primary keyword appears in the first sentence. | Medium |
| `H-05` | No banned guarantee claim in the hook. | High |

## Slow openers to flag (`H-02`)

Korean: `안녕하세요`, `여러분`, `오늘은`, `오늘 알려드릴`, `이 영상에서는`, `구독`, `좋아요`,
`처음 오신 분`, `저를 소개합니다`.

English: `hello`, `hi guys`, `hey guys`, `welcome back`, `in this video`, `today I want to`,
`let me introduce`, `don't forget to subscribe`, `smash that like`.

An opener is slow when it appears in the first eight words or the first forty characters.

## Rewrites that usually work

- Start with the result: what the viewer sees at the end, or the finished dish, build, or fix.
- Start with the problem in the viewer's words: the exact search phrase or complaint.
- Start with a number the video proves: price, minutes, steps, size.
- Start with a wrong belief and break it in the next line.

## On-screen text

- Six words or fewer, the same language as the spoken hook.
- It should repeat the searched phrase or the outcome, not add a second promise.
- Put the same words in burned-in captions so viewers watching without sound get them.
