# Shorts SEO Studio — 시장조사·선정 근거 (2026-12-26)

## 1. 오늘의 후보 비교

| 후보 | 수요 근거 | 경쟁(실측) | 공백/차별점 | 판정 |
| --- | --- | --- | --- | --- |
| **Shorts SEO Studio** (YouTube Shorts·Reels·TikTok 제목·설명·해시태그·첫 2초 훅·고지 점검) | 쇼츠·릴스·틱톡 쇼트폼 제작자 전 세계 다수. Claude 디렉터리 인기 상위에 vidIQ·Metricool 등 마케팅/영상 도구가 이미 진입. Reddit r/NewTubers 반복 불만: "vidIQ 태그 30개 넣어도 200뷰 고정", "제목에 해시태그 넣으면 오히려 성과 하락" | · `vid-io/vidiq-mcp` ★22 — 공식 vidIQ 플러그인(18개 스킬, YouTube SEO·Shorts Inspiration·Idea to Short). 단, vidIQ 계정+크레딧 필요, 실시간 데이터 중심, 영어/미국 중심. · `coreyhaines31/marketingskills` ★68,502 — 범용 마케팅 스킬(seo-audit·social·video·ai-seo) 있으나 쇼츠 메타데이터 전용 점검·한국 고지 규칙 없음. · `youtube-growth-skill`(npm, 주 52회 다운로드) — 롱폼+쇼츠 업로드 팩과 기본 메타 린트(제목 100자 등) 있으나 영어 중심, 한국 고지·제휴·저작권·AI 고지 없음, 폴더 일괄 처리 없음. · mcpmarket "YouTube Shorts SEO Optimizer"(aegntic, ★1) — 범용 키워드 생성 스킬. · GitHub `shorts seo lint metadata hashtag` → 0개, `agent-skills shorts` 상위 0개(전부 코딩 스킬). | **한국어+영어 이중, 결정적 메타데이터 린터(제목 100자·키워드 앞배치·해시태그 60개 무시 규칙·태그 500자·금지 클레임), 첫 2초 훅 규칙, 쿠팡 파트너스·공정위 추천보증 고지·AI 생성 고지·음원 크레딧 점검, 대본 폴더 → 업로드용 메타 JSON 일괄 생성, 계정·크레딧·네트워크 0.** 경쟁 도구들이 비워 둔 "올리기 전 QA 게이트" | ✅ **선정** |
| **Nunchi Grant** (한국 정부·기관 지원사업 공고 적합도·마감·서류) | 한국 1인 사업자·소상공인 반복 페인포인트(통합공고와 개별공고 혼동, 제외 업종·확인서 발급 기간·예산 소진 조기 마감). 공공기관 공고 원문은 복잡 | · `han0-Jeon/foundin` ★1 — 창업자용 공고 관리 에이전트(Upstage Solar Open 2). · `roejaewon-commits/bizinfo-search` ★0, `bohumpapago/grant-feed` ★0, `Cryptojjang/gov-support-hub` ★0 — 공고 수집 피드 수준, 자격 판정·인용 검증 없음. · 글로벌 마켓(Claude 디렉터리·AG)에서 한국어 지원사업 판정 도구는 사실상 공백 | 경쟁은 거의 없지만 **한국어·한국 제도 전용**이라 Claude 디렉터리의 글로벌 설치 모수를 노리기 어렵고, Lee의 쇼츠 수익화 우선순위와 직접 연결되지 않음 | 보류(다음 차순위) |
| 그 외 검색(개발·보안·생산성) | `topic:claude-code-plugin` 상위는 코딩·메모리·디자인 스킬이 포화(ponytail ★219,809, claude-mem ★124,169 등). 보안·출시 전 점검은 Release Guard·Vibe Ship Review로 이미 2건 확보 | — | 신규 진입 여지 적음 | 제외 |

## 2. 수요·페인포인트 근거 (실제 조사)

