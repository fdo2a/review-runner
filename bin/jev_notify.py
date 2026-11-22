#!/usr/bin/env python3
"""Jev 결과 알림 — 러너가 결과를 쓴 그 자리에서 알림 서버(Worker)에 한 통 낸다(설계 v7 §2·§3, 계약 C2).

  jev_notify.py attempt --result FILE --out NOTICE            # 이번 시도의 첫 알림
  jev_notify.py batch --dir DIR [--cap 0|1]                    # 다시 내기(DIR/list.json) · 상한 안내

- **열쇠(`JEV_SUBMIT_KEY`)와 주소(`ALERTS_WORKER_URL`)는 이 스크립트를 부르는 notify 단계의 env 에만** 있다. 그 단계에는
  GitHub 토큰도 Jev 열쇠도 없다. 알림 기록은 지역 파일로만 쓰고, 다음 단계(GitHub 토큰)가 jev-results 에 올린다.
- 본문 = v6 A-2 꼴(머리 · 상태 줄 · 개수 줄 · 다름 칸 이름×개수 전부 · 고정 안내). 발행본 줄은 없다 — 러너는 발행본을
  모른다(머리에 「초안 기준」). 지은 뒤 1,000자를 넘으면 「결과 형식 이상」 고정 본문. 글자 함수는 공개 레포
  `scripts/review/jev_digest.py` 의 사본이다(가져다 쓰지 않는다).
- id = `<제출 날짜 KST>:jev-list:<글 날짜 8자리>-<draft_sha 앞 12>-a<k>`, 상한 안내는 `…:<오늘 8자리>-cap`.
- 제출: 3번까지(그 사이 5초·15초). 200·202 = 접수(accepted). 409(같은 id 다른 본문)·401 = 실패(더 묻지 않음).
  그 밖 = 다시. 끝내 못 내면 failed — 다음 실행의 plan 이 다시 내기를 잡는다.
- 종료 코드: 입력 꼴이 아니면 2, 그 밖은 0(결과는 알림 기록의 outcome 이 말한다).
"""
import argparse
import datetime as dt
import hashlib
import http.client
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jev_bind  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, 'jev_config.json')
KST = dt.timezone(dt.timedelta(hours=9))
TIMEOUT = 10
TRIES = 3
WAITS = (5, 15)
PER_MESSAGE_MAX = TRIES * TIMEOUT + sum(WAITS)     # 한 통의 최악 50초
BATCH_BUDGET = 60       # notices 작업(2분) 안 — 새 한 통은 끝까지 가도 이 초를 넘지 않을 때만 시작한다. 남은 것은 다음 실행
TEXT_MAX = 1000                 # 코드포인트(계약 C2)
ID = re.compile(r'(\d{4}-\d{2}-\d{2}):jev-list:(\d{8})-([0-9a-f]{12}-a[1-4]|[a-z_]{3,20})(?:-r([1-9]))?')
NOTICE_KEYS = ('id', 'sha256', 'outcome', 'http', 'at')
OUTCOMES = ('accepted', 'failed')

# ── 본문(공개 레포 scripts/review/jev_digest.py 의 사본 — 발행본 줄을 뺐다) ─────────────────────
_NAME = re.compile(r'[가-힣A-Za-z0-9 %]{1,12}')
HEAD = 'Jev 대상 대조(검증 아님, 초안 기준) — US 일간 {md}'
RUN = ' · 실행 {k}번째'
STATUS_LINE = {
    'ok': ' · 다 물었어요',
    'partial': ' · 아직 다 묻지 못했어요 — 「못 물음」은 판정이 없는 숫자예요. 다 물으면 다시 알려요.',
    'failed': ' · 이 실행은 숫자를 하나도 묻지 못했어요',
    'no_key': ' · 이 실행은 Jev 열쇠가 없어 묻지 못했어요',
    'bad_input': ' · 이 실행은 초안 묶음을 읽지 못했어요(입력 이상)',
}
COUNTS = ' · 이름표 {n}개 중 다름 {d} · 모름 {u} · 설명 없음 {x} · 못 물음 {e}'
DIFF = ' · 다름 칸: '
UNNAMED = '(이름 못 읽음)'
GUIDE = ' · Jev 는 검증이 아니에요 — 다르다고 본 숫자는 사람이 확인할 후보예요. 이름표가 달린 숫자만 봐요.'
BAD = ' · 결과 형식 이상 — 개수를 싣지 않았어요'
CAP_HEAD = 'Jev 대상 대조(검증 아님)'
CAP_LINE = ' · 이번 달 Jev 실행 상한에 닿아 다음 달 1일까지 Jev 를 묻지 않아요'


