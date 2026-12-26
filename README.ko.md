# Shorts SEO Studio (쇼츠 SEO 스튜디오)

**YouTube Shorts·Instagram Reels·TikTok 업로드 전 패키징 QA — 한국어·영어.**

대본·캡션·주제 하나를 업로드용 팩으로 바꿔 줍니다: 제목 10안, 첫 2초 훅 점검, 설명,
해시태그 2~4개, 태그 5~8개, 고정댓글, 썸네일 문구. 이어서 플랫폼 한도·금지 보장 표현·
제휴 고지·AI 생성 고지·유료 광고·음원 크레딧을 점검하고 100점 만점 Packaging Score와
**READY** 또는 **NEEDS FIX** 판정을 냅니다.

- 플러그인 번들(Claude 디렉터리 제출 대상): [`plugin/`](plugin/) — 마크다운 전용, 읽기 도구만
  (`Read`, `Grep`, `Glob`, `LS`), 스크립트·훅·MCP 서버·바이너리·텔레메트리 없음.
- 선택 CLI 린터와 단위 테스트: [`tools/`](tools/)

## 설치

```text
claude plugin marketplace add lsszz210/shorts-seo-studio
claude plugin install shorts-seo-studio@human-api-lab
```

설치 후 `/shorts-seo-studio:shorts-pack`, `/shorts-seo-studio:batch-seo`,
`/shorts-seo-studio:meta-audit`를 실행합니다. 자세한 사용법은
[`plugin/README.ko.md`](plugin/README.ko.md)를 보세요.

## 저장소 구조

| 경로 | 설명 |
| --- | --- |
| `.claude-plugin/marketplace.json` | 마켓플레이스 `human-api-lab`, 플러그인 소스 `./plugin` |
| `plugin/` | Claude 디렉터리 플러그인 루트(제출 시 Plugin path `plugin`) |
| `plugin/skills/` | 스킬 3개: `shorts-seo-studio`, `shorts-batch`, `shorts-meta-audit` |
| `plugin/commands/` | `/shorts-pack`, `/batch-seo`, `/meta-audit` |
| `plugin/agents/` | 읽기 전용 `seo-reviewer` 서브에이전트 |
| `plugin/.antigravity-plugin/plugin.json` | Antigravity 플러그인 매니페스트 |
| `plugin/gemini-extension.json` + `plugin/rules/GEMINI.md` | Gemini CLI 확장 매니페스트·컨텍스트 |
| `tools/shorts_seo_lint.py` | 메타데이터 JSON용 표준 라이브러리 린터 |
| `tools/tests/` | 단위 테스트 120개(규칙·점수·CLI·문서 일관성) |
| `MARKET_RESEARCH.md` | 시장조사·선정 근거(2026-12-26) |

## 선택 린터

```bash
python3 tools/shorts_seo_lint.py tools/examples/air-fryer-chips.json
python3 tools/shorts_seo_lint.py meta/ --format markdown --out audit.md
```

종료 코드: `0` READY, `1` NEEDS FIX, `2` 오류. 자세한 내용은 [`tools/README.md`](tools/README.md).

## 테스트

```bash
cd tools && python3 -m unittest discover -s tests -t .
```

## 개인정보·보안·라이선스

- 개인정보처리방침: [`plugin/PRIVACY.md`](plugin/PRIVACY.md)
- 보안: [`plugin/SECURITY.md`](plugin/SECURITY.md)
- 변경 이력: [`plugin/CHANGELOG.md`](plugin/CHANGELOG.md)
- 라이선스: MIT — [`LICENSE`](LICENSE)

조회수·수익·순위를 보장하지 않습니다. 플랫폼 한도는 2026년 12월 공개 안내 기준이며 바뀔 수 있습니다.
