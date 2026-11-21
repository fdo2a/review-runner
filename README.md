# review-runner (private)

발행 전 codex 검토. 공개 레포 `fdo2a/fdo2a.github.io` 의 클라우드 루틴이 초안 묶음을 `review-drafts` 브랜치에
올리고 `prepub-review` 워크플로를 REST 로 띄운다. 결과는 `results/<request_id>.json`.

- 비밀값: `CODEX_AUTH_JSON_B64`(클라우드 전용 ChatGPT 기기 인증 로그인, 실행마다 갱신본으로 덮어씀),
  `CODEX_AUTH_WRITER_PAT`(이 레포 Secrets 쓰기만, fine-grained).
- 이 레포가 공개되면 안 된다(OpenAI: 「Do not use this workflow for public or open-source repositories」).
- 재로그인: 맥에서 `D=$(mktemp -d); CODEX_HOME=$D codex login --device-auth` →
  `base64 -i $D/auth.json | gh secret set CODEX_AUTH_JSON_B64 -R fdo2a/review-runner; rm -rf $D`.
- 설계·이력: 공개 레포 `../plan.md` 「2026-11-07 — 발행 전 codex 검토」(로컬), spec 은 공개 레포 docs.
- Jev 숫자 대상 대조(`.github/workflows/jev.yml`, `bin/jev_*.py`): 초안의 `data-ref` 이름표마다
  문장이 말하는 대상과 칸이 같은지 Jev 에 묻는다(참고용, 발행과 무관). **dispatch 로만 뜬다** — 맥 알림이 발행된
  US 일간의 (요청, 초안) 쌍을 하루 한 번 띄우고, 띄우기 전에 이번 달 실행 수가 50(맥 쪽 `JEV_AUTO_CAP`)이면
  띄우지 않는다. 러너 plan 은 61번째 실행부터 거부한다(`RUN_CAP` 60, 최악 540분) — 그 사이 10번은 손 실행 몫이다. 손으로 띄우려면 `gh workflow run jev.yml -R fdo2a/review-runner -f request_id=… -f draft_sha=…`
  (main 의 `results/<rid>.json` 에 있는 쌍만, 61번째부터는 plan 이 거부 — 그 plan 1분은 사람 몫이다). 결과는 `jev-results` 가지
  `results/<rid>.<draft_sha 앞 12>.a<k>.jev.json`(덮지 않음). 비밀값 `TYPESAFE_API_KEY` 는 그 작업의 한 단계에만.
  칸 설명 표 `bin/field_desc.json` 이나 묻는 문구를 바꾸면 `bin/jev_config.json` 의 `known` 에 새 판을 덧붙이고
  `current` 를 옮긴다(시험이 강제).
