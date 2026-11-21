#!/usr/bin/env python3
"""Jev 작업 P — 이번 실행이 물을 `(rid, draft_sha, 시도 번호 k)` 를 정한다(설계 v5 §2-3 + v6 §B).

  jev_plan.py --rid RID --sha SHA --results results --repo R [--run-id N] [--github-output FILE] [--today YYYY-MM-DD]

비밀값 없음. 러너 main 의 `results/<rid>.json`(발행 전 검토 결과 — `review.yml` 이 검사를 통과한 dispatch 입력으로
적은 `request_id`·`draft_sha`)과 `jev-results` 가지의 시도 파일만 읽는다. 공개 레포는 읽지 않는다.

**jev.yml 은 `workflow_dispatch` 로만 뜬다**(codex 구현 2회 #6). 발행 전 검토가 끝날 때마다 뜨던 `workflow_run`
트리거를 없앴다 — 월 상한을 넘긴 뒤에도 검토가 끝날 때마다 plan 작업이 떠서 Actions 분을 썼기 때문이다. 이제
실행을 띄우는 쪽(맥 알림 `scripts/review/jev_digest.py` 의 `jev_dispatch_step`)이 **띄우기 전에** 이번 달 실행 수를
세어 50(`JEV_AUTO_CAP`) 이상이면 띄우지 않는다. 아래 검사는 그 뒤에 서는 두 번째 문이다(사람이 손으로 띄운 것도 여기서 걸린다).

- 입력 둘을 `review.yml` 과 같은 정규식으로, 그다음 `us-` 만 · 나이 규칙 · 검토된 쌍 · 월 상한 · 시도 규칙.
  어느 하나라도 어기면 실패로 끝난다(결과 파일을 쓰지 않는다).
- **검토된 쌍**: main 의 `results/<rid>.json` 이 같은 `request_id`·`draft_sha` 를 적고 있어야 한다 — 띄우는 쪽이
  공개 기록에서 읽은 값이라도, 묻는 것은 발행 전 검토가 실제로 돈 쌍뿐이다.
- **시도 규칙**: k = 아직 없는 가장 작은 번호(1부터). `ok` 시도가 하나라도 있으면 더 하지 않는다. 쌍마다 최대 4번.
  (자동으로 다시 띄울지 — 가장 최근 시도가 `partial`·`failed`·`no_key` 일 때만 — 는 띄우는 쪽이 정한다.)
- **나이 규칙(UTC)**: rid 의 날짜가 오늘(UTC)보다 30일 넘게 앞이면 대상이 아니다.
- **월 상한**: 이번 달(UTC) 만들어진 jev.yml 실행(지금 실행 빼고)이 RUN_CAP(60)−1 개를 넘으면 — 즉 지금 실행이
  61번째 이상이면 — 거부한다. 최악 60 × (1 + 8) = 540분.
- 실행 목록이나 `jev-results` 를 못 읽으면(실행 목록은 404 도) 닫힌 쪽 — 아무것도 잡지 않고 실패로 끝난다.

출력: `matrix={"include":[{"rid","sha","k"}]}` 와 `count=N` 을 `$GITHUB_OUTPUT` 에.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jev_bind  # noqa: E402
import jev_gh  # noqa: E402

# review.yml 의 입력 검사와 같은 꼴
DISPATCH_RID = re.compile(r'^(us|kr|jp)-[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9a-f]{12}$')
DISPATCH_SHA = re.compile(r'^[0-9a-f]{40}$')
# 월 Actions 분 상한(v6 §B, codex 구현 1·2회 #6). 결과 커밋이 아니라 **jev.yml 실행 수**로 센다 — plan 만 돈 실행,
# 결과 쓰기에 실패한 실행, 시간 초과로 끝난 실행도 센다. 실행 하나의 최악 = plan 작업 상한 + 쌍 수 × ask 작업 상한
# (jev.yml 의 timeout-minutes 와 같다 — 시험이 고정). 실행은 dispatch 로만 뜨고, 띄우는 쪽(맥 알림)이 같은 수를
# 먼저 세어 50(`jev_digest.py` 의 JEV_AUTO_CAP — RUN_CAP 아래 손 실행 몫 10)이면 띄우지 않는다.
# 첫 주 실제 사용 분을 재서 RUN_CAP 을 조정한다(코드 상수, 사람이 커밋 — 맥 쪽 상수와 함께).
MAX_PAIRS = 1
PLAN_MINUTES = 1
ASK_MINUTES = 8
MINUTES_BUDGET = 540
RUN_CAP = MINUTES_BUDGET // (PLAN_MINUTES + MAX_PAIRS * ASK_MINUTES)      # 60


class Refuse(Exception):
    pass


class Unreadable(Exception):
    pass


def month_start(today):
    return dt.date(today.year, today.month, 1).isoformat()


def next_attempt(rid, sha, paths, read):
    """→ 다음 시도 번호 | None. 시도 파일을 못 읽거나 짝이 안 맞으면 Unreadable."""
    have = sorted(k for k in range(1, jev_bind.MAX_ATTEMPTS + 1) if jev_bind.result_path(rid, sha, k) in paths)
    if len(have) >= jev_bind.MAX_ATTEMPTS:
        return None
    for k in have:
        try:
            obj = read(jev_bind.result_path(rid, sha, k))
        except jev_gh.GhError as e:
            raise Unreadable(str(e)) from None
        if not isinstance(obj, dict) or obj.get('rid') != rid or obj.get('draft_sha') != sha \
                or obj.get('attempt') != k or obj.get('status') not in jev_bind.STATUSES:
            raise Unreadable(f'a{k} does not match the pair or the format')
        if obj['status'] == 'ok':
            return None
    return next(k for k in range(1, jev_bind.MAX_ATTEMPTS + 1) if k not in have)


def reviewed(results_dir, rid, sha):
    """main 의 `results/<rid>.json`(review.yml 이 쓴 검토 결과)이 이 쌍을 적고 있나."""
    try:
        with open(os.path.join(results_dir, f'{rid}.json'), encoding='utf-8') as fh:
            r = json.load(fh)
    except (OSError, ValueError):
        return False
    return isinstance(r, dict) and r.get('request_id') == rid and r.get('draft_sha') == sha


def plan(rid, sha, results_dir, repo, today, run=subprocess.run, log=print, run_id=None):
    """→ [{'rid','sha','k'}](한 쌍). 받지 않으면 Refuse."""
    if not DISPATCH_RID.fullmatch(rid or '') or not DISPATCH_SHA.fullmatch(sha or ''):
        raise Refuse('bad request_id or draft_sha')
    if not rid.startswith('us-'):
        raise Refuse('only us- requests are asked in this version')
    if jev_bind.too_old(rid, today):
        raise Refuse(f'{rid} is more than {jev_bind.MAX_AGE_DAYS} days old (UTC)')
    if not reviewed(results_dir, rid, sha):
        raise Refuse('no prepub-review result for this request_id and draft_sha on main')

    before = jev_gh.month_runs(repo, month_start(today), exclude_id=run_id, run=run)
    log(f'plan: this is jev.yml run {before + 1} this month (cap {RUN_CAP})')
    if before + 1 > RUN_CAP:
        raise Refuse(f'monthly run cap reached ({before} runs before this one, cap {RUN_CAP})')
    paths = jev_gh.result_paths(repo, run) if jev_gh.branch_exists(repo, run) else set()
    try:
        k = next_attempt(rid, sha, paths, lambda path: jev_gh.read_attempt(repo, path, run))
    except Unreadable as e:
        raise Refuse(f'cannot read earlier attempts: {e}') from None
    if k is None:
        raise Refuse('an ok attempt exists or all attempts are used')
    return [{'rid': rid, 'sha': sha, 'k': k}]


def main(argv=None, run=subprocess.run, today=None, log=print):
    ap = argparse.ArgumentParser()
    ap.add_argument('--rid', default='')
    ap.add_argument('--sha', default='')
    ap.add_argument('--results', required=True)
    ap.add_argument('--repo', required=True)
    ap.add_argument('--github-output', default=None)
    ap.add_argument('--today', default=None)
    ap.add_argument('--run-id', default='', help='지금 실행의 id($GITHUB_RUN_ID) — 실행 수에서 뺀다')
    a = ap.parse_args(argv)
    run_id = int(a.run_id) if re.fullmatch(r'[0-9]{1,20}', a.run_id or '') else None
    today = today or (dt.date.fromisoformat(a.today) if a.today else dt.datetime.now(dt.timezone.utc).date())
    try:
        got = plan(a.rid, a.sha, a.results, a.repo, today, run, log, run_id=run_id)
    except Refuse as e:
        log(f'plan: refused — {e}')
        return 1
    except jev_gh.GhError as e:
        log(f'plan: cannot read the run list or jev-results — nothing planned ({e})')
        return 1
    matrix = json.dumps({'include': got}, separators=(',', ':'))
    log(f'plan: {len(got)} pair(s) {matrix}')
    if a.github_output:
        with open(a.github_output, 'a', encoding='utf-8') as fh:
            fh.write(f'matrix={matrix}\ncount={len(got)}\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
