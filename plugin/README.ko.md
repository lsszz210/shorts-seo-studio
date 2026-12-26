# Shorts SEO Studio (쇼츠 SEO 스튜디오)

**쇼트폼 영상의 업로드 전 패키징 QA 도구.** 대본·캡션·주제 하나를 YouTube Shorts, Instagram
Reels, TikTok용 업로드 팩으로 바꿔 줍니다. 한국어·영어 제목 10안, 첫 2초 훅 점검, 설명,
해시태그 2~4개, 태그 5~8개, 고정댓글, 썸네일 문구를 만들고, 플랫폼 한도·금지 보장 표현·
제휴 고지·AI 생성 고지·유료 광고·음원 크레딧을 점검한 뒤 100점 만점 Packaging Score와
**READY** 또는 **NEEDS FIX** 판정을 냅니다.

마크다운 전용 Claude Code 플러그인 번들(Antigravity·Gemini CLI에서도 로드 가능)이며
스크립트·훅·MCP 서버·바이너리·텔레메트리가 없습니다. 모든 점검은 로컬 파일만 읽어 세션
안에서 끝나고, 아무것도 업로드·전송하지 않습니다.

## 설치

```text
claude plugin marketplace add lsszz210/shorts-seo-studio
claude plugin install shorts-seo-studio@human-api-lab
```

로컬 체크아웃을 설치 없이 이번 세션에만 로드하려면:

```text
claude --plugin-dir ./plugin
```

설치 후 새 세션에서 스킬을 슬래시 명령처럼 실행:

```text
/shorts-seo-studio:shorts-pack
/shorts-seo-studio:shorts-batch
/shorts-seo-studio:shorts-audit
```

"이 쇼츠 대본으로 제목·설명·해시태그 만들어서 점검해줘"처럼 자연어로 물어도 스킬 설명에
따라 자동으로 호출됩니다.

## 스킬·슬래시 명령어

| 실행 | 하는 일 |
| --- | --- |
| `/shorts-seo-studio:shorts-pack` | 대본·캡션·주제 1건 → 업로드 팩 전체와 `Shorts SEO Report.md`. |
| `/shorts-seo-studio:shorts-batch --dir scripts/` | 폴더 안 대본 전부 → 대본마다 업로드용 메타 JSON(`meta/`)과 요약 표. |
| `/shorts-seo-studio:shorts-audit --path meta/` | 기존 메타데이터(JSON 또는 라벨 텍스트) → 규칙 ID별 발견·점수·판정·바꿀 줄. |

`shorts-pack` 플래그: `--lang ko|en|both`, `--platform youtube|tiktok|reels`,
`--keyword "..."`, `--affiliate`, `--ai`, `--paid`, `--credit`, `--out <file>`.

읽기 전용 서브에이전트 `seo-reviewer`로 2차 검토도 가능합니다.

## 점검 항목

- **플랫폼 한도**(2026년 12월 공개 안내 기준): YouTube Shorts 제목 100자, 앞 40자 안에
  키워드, 설명 5,000자, 해시태그 60개 초과 시 전부 무시, 제목 옆 노출 해시태그 최대 3개,
  태그 합계 500자. TikTok·Reels 캡션 2,200자.
- **해시태그·태그**: 설명 끝에 구체 해시태그 2~4개, 제목에는 금지. 태그는 구체 5~8개와
  흔한 오타 1~2개.
- **첫 2초 훅**: 첫 프레임에 주제·결과, 느린 인사말 금지, 약 10단어 이내, 첫 문장에 키워드.
- **금지 표현**: 조회수·수익·순위 보장, `무조건`, `100% 효과`, `부작용 없음`,
  `guaranteed results`, `cures` 등 한·영 패턴.
- **고지**: 제휴 마커가 있으면 제휴 고지(쿠팡 파트너스면 정식 문구 전체), AI 생성 고지와
  업로드 시 합성 콘텐츠 설정 안내, 유료 광고·협찬 고지, 외부 영상·음원·이미지 크레딧.
- **정직한 패키징**: 제목·썸네일이 대본에 없는 결과를 약속하지 않는지.

**Packaging Score(100)**: 검색 적합 25 · 훅 25 · 명료·신뢰 20 · 설명·해시태그 15 · 고지 15.
High 발견이 없고 80점 이상이면 **READY**, 아니면 **NEEDS FIX**.

## 규칙 ID

`T-01`~`T-09`(제목), `H-01`~`H-05`(훅), `D-01`~`D-06`(설명·해시태그), `G-01`~`G-06`(태그),
`C-01`~`C-06`(고지·표현). 보고서와 함께 제공되는 CLI 린터가 같은 규칙을 씁니다.

## 하지 않는 일

- 네트워크 호출, 계정, 업로드, 게시 없음.
- 조회수·수익·순위 보장은 쓰지 않고 발견 시 표시만 함.
- 없는 사실은 지어내지 않고 대괄호 자리표시자로 남김.
- 원본 파일을 수정하지 않음. 쓰는 파일은 보고서와 요청한 메타 JSON뿐.

## 한계

- 법률 자문이 아닙니다. 건강·금융·화장품·건강기능식품은 게시 전 현행 규정 확인을 안내합니다.
- 키워드 의존 항목은 키워드가 없으면 `not scored`로 표시합니다.
- 플랫폼 한도·설정은 2026년 12월 공개 안내 기준이며 바뀔 수 있습니다.
- 계정 설정(합성 콘텐츠 고지 스위치)은 직접 바꿀 수 없고 안내만 합니다.

## 선택 CLI 린터

저장소 루트의 `tools/shorts_seo_lint.py`(표준 라이브러리 전용)가 같은 규칙 ID·임계값으로
메타데이터 JSON을 점검합니다. 플러그인 번들에는 포함되지 않으며 플러그인이 실행하지도
않습니다.

## 개인정보·라이선스

- 개인정보처리방침: [PRIVACY.md](PRIVACY.md)
- 변경 이력: [CHANGELOG.md](CHANGELOG.md)
- 라이선스: MIT, © 2026 Sangseon Lee / Human API Lab
- 문의: https://github.com/lsszz210/shorts-seo-studio/issues
