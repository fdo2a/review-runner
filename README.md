# review-runner (private)

발행 전 codex 검토. 공개 레포 `fdo2a/fdo2a.github.io` 의 클라우드 루틴이 초안 묶음을 `review-drafts` 브랜치에
올리고 `prepub-review` 워크플로를 REST 로 띄운다. 결과는 `results/<request_id>.json`.
요청 ID 는 `us|kr|jp|us-news|kr-news|us-weekly|kr-weekly|jp-weekly-YYYY-MM-DD-<12 hex>`(`us-news` = US 뉴스·산업 브리프 `news/<D>.html`, 근거 `data/` — 2026-11-28;
`kr-news` = KR 뉴스 `kr/news/<D>.html`, 근거 `kr/data/` — 2026-11-30; `jp` = 일본 일간 `japan/daily/<D>.html`, 근거 `japan/data/` — 2026-12-03;
`us-weekly`·`kr-weekly`·`jp-weekly` = 주간 `weekly/`·`kr/weekly/`·`japan/posts/<KEY>.html`, 날짜 = 그 주 금요일, 근거는 커밋이 아니라 묶음의
`ev01`…(manifest `evidence` — `assemble.py` 의 닫힌 경로 표에만 놓는다), 커밋에서는 문체 표본만 — 2026-12-03).

- 비밀값: `CODEX_AUTH_JSON_B64`(클라우드 전용 ChatGPT 기기 인증 로그인, 실행마다 갱신본으로 덮어씀),
  `CODEX_AUTH_WRITER_PAT`(이 레포 Secrets 쓰기만, fine-grained).
- 이 레포가 공개되면 안 된다(OpenAI: 「Do not use this workflow for public or open-source repositories」).
- 재로그인: 맥에서 `D=$(mktemp -d); CODEX_HOME=$D codex login --device-auth` →
  `base64 -i $D/auth.json | gh secret set CODEX_AUTH_JSON_B64 -R fdo2a/review-runner; rm -rf $D`.
- 설계·이력: 공개 레포 `../plan.md` 「2026-11-07 — 발행 전 codex 검토」(로컬), spec 은 공개 레포 docs.
- Jev 숫자 대상 대조(`.github/workflows/jev.yml`, `bin/jev_*.py`, 설계 v7 — 맥 없이 클라우드): 발행 전 검토가
  끝날 때마다(손 재실행은 dispatch) 초안의 `data-ref` 이름표마다 문장이 말하는 대상과 칸이 같은지 Jev 에 묻고,
  결과 자료를 알림 서버(`ALERTS_WORKER_URL`/digest, `kind: jev-data` — JSON, Worker 는 저장만 하고 글 보고서·초안
  알림에 쓴다. 꼴은 `bin/jev_notify.py` 의 `data_obj`)에 낸다(참고용, 발행과 무관). `kind: jev-list` 는 월 상한 안내만.
  결과 `jev-results` 가지 `results/<rid>.<draft_sha 앞 12>.a<k>.jev.json`, 알림 기록 `….jev.notice.json`
  (다시 낸 것은 `.notice.r1-r3.json`) — 덮지 않음. 못 낸 알림은 다음 실행의 plan 이 한 번에 2통까지 다시 낸다.
  월 상한: 이번 달 실행 수가 `RUN_CAP`(180, 실행당 실측 3분 → 540분 이하 — 11/28 전엔 최악 11분으로 49)에 닿으면 plan 이 jev.yml 을 끄고
  상한 안내를 한 통 낸다. 매달 1일 00:05 UTC `jev-monthly.yml` 이 다시 켠다. 재실행(run_attempt ≠ 1)은 아무것도 안 한다.
  US 뉴스 검토(`us-news`)·KR 검토(`kr-`·`kr-news-`, 11/30)·일본 일간 검토(`jp-`, 12/03)·주간 검토(`us-weekly-` — `kr-weekly-`·`jp-weekly-` 는 앞의 둘이 덮는다, 12/03) 완료로 깨어난 실행은 plan 부터 건너뛰고 월 실행 수에도 들지
  않는다 — `review.yml` 의 run-name 에 실린 요청 ID 로 알아본다(2026-11-28). 그 전 실행(이름에 요청 ID 없음)은 그대로 센다.
  비밀값: `TYPESAFE_API_KEY`(「ask Jev」 단계만), `JEV_SUBMIT_KEY`·`ALERTS_WORKER_URL`(「notify」 단계만).
  칸 설명 표 `bin/field_desc.json`·묻는 문구·표식 읽기 판을 바꾸면 `bin/jev_config.json` 의 `known` 에 새 판을
  덧붙이고 `current` 를 옮긴다(시험이 강제).

## 일본 일간 역할 교체 비공개 시험

Japan daily private trial 워크플로에 거래일과 보고서 코드·고정 수집 자료의 전체 커밋 SHA를 지정한다. Codex 작성과 기존 검사 실행, Claude 독립 검토는 별도 작업으로 돈다. 초안과 검토 결과는 이 비공개 레포의 실행 결과에서 7일간 읽을 수 있다. 이 작업으로 운영 발행 기록이나 예약을 바꾸지 않는다.

- 작성자 인증은 CODEX_REPORT_AUTH_JSON_B64, 갱신 저장은 기존 CODEX_AUTH_WRITER_PAT가 맡는다.
- 검토자는 Claude Code 구독으로 발급한 CLAUDE_CODE_OAUTH_TOKEN을 쓴다. 등록은 터미널에서 gh secret set을 실행해 입력한다.
- Actions의 성공은 검토가 돌아왔다는 뜻이다. 검토 결과의 지적과 최종 초안을 대조한 뒤에 전환 시험의 통과 여부를 판단한다.