def _md(d):
    return f'{int(d[5:7])}/{d[8:10]}'


def _head(day, k=None):
    return HEAD.format(md=_md(day)) + (RUN.format(k=k) if k else '')


def bad_text(day, k):
    return '\n'.join([_head(day, k), BAD, GUIDE])


def attempt_text(day, k, obj, got, names):
    """시도 하나의 본문(v6 A-2). 다 지은 뒤 길이를 재 1,000자를 넘으면 「결과 형식 이상」 고정 본문."""
    st = obj['status']
    lines = [_head(day, k), STATUS_LINE[st]]
    if st in ('ok', 'partial'):
        lines.append(COUNTS.format(n=got['total'], d=got['different'], u=got['unclear'], x=got['no_desc'],
                                   e=got['error']))
        if got['different']:
            per, unnamed = {}, 0
            for it in obj['items']:
                if it['choice'] != 'different':
                    continue
                name = names.get(it['desc_id']) if isinstance(names, dict) else None
                if isinstance(name, str) and _NAME.fullmatch(name):
                    per[name] = per.get(name, 0) + 1
                else:
                    unnamed += 1
            order = []                 # 장부(표) 순서, 같은 이름은 한 칸
            for name in (names.values() if isinstance(names, dict) else ()):
                if name in per and name not in order:
                    order.append(name)
            cells = [f'{n}×{per[n]}' for n in order] + ([f'{UNNAMED}×{unnamed}'] if unnamed else [])
            if sum(per.values()) + unnamed != got['different']:
                return bad_text(day, k)                     # 불변식: 적힌 개수의 합 == 다시 센 d
            lines.append(DIFF + ', '.join(cells))
    lines.append(GUIDE)
    text = '\n'.join(lines)
    return text if len(text) <= TEXT_MAX else bad_text(day, k)


def cap_text():
    return '\n'.join([CAP_HEAD, CAP_LINE, GUIDE])


def names_for(config_id, path=CONFIG_PATH):
    """설정 장부에서 그 판의 {desc_id: 짧은 이름} — 없거나 못 읽으면 {}(다름은 「이름 못 읽음」으로 센다)."""
    try:
        with open(path, encoding='utf-8') as fh:
            known = json.load(fh).get('known') or {}
        names = (known.get(config_id) or {}).get('names')
    except (OSError, ValueError, AttributeError):
        return {}
    return names if isinstance(names, dict) else {}


def text_for(obj, names=None):
    """결과 파일 객체 → 본문. 꼴이 아니면 「결과 형식 이상」(머리는 rid 날짜·시도 번호를 읽을 수 있을 때만)."""
    rid = obj.get('rid') if isinstance(obj, dict) else None
    day = rid[3:13] if isinstance(rid, str) and jev_bind.RID.fullmatch(rid) else None
    k = obj.get('attempt') if isinstance(obj, dict) and type(obj.get('attempt')) is int else None
    if day is None:
        return None
    if jev_bind.validate_result(obj):
        return bad_text(day, k)
    names = names_for(obj['config_id']) if names is None else names
    return attempt_text(day, k, obj, jev_bind.recount(obj['items']), names)