- YouTube 공식 도움말 기반 정리(Clyper, 2026-10-26 개정): 제목 100자, 설명 5,000자, 해시태그 60개 초과 시 전부 무시, 해시태그는 상위 3개가 제목 옆에 노출, 태그는 "minimal role". **제목은 검색어를 앞에 + 시청 이유**, "제목이 곧 훅이 아니다" — 첫 화면/첫 문장이 훅, 제목은 검색 색인.
- Viralfaceless(2026-06-29): r/NewTubers에서 "태그 30개 넣어도 200뷰 고정" 불만. 태그는 순위 장치가 아니라 **주제 맥락 고정**(작은 채널일수록 구체 태그 5~8개가 유효). 해시태그를 제목에 넣으면 성과가 나빠진 사례, 설명에 2~3개.
- Reddit r/NewTubers(2026-10-01 스냅샷, 107점): "태그가 검색되는 길이다"는 미신. 태그에 15분 쓰는 대신 썸네일·제목·주제에 쓰라.
- Joyspace(10,000개 바이럴 쇼츠 분석): 해시태그(공개 노출)와 메타 태그(비공개) 구분, 과잉 태그는 리텐션 곡선을 해치므로 **일관성(매 업로드 메타 작성 비용)이 핵심**.
- CRKLR·Conbersa(2026): 제목 앞 40자 안에 핵심 키워드, 첫 3~5초가 분배를 결정, 온스크린 텍스트 OCR·자동 자막도 검색 입력.
- 한국 규제·플랫폼 고지(공백 영역): 공정위 추천·보증 심사지침상 경제적 이해관계 표시(쿠팡 파트너스 등), YouTube 유료 프로모션·AI 생성 콘텐츠 고지 설정, 타인 영상·음원 인용 시 크레딧, 표시광고법·화장품법·의료법상 금지 표현("무조건", "100% 효과", "부작용 없음", 수익 보장). 경쟁 스킬 어디에도 이 점검을 묶은 도구가 없음.
- Lee 운영 자산: 쇼츠 채널 6개·하루 3회 업로드 파이프라인 운영, "수익화가 최대·SEO 최우선" 원칙, 쿠팡 파트너스 소재 쇼츠 제작 → **Lee 본인이 매일 쓰는 실사용 도구**이자 글로벌 판매 가능 주제.

## 3. 예상 검색 키워드 (메타·토픽용)

- 영어: `youtube shorts seo`, `shorts title generator`, `shorts description hashtags`, `shorts hook`, `video metadata linter`, `youtube upload checklist`, `affiliate disclosure`, `ai-generated content disclosure`, `claude code plugin seo`, `antigravity plugin`
- 한국어: `쇼츠 제목 추천`, `쇼츠 해시태그`, `쇼츠 SEO`, `쇼츠 설명 템플릿`, `대본 쇼츠 메타`, `쿠팡 파트너스 고지`, `AI 생성 고지`

## 4. 제품 방향

- 이름: **Shorts SEO Studio** (`shorts-seo-studio`)
- 플랫폼: **Claude Code 플러그인 우선**(디렉터리 제출용, 마크다운 전용·읽기 도구만) + **Antigravity/Gemini CLI 듀얼 매니페스트** (Release Guard 패턴).
- 핵심 기능:
  1. `/shorts-seo-studio:shorts-pack` — 대본/주제 1건 → 제목 10안(한/영)·첫 2초 훅 진단·설명·해시태그 3~5·태그 5~8·고정댓글 CTA·썸네일 문구·컴플라이언스 점검·점수표.
  2. `/shorts-seo-studio:shorts-batch` — `scripts/*.md` 폴더 → 대본마다 `meta/<slug>.json`(업로드 파이프라인용) + 요약 표.
  3. `/shorts-seo-studio:shorts-audit` — 기존 메타 텍스트/JSON 점검 → 규칙 ID별 발견·점수·READY/NEEDS FIX 판정.
  4. 에이전트 `seo-reviewer` — 읽기 전용 2차 검토.
- 별도 동봉 도구(플러그인 폴더 밖 `tools/`): stdlib 전용 `shorts_seo_lint.py` CLI + 단위 테스트(같은 규칙 ID·임계값을 기계적으로 검증).
- 한계: 조회수·수익 보장 없음. 실시간 검색량 조회 없음(로컬 규칙 기반). 플랫폼 한도는 2026-12 기준 공개 안내를 따르며 바뀔 수 있음.
