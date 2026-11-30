#!/usr/bin/env python3
"""Jev 작업 P — 이번 실행이 물을 `(rid, draft_sha, 시도 번호 k)`, 다시 낼 알림, 월 상한을 정한다.

  jev_plan.py --event workflow_run|workflow_dispatch [--rid RID --sha SHA] --results results --repo R
              [--run-id N] [--run-attempt N] [--github-output FILE] [--today YYYY-MM-DD]

설계: v5 §2-3 + v6 §B + v7 §1·§2(맥 없이 클라우드 — 2026-11-22). 열쇠 없음. 러너 main 의 `results/<rid>.json`
(발행 전 검토 결과)과 `jev-results` 가지만 읽는다. 공개 레포는 읽지 않는다.

- **띄우기**: 발행 전 검토가 끝날 때마다(workflow_run) + 손 재실행(dispatch).
  - workflow_run: 검토 결과를 훑어 대상(`us-`·draft_sha 40자·나이 규칙 안·`AUTO_FROM` 이후 글·시도 허용)을 한
    실행에 한 쌍. 아직 안 물은 글을 새것부터 먼저, 없으면 다시 물을 글을 오래된 것부터(11/30).
  - dispatch: 입력 둘을 `review.yml` 과 같은 정규식으로, `us-` 만 · 나이 규칙 · main 의 검토 결과에 같은 쌍 · 시도 규칙.
    어기면 실패로 끝난다.
- **시도 규칙**: k = 아직 없는 가장 작은 번호. `ok` 시도가 있으면 끝, 쌍마다 최대 4번. 자동은 가장 최근 시도가
  `partial`·`failed`·`no_key` 일 때만 다음 시도.
- **나이 규칙(UTC)**: rid 날짜가 오늘(UTC)보다 30일 넘게 앞이면 대상이 아니다.
- **재실행 막기(v7 §1, 5회차 6-나)**: `run_attempt != 1` 이면 아무것도 잡지 않는다(작업 if 도 같은 조건).
- **월 상한(v7 §1)**: 이번 달(UTC) jev.yml 실행 수(지금 실행 포함)가 RUN_CAP 에 닿으면 이 실행 안에서 jev.yml 을
  끈다(`actions: write`) — 꺼진 워크플로는 workflow_run 으로도 뜨지 않는다. 상한 안내 한 통은 notices 작업이 낸다
  (`cap=1`). 상한째 실행은 묻고 끈다. 상한을 넘은 실행(끄기 전에 이미 줄 선 실행)은 묻지 않는다.
  매달 1일 `jev-monthly.yml` 이 다시 켠다. 실행 목록을 못 읽으면 아무것도 잡지 않고 실패.
- **알림 다시 내기(v7 §2)**: 나이 규칙 안 시도 결과 가운데 알림 기록이 하나도 accepted 가 아니고, 다시 낸 횟수가
  RESEND_MAX 미만인 것을 오래된 것부터 RESEND_PER_RUN 개. 알림 기록을 못 읽으면 다시 내지 않는다(계획은 막지 않는다).

출력(`$GITHUB_OUTPUT`): `matrix={"include":[{"rid","sha","k"}]}` · `count=N` · `resend=[{result,notice,prev_id,prev_http}]`
· `cap=0|1`.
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
# 월 Actions 분 상한(v6 §B, v7 §1). jev.yml 실행 수로 센다(plan 만 돈 실행·결과 쓰기에 실패한 실행·시간 초과 실행 포함).
# 실행 하나의 최악 = plan + 쌍 수 × ask + notices(jev.yml 의 timeout-minutes 와 같다 — 시험이 고정).
# 상한째 실행이 jev.yml 을 끄므로 그 뒤 실행은 없다(다시 켜지는 것은 다음 달 1일).
MAX_PAIRS = 1
PLAN_MINUTES = 1
ASK_MINUTES = 8
NOTICE_MINUTES = 2
MINUTES_BUDGET = 540
# 상한은 실측으로 센다(2026-11-28 사용자 「실측으로 올려」). 위 세 값(작업별 timeout)은 최악이라 49회였는데, 11/24-28 실제
# 실행 8번은 작업마다 1분 올림으로 쳐서 1-3분이었다(작업 2-3개). 최댓값 3분으로 540분을 나눈다. 실행이 timeout 까지
# 끌리는 일이 되풀이되면(일어난 적 없다) 실패 알림으로 드러나고, 그때 이 값을 다시 잰다.
MEASURED_RUN_MINUTES = 3
RUN_CAP = MINUTES_BUDGET // MEASURED_RUN_MINUTES      # 180
AUTO_RETRY = frozenset({'partial', 'failed', 'no_key'})
# 자동 대상은 이 날짜 이후 글만(v5 §2 「US 일간, 11/24 부터」). 손 재실행에는 걸지 않는다.
AUTO_FROM = dt.date(2026, 11, 24)
RESEND_PER_RUN = 2
RESEND_MAX = 3            # `.notice.r1..r3.json` — 첫 알림 + 다시 내기 3번
_RESULT = re.compile(r'results/(us-\d{4}-\d{2}-\d{2}-[0-9a-f]{12})\.([0-9a-f]{12})\.a([1-4])\.jev\.json')


class Refuse(Exception):
    pass


class Unreadable(Exception):
    pass


def month_start(today):
    return dt.date(today.year, today.month, 1).isoformat()


def notice_chain(result_path):
    """시도 결과 경로 → 알림 기록 경로들 [첫 알림, 다시 낸 1·2·3번째]."""
    return [jev_gh.notice_of(result_path, n) for n in range(0, RESEND_MAX + 1)]


def next_attempt(rid, sha, paths, read, auto):
    """→ 다음 시도 번호 | None. 시도 파일을 못 읽거나 짝이 안 맞으면 Unreadable."""
    have = sorted(k for k in range(1, jev_bind.MAX_ATTEMPTS + 1) if jev_bind.result_path(rid, sha, k) in paths)
    if len(have) >= jev_bind.MAX_ATTEMPTS:
        return None
    statuses = {}
    for k in have:
        try:
            obj = read(jev_bind.result_path(rid, sha, k))
        except jev_gh.GhError as e:
            raise Unreadable(str(e)) from None
        if not isinstance(obj, dict) or obj.get('rid') != rid or obj.get('draft_sha') != sha \
                or obj.get('attempt') != k or obj.get('status') not in jev_bind.STATUSES:
            raise Unreadable(f'a{k} does not match the pair or the format')
        statuses[k] = obj['status']
    if 'ok' in statuses.values():
        return None
    if auto and have and statuses[have[-1]] not in AUTO_RETRY:
        return None
    return next(k for k in range(1, jev_bind.MAX_ATTEMPTS + 1) if k not in have)


def _load_review(results_dir, name):
    try:
        with open(os.path.join(results_dir, name), encoding='utf-8') as fh:
            r = json.load(fh)
    except (OSError, ValueError):
        return None
    return r if isinstance(r, dict) else None


def reviewed(results_dir, rid, sha):
    """main 의 `results/<rid>.json`(review.yml 이 쓴 검토 결과)이 이 쌍을 적고 있나."""
    r = _load_review(results_dir, f'{rid}.json')
    return r is not None and r.get('request_id') == rid and r.get('draft_sha') == sha


def candidates(results_dir, today):
    """검토 결과에서 자동 대상 후보 [(날짜, rid, sha)] — 오래된 것부터."""
    out = set()
    try:
        names = sorted(os.listdir(results_dir))
    except OSError:
        return []
    for name in names:
        if not name.endswith('.json'):
            continue
        r = _load_review(results_dir, name)
        if r is None:
            continue
        rid, sha = r.get('request_id'), r.get('draft_sha')
        if not (isinstance(rid, str) and isinstance(sha, str) and jev_bind.RID.fullmatch(rid)
                and jev_bind.SHA.fullmatch(sha)):
            continue
        d = jev_bind.rid_date(rid)
        if d is None or d < AUTO_FROM or jev_bind.too_old(rid, today):
            continue
        out.add((d, rid, sha))
    return sorted(out)


def resend_targets(paths, today, read_texts, log=print):
    """→ 다시 낼 알림 [{'result','notice','prev_id','prev_http'}] (≤ RESEND_PER_RUN, 오래된 것부터)."""
    rows = []
    for p in paths:
        m = _RESULT.fullmatch(p or '')
        if not m or jev_bind.too_old(m.group(1), today):
            continue
        rows.append((m.group(1)[3:13], m.group(1), int(m.group(3)), p))
    rows.sort()
    chains = {p: [n for n in notice_chain(p) if n in paths] for *_x, p in rows}
    texts = read_texts(sorted({n for ns in chains.values() for n in ns}))
    out = []
    for *_x, p in rows:
        if len(out) >= RESEND_PER_RUN:
            break
        have = chains[p]
        recs = []
        for n in have:
            try:
                rec = json.loads(texts.get(n) or '')
            except ValueError:
                rec = None
            recs.append(rec if isinstance(rec, dict) else {})
        if any(r.get('outcome') == 'accepted' for r in recs):
            continue
        nxt = [n for n in notice_chain(p) if n not in paths]
        if not nxt:
            continue                                   # 다시 내기 3번을 다 썼다 — 그만
        last = recs[-1] if recs else {}
        prev_id = last.get('id') if isinstance(last.get('id'), str) else None
        prev_http = last.get('http') if type(last.get('http')) is int else None
        out.append({'result': p, 'notice': nxt[0], 'prev_id': prev_id, 'prev_http': prev_http})
    return out


def plan(event, rid, sha, results_dir, repo, today, run=subprocess.run, log=print, run_id=None):
    """→ (짝 목록, 다시 낼 알림, cap). dispatch 를 받지 않으면 Refuse."""
    if event == 'workflow_dispatch':
        if not DISPATCH_RID.fullmatch(rid or '') or not DISPATCH_SHA.fullmatch(sha or ''):
            raise Refuse('bad request_id or draft_sha')
        if not rid.startswith('us-'):
            raise Refuse('only us- requests are asked in this version')
        if jev_bind.too_old(rid, today):
            raise Refuse(f'{rid} is more than {jev_bind.MAX_AGE_DAYS} days old (UTC)')
        if not reviewed(results_dir, rid, sha):
            raise Refuse('no prepub-review result for this request_id and draft_sha on main')
    elif event != 'workflow_run':
        raise Refuse(f'unknown event {event!r}')

    before = jev_gh.month_runs(repo, month_start(today), exclude_id=run_id, run=run)
    this = before + 1
    log(f'plan: this is jev.yml run {this} this month (cap {RUN_CAP})')
    cap = this == RUN_CAP                  # 상한 안내는 상한째 실행이 한 번만 낸다
    if this >= RUN_CAP:
        try:
            jev_gh.disable_workflow(repo, run)
            log(f'plan: monthly run cap reached — jev.yml disabled until the 1st (run {this})')
        except jev_gh.GhError as e:
            log(f'::error::plan: monthly run cap reached but jev.yml could not be disabled ({e})')
    exists = jev_gh.branch_exists(repo, run)
    paths = jev_gh.result_paths(repo, run) if exists else set()

    def read(path):
        return jev_gh.read_attempt(repo, path, run)

    def read_texts(names):
        return jev_gh.read_texts(repo, names, run)

    try:
        resend = resend_targets(paths, today, read_texts, log) if paths else []
    except jev_gh.GhError as e:
        log(f'plan: cannot read notice records — no resend this run ({e})')
        resend = []

    if this > RUN_CAP:
        if event == 'workflow_dispatch':
            log('plan: refused — over the monthly run cap')
        return [], resend, cap
    if event == 'workflow_dispatch':
        try:
            k = next_attempt(rid, sha, paths, read, auto=False)
        except Unreadable as e:
            raise Refuse(f'cannot read earlier attempts: {e}') from None
        if k is None:
            raise Refuse('an ok attempt exists or all attempts are used')
        return [{'rid': rid, 'sha': sha, 'k': k}], resend, cap
    out = []
    cands = candidates(results_dir, today)
    # 아직 한 번도 안 물은 글을 새것부터 먼저(2026-11-30 사용자 「고쳐」) — 11/28 실행에서 11/24 글의 세 번째 시도가
    # 한 자리를 가져가 11/27 글이 끝내 물리지 않았다. 시도 파일이 없으면 k=1 이라 읽을 것도 없다.
    for _d, r, s in reversed(cands):
        if len(out) >= MAX_PAIRS:
            break
        if not any(jev_bind.result_path(r, s, k) in paths for k in range(1, jev_bind.MAX_ATTEMPTS + 1)):
            out.append({'rid': r, 'sha': s, 'k': 1})
    # 남는 자리는 다시 묻기 — 오래된 것부터(전과 같은 규칙)
    taken = {(p['rid'], p['sha']) for p in out}
    for _d, r, s in cands:
        if len(out) >= MAX_PAIRS:
            break
        if (r, s) in taken:
            continue
        try:
            k = next_attempt(r, s, paths, read, auto=True)
        except Unreadable as e:
            log(f'plan: skip {r} — {e}')
            continue
        if k is not None:
            out.append({'rid': r, 'sha': s, 'k': k})
    return out, resend, cap


def write_outputs(path, pairs, resend, cap, log):
    matrix = json.dumps({'include': pairs}, separators=(',', ':'))
    rs = json.dumps(resend, separators=(',', ':'))
    log(f'plan: {len(pairs)} pair(s) {matrix}; resend {len(resend)}; cap {int(cap)}')
    if path:
        with open(path, 'a', encoding='utf-8') as fh:
            fh.write(f'matrix={matrix}\ncount={len(pairs)}\nresend={rs}\ncap={int(cap)}\n')


def main(argv=None, run=subprocess.run, today=None, log=print):
    ap = argparse.ArgumentParser()
    ap.add_argument('--event', required=True)
    ap.add_argument('--rid', default='')
    ap.add_argument('--sha', default='')
    ap.add_argument('--results', required=True)
    ap.add_argument('--repo', required=True)
    ap.add_argument('--github-output', default=None)
    ap.add_argument('--today', default=None)
    ap.add_argument('--run-id', default='', help='지금 실행의 id($GITHUB_RUN_ID) — 실행 수에서 뺀다')
    ap.add_argument('--run-attempt', default='1', help='$GITHUB_RUN_ATTEMPT — 1 이 아니면 아무것도 하지 않는다')
    a = ap.parse_args(argv)
    if a.run_attempt != '1':
        log(f'plan: re-run (attempt {a.run_attempt!r}) — nothing to do')
        write_outputs(a.github_output, [], [], False, log)
        return 0
    run_id = int(a.run_id) if re.fullmatch(r'[0-9]{1,20}', a.run_id or '') else None
    today = today or (dt.date.fromisoformat(a.today) if a.today else dt.datetime.now(dt.timezone.utc).date())
    try:
        pairs, resend, cap = plan(a.event, a.rid, a.sha, a.results, a.repo, today, run, log, run_id=run_id)
    except Refuse as e:
        log(f'plan: refused — {e}')
        return 1
    except jev_gh.GhError as e:
        log(f'plan: cannot read the run list or jev-results — nothing planned ({e})')
        return 1
    write_outputs(a.github_output, pairs, resend, cap, log)
    return 0


if __name__ == '__main__':
    sys.exit(main())