def kst_today(now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    return now.astimezone(KST).date().isoformat()


def attempt_id(obj, today_kst, r=None):
    rid = obj['rid']
    return f'{today_kst}:jev-list:{rid[3:13].replace("-", "")}-{obj["draft_sha"][:12]}-a{obj["attempt"]}' + \
        (f'-r{r}' if r else '')


def cap_id(today_kst):
    return f'{today_kst}:jev-list:{today_kst.replace("-", "")}-cap'


def resend_id(obj, prev_id, prev_http, n, today_kst, now=None):
    """다시 낼 때의 id. 앞 알림의 id 가 아직 Worker 의 날짜 창(오늘·어제 KST) 안이고 409 가 아니었으면 그 id 그대로
    (같은 본문 → Worker 가 200 으로 받는다 — 앞 제출이 실제로는 접수됐어도 두 통이 되지 않는다). 아니면 오늘 날짜로,
    409 뒤에는 판 번호(-r)를 올린다."""
    now = now or dt.datetime.now(dt.timezone.utc)
    yday = (now.astimezone(KST).date() - dt.timedelta(days=1)).isoformat()
    m = ID.fullmatch(prev_id or '')
    if m and prev_http != 409 and m.group(1) in (today_kst, yday) and prev_id.startswith(
            f'{m.group(1)}:jev-list:{obj["rid"][3:13].replace("-", "")}-{obj["draft_sha"][:12]}-a{obj["attempt"]}'):
        return prev_id
    return attempt_id(obj, today_kst, r=(n + 1) if prev_http == 409 else None)


def request_body(mid, date, text):
    return json.dumps({'format': 'digest-submit/1', 'id': mid, 'date': date, 'kind': 'jev-list', 'text': text},
                      ensure_ascii=False, separators=(',', ':'), sort_keys=True).encode('utf-8')


# ── 제출 ──────────────────────────────────────────────────────────────────

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise urllib.error.HTTPError(req.full_url, code, 'redirect refused', headers, fp)


def endpoint(base):
    """`ALERTS_WORKER_URL` → `https://<host>/digest` | None(https 가 아니거나 꼴이 이상)."""
    u = urllib.parse.urlsplit((base or '').strip())
    if u.scheme != 'https' or not u.hostname or u.username or u.password or u.query or u.fragment:
        return None
    return f'https://{u.netloc}{u.path.rstrip("/")}/digest'


# Cloudflare 가 파이썬 기본 User-Agent(Python-urllib)를 1010(403)으로 막는다 — 2026-11-22 첫 손 실행에서 실측.
USER_AGENT = 'fdo2a-jev-runner/1'


def http_post(url, body, key, timeout=TIMEOUT):
    """→ HTTP 상태 코드 | 0(전송 실패). 본문·헤더는 남기지 않는다."""
    opener = urllib.request.build_opener(_NoRedirect, urllib.request.HTTPSHandler(context=ssl.create_default_context()))
    req = urllib.request.Request(url, data=body, method='POST',
                                 headers={'Authorization': f'Bearer {key}', 'Content-Type': 'application/json',
                                          'User-Agent': USER_AGENT})
    try:
        with opener.open(req, timeout=timeout) as r:
            r.read(4096)
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except (urllib.error.URLError, OSError, http.client.HTTPException, ValueError):
        return 0


def submit(mid, date, text, env, post=http_post, sleep=time.sleep, log=print):
    """→ (outcome, http). 3번까지, 그 사이 5초·15초. 200·202 접수, 409·401 은 바로 실패."""
    key = (env.get('JEV_SUBMIT_KEY') or '').strip()
    url = endpoint(env.get('ALERTS_WORKER_URL'))
    if not key or url is None:
        log('notify: JEV_SUBMIT_KEY or ALERTS_WORKER_URL missing — not sent')
        return 'failed', 0
    body = request_body(mid, date, text)
    code = 0
    for i in range(TRIES):
        code = post(url, body, key)
        if code in (200, 202):
            log(f'notify: {mid} accepted ({code})')
            return 'accepted', code
        if code in (401, 409):
            log(f'notify: {mid} refused ({code}) — not retried')
            return 'failed', code
        log(f'notify: {mid} try {i + 1} got {code or "no response"}')
        if i < len(WAITS):
            sleep(WAITS[i])
    return 'failed', code


def notice(mid, text, outcome, code, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    return {'id': mid, 'sha256': hashlib.sha256(text.encode('utf-8')).hexdigest(), 'outcome': outcome,
            'http': code, 'at': now.strftime('%Y-%m-%dT%H:%M:%SZ')}


def validate_notice(obj):
    return (isinstance(obj, dict) and tuple(obj) == NOTICE_KEYS and isinstance(obj['id'], str)
            and ID.fullmatch(obj['id']) is not None and isinstance(obj['sha256'], str)
            and re.fullmatch(r'[0-9a-f]{64}', obj['sha256']) is not None and obj['outcome'] in OUTCOMES
            and type(obj['http']) is int and 0 <= obj['http'] <= 999 and isinstance(obj['at'], str)
            and re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z', obj['at']) is not None)


def _write_new(path, obj):
    with open(path, 'x', encoding='utf-8') as fh:
        fh.write(json.dumps(obj, ensure_ascii=False, indent=1) + '\n')


def send_attempt(obj, env, today_kst, post=http_post, sleep=time.sleep, log=print, prev=None, n=0, now=None):
    """시도 결과 하나 → 알림 기록. prev = (앞 id, 앞 http) — 다시 낼 때만."""
    text = text_for(obj)
    if text is None:
        return None
    mid = resend_id(obj, prev[0], prev[1], n, today_kst, now) if prev else attempt_id(obj, today_kst)
    outcome, code = submit(mid, today_kst, text, env, post, sleep, log)
    return notice(mid, text, outcome, code, now)


def main(argv=None, env=None, post=http_post, sleep=time.sleep, now=None, log=print, clock=time.monotonic):
    env = os.environ if env is None else env
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('attempt', 'batch'))
    ap.add_argument('--result')
    ap.add_argument('--out')
    ap.add_argument('--dir')
    ap.add_argument('--cap', default='0')
    a = ap.parse_args(argv)
    today = kst_today(now)
    if a.cmd == 'attempt':
        if not a.result or not a.out:
            return 2
        try:
            with open(a.result, encoding='utf-8') as fh:
                obj = json.load(fh)
        except (OSError, ValueError):
            log('notify: result file unreadable — nothing sent')
            return 2
        rec = send_attempt(obj, env, today, post, sleep, log, now=now)
        if rec is None:
            log('notify: result has no readable request id — nothing sent')
            return 2
        _write_new(a.out, rec)
        return 0
    if not a.dir:
        return 2
    start = clock()

    def room():
        return clock() - start + PER_MESSAGE_MAX <= BATCH_BUDGET

    if a.cap == '1':                       # 상한 안내가 먼저(한 달 한 번)
        submit(cap_id(today), today, cap_text(), env, post, sleep, log)
    try:
        with open(os.path.join(a.dir, 'list.json'), encoding='utf-8') as fh:
            entries = json.load(fh)
    except (OSError, ValueError):
        entries = []
    if not isinstance(entries, list):
        return 2
    for i, e in enumerate(entries):
        if not room():
            log(f'notify: time budget reached — resend {i} and later wait for the next run (not recorded)')
            break
        try:
            with open(os.path.join(a.dir, f'{i}.jev.json'), encoding='utf-8') as fh:
                obj = json.load(fh)
        except (OSError, ValueError):
            log(f'notify: resend {i} result unreadable — skipped')
            continue
        rec = send_attempt(obj, env, today, post, sleep, log, prev=(e.get('prev_id'), e.get('prev_http')),
                           n=int(e.get('n') or 1), now=now)
        if rec is not None:
            _write_new(os.path.join(a.dir, f'{i}.notice.json'), rec)
    return 0


if __name__ == '__main__':
    sys.exit(main())
