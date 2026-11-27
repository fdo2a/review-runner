#!/usr/bin/env python3
"""Jev 결과 알림 — 러너가 결과를 쓴 그 자리에서 알림 서버(Worker)에 한 통 낸다(설계 v7 §2·§3 + 알림 설계 v2 D·v3 §M·§O).

  jev_notify.py attempt --result FILE --out NOTICE [--draft DIR]   # 이번 시도의 첫 알림
  jev_notify.py batch --dir DIR [--cap 0|1]                         # 다시 내기(DIR/list.json) · 상한 안내

- **열쇠(`JEV_SUBMIT_KEY`)와 주소(`ALERTS_WORKER_URL`)는 이 스크립트를 부르는 notify 단계의 env 에만** 있다. 그 단계에는
  GitHub 토큰도 Jev 열쇠도 없다. 알림 기록은 지역 파일로만 쓰고, 다음 단계(GitHub 토큰)가 jev-results 에 올린다.
- **시도 결과는 kind `jev-data`** — 글이 아니라 Worker 가 글 보고서·초안 알림을 지을 자료(JSON 문자열을 `text` 에).
  Worker 는 받기만 하고(`stored`) 이것을 그대로 보내지 않는다. 꼴은 `data_obj` 머리의 설명.
  `sentence` 는 **Jev 가 본 그 초안**(`--draft DIR/post.html`, 다시 낼 때는 `DIR/<i>.post.html`)에서 뽑는다.
  초안의 sha256 이 결과의 `post_sha256` 과 다르거나 초안이 없으면 `sentence: null`(다른 판의 문장을 싣지 않는다).
- **월 상한 안내만 kind `jev-list`** 로 남는다(v3 §M — 길·id·본문 그대로).
- id = `<제출 날짜 KST>:jev-data:<글 날짜 8자리>-<draft_sha 앞 12>-a<k>[-r<N>]`, 상한 안내는
  `<제출 날짜>:jev-list:<오늘 8자리>-cap`.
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
import jev_marks  # noqa: E402
import jev_plan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, 'jev_config.json')
KST = dt.timezone(dt.timedelta(hours=9))
TIMEOUT = 10
TRIES = 3
WAITS = (5, 15)
PER_MESSAGE_MAX = TRIES * TIMEOUT + sum(WAITS)     # 한 통의 최악 50초
BATCH_BUDGET = 60       # notices 작업(2분) 안 — 새 한 통은 끝까지 가도 이 초를 넘지 않을 때만 시작한다. 남은 것은 다음 실행
TEXT_MAX = 1000                 # 코드포인트(계약 C2) — 상한 안내(jev-list)
DATA_MAX = 8000                 # jev-data 의 text 상한(v3 §O) — UTF-16 단위로 잰다(Worker 의 String.length, 코드포인트 이상)
DIFF_ROWS = 20                  # different[] 행 상한(v3 §O) — 넘는 수는 different_more
SENTENCE_CAPS = (jev_marks.SENTENCE_MAX, 150, 80, 0)      # 8,000 을 넘으면 문장 길이를 이 순서로 줄인다
# 알림 기록의 id — 이 판이 쓰는 것은 jev-data 시도 id 뿐(상한 안내는 기록하지 않는다)
ID = re.compile(r'(\d{4}-\d{2}-\d{2}):jev-data:(\d{8})-([0-9a-f]{12})-a([1-4])(?:-r([1-9]))?')
NOTICE_KEYS = ('id', 'sha256', 'outcome', 'http', 'at')
OUTCOMES = ('accepted', 'failed')

# ── 상한 안내(jev-list — 글자 그대로, v3 §M) ───────────────────────────────
GUIDE = ' · Jev 는 검증이 아니에요 — 다르다고 본 숫자는 사람이 확인할 후보예요. 이름표가 달린 숫자만 봐요.'
CAP_HEAD = 'Jev 대상 대조(검증 아님)'
CAP_LINE = ' · 이번 달 Jev 실행 상한에 닿아 다음 달 1일까지 Jev 를 묻지 않아요'


def cap_text():
    return '\n'.join([CAP_HEAD, CAP_LINE, GUIDE])


# ── 시도 자료(jev-data — 알림 설계 v2 D · v3 §M·§O) ────────────────────────
# text = 아래 객체의 JSON(키 순서 고정, 빈칸 없음, ensure_ascii=False). Worker 는 이것을 저장만 한다.
#   rid         str   us-YYYY-MM-DD-<12 hex>
#   draft_sha   str   40 hex — Jev 가 본 초안 커밋
#   attempt     int   1-4
#   final       bool  러너가 이 초안을 자동으로 더 묻지 않음(is_final)
#   status      str   ok | partial | failed | no_key | bad_input | bad_result(결과 파일 꼴이 아님)
#   counts      {same, different, unclear, error, no_desc, total: int} | null(bad_result)
#   different   [{n: int, ref: str, shown: str, name: str|null, sentence: str|null, p: float}] — 초안 순서, ≤ 20행
#   different_more  int  (있을 때만) 20행 또는 길이 상한을 넘어 빠진 다름 행 수
#   sentence_max    int  (있을 때만) 8,000자에 맞추려고 모든 문장을 이 글자 수(+「…」)로 줄였다. 0 이면 문장을 다 뺐다("")
# name = 설정 장부의 짧은 이름(없거나 꼴이 아니면 null). sentence = 그 초안에서 표식이 든 한 문장(HTML 없음),
# 초안이 없거나 해시가 다르면 null.
_NAME = re.compile(r'[가-힣A-Za-z0-9 %]{1,12}')
DATA_KEYS = ('rid', 'draft_sha', 'attempt', 'final', 'status', 'counts', 'different')
ROW_KEYS = ('n', 'ref', 'shown', 'name', 'sentence', 'p')
FINAL_STATUSES = frozenset({'ok', 'bad_input', 'bad_result'})


def is_final(status, attempt, rid):
    """러너가 이 (rid, draft_sha) 를 자동으로 다시 묻지 않으면 True — `jev_plan` 의 규칙에서 바로 읽는다.
    ok·bad_input·bad_result 는 끝. 4번째 시도는 끝. partial·failed·no_key 는 시도가 남았으면 다시 묻는다(`AUTO_RETRY`)
    — 단 자동 대상 날짜(`AUTO_FROM`) 앞 글은 자동으로 다시 묻지 않는다. 손 재실행(dispatch)은 셈에 넣지 않는다."""
    if status in FINAL_STATUSES or status not in jev_plan.AUTO_RETRY:
        return True
    if attempt >= jev_bind.MAX_ATTEMPTS:
        return True
    d = jev_bind.rid_date(rid)
    return d is None or d < jev_plan.AUTO_FROM


def names_for(config_id, path=CONFIG_PATH):
    """설정 장부에서 그 판의 {desc_id: 짧은 이름} — 없거나 못 읽으면 {}(name 은 null)."""
    try:
        with open(path, encoding='utf-8') as fh:
            known = json.load(fh).get('known') or {}
        names = (known.get(config_id) or {}).get('names')
    except (OSError, ValueError, AttributeError):
        return {}
    return names if isinstance(names, dict) else {}


def _key(obj):
    """id 를 짓는 데 쓰는 (rid, draft_sha, attempt) — 셋 다 꼴이 맞을 때만, 아니면 None."""
    if not isinstance(obj, dict):
        return None
    rid, sha, k = obj.get('rid'), obj.get('draft_sha'), obj.get('attempt')
    if not (isinstance(rid, str) and jev_bind.RID.fullmatch(rid) and isinstance(sha, str)
            and jev_bind.SHA.fullmatch(sha) and type(k) is int and 1 <= k <= jev_bind.MAX_ATTEMPTS):
        return None
    return rid, sha, k


def utf16_len(text):
    return len(text.encode('utf-16-le')) // 2


def _dumps(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':'))


def draft_parts(obj, post_html, rows):
    """그 초안이 Jev 가 본 판(sha256 == post_sha256)이면 {n: (앞, 숫자, 뒤)}, 아니면 None."""
    if not isinstance(post_html, bytes) or hashlib.sha256(post_html).hexdigest() != obj.get('post_sha256'):
        return None
    return jev_marks.sentence_parts(post_html, [it['n'] for it in rows])


def data_obj(obj, names=None, post_html=None):
    """결과 파일 객체 → jev-data 객체 | None(rid·draft_sha·attempt 를 못 읽으면 — 보내지 않는다).
    8,000자에 맞추기: ① different 20행까지 ② 넘으면 모든 문장을 SENTENCE_CAPS 순서로 같이 줄인다
    ③ 그래도 넘으면 뒤 행부터 뺀다. 빠진 행 수는 different_more, 줄인 문장 길이는 sentence_max 로 적는다."""
    key = _key(obj)
    if key is None:
        return None
    rid, sha, k = key
    head = {'rid': rid, 'draft_sha': sha, 'attempt': k}
    if jev_bind.validate_result(obj):
        return {**head, 'final': True, 'status': 'bad_result', 'counts': None, 'different': []}
    names = names_for(obj['config_id']) if names is None else names
    diff = [it for it in obj['items'] if it['choice'] == 'different']
    parts = draft_parts(obj, post_html, diff[:DIFF_ROWS])

    def row(it, cap):
        name = names.get(it['desc_id']) if isinstance(names, dict) else None
        sent = None
        if parts is not None:
            sent = jev_marks.clip(parts.get(it['n'], ('', it['shown'], '')), cap)
        return {'n': it['n'], 'ref': it['ref'], 'shown': it['shown'],
                'name': name if isinstance(name, str) and _NAME.fullmatch(name) else None,
                'sentence': sent, 'p': it['p']}

    base = {**head, 'final': is_final(obj['status'], k, rid), 'status': obj['status'],
            'counts': dict(obj['counts'])}
    keep = min(len(diff), DIFF_ROWS)
    while True:
        for cap in SENTENCE_CAPS:
            out = {**base, 'different': [row(it, cap) for it in diff[:keep]]}
            if len(diff) > keep:
                out['different_more'] = len(diff) - keep
            if cap != jev_marks.SENTENCE_MAX and parts is not None and keep:
                out['sentence_max'] = cap
            if utf16_len(_dumps(out)) <= DATA_MAX:
                return out
            if parts is None or not keep:
                break                                  # 줄일 문장이 없다 — 행을 뺀다
        if keep == 0:
            return out                                 # 머리만으로 넘는 일은 없다(꼴이 정해져 있다)
        keep -= 1


def text_for(obj, names=None, post_html=None):
    """결과 파일 객체 → jev-data 의 text(JSON 문자열) | None."""
    d = data_obj(obj, names, post_html)
    return None if d is None else _dumps(d)


def kst_today(now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    return now.astimezone(KST).date().isoformat()


def _attempt_stem(obj, day):
    return f'{day}:jev-data:{obj["rid"][3:13].replace("-", "")}-{obj["draft_sha"][:12]}-a{obj["attempt"]}'


def attempt_id(obj, today_kst, r=None):
    return _attempt_stem(obj, today_kst) + (f'-r{r}' if r else '')


def cap_id(today_kst):
    return f'{today_kst}:jev-list:{today_kst.replace("-", "")}-cap'


def resend_id(obj, prev_id, prev_http, n, today_kst, now=None):
    """다시 낼 때의 id. 앞 알림의 id 가 아직 Worker 의 날짜 창(오늘·어제 KST) 안이고 409 가 아니었으면 그 id 그대로
    (같은 본문 → Worker 가 200 으로 받는다 — 앞 제출이 실제로는 접수됐어도 두 통이 되지 않는다). 아니면 오늘 날짜로,
    409 뒤에는 판 번호(-r)를 올린다."""
    now = now or dt.datetime.now(dt.timezone.utc)
    yday = (now.astimezone(KST).date() - dt.timedelta(days=1)).isoformat()
    m = ID.fullmatch(prev_id or '')
    # 옛 kind(jev-list) 의 id 는 맞지 않는다 → 새 id(오늘 날짜)
    if m and prev_http != 409 and m.group(1) in (today_kst, yday) and \
            prev_id.split('-r')[0] == _attempt_stem(obj, m.group(1)):
        return prev_id
    return attempt_id(obj, today_kst, r=(n + 1) if prev_http == 409 else None)


KINDS = ('jev-data', 'jev-list')


def kind_of(mid):
    """id 의 둘째 칸이 kind — 상한 안내만 jev-list, 그 밖은 jev-data."""
    parts = (mid or '').split(':')
    return parts[1] if len(parts) > 2 and parts[1] in KINDS else 'jev-data'


def request_body(mid, date, text):
    return json.dumps({'format': 'digest-submit/1', 'id': mid, 'date': date, 'kind': kind_of(mid), 'text': text},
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


def _read_bytes(path):
    try:
        with open(path, 'rb') as fh:
            return fh.read()
    except OSError:
        return None


def _write_new(path, obj):
    with open(path, 'x', encoding='utf-8') as fh:
        fh.write(json.dumps(obj, ensure_ascii=False, indent=1) + '\n')


def send_attempt(obj, env, today_kst, post=http_post, sleep=time.sleep, log=print, prev=None, n=0, now=None,
                 post_html=None):
    """시도 결과 하나 → 알림 기록. prev = (앞 id, 앞 http) — 다시 낼 때만. post_html = Jev 가 본 초안 바이트."""
    text = text_for(obj, post_html=post_html)
    if text is None:
        return None
    mid = resend_id(obj, prev[0], prev[1], n, today_kst, now) if prev else attempt_id(obj, today_kst)
    # 요청 date 는 id 의 날짜 칸 — 어제 id 를 그대로 다시 낼 때 오늘 날짜를 넣으면 Worker 가 400 id 로 거절한다
    outcome, code = submit(mid, mid.split(':', 1)[0], text, env, post, sleep, log)
    return notice(mid, text, outcome, code, now)


def main(argv=None, env=None, post=http_post, sleep=time.sleep, now=None, log=print, clock=time.monotonic):
    env = os.environ if env is None else env
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('attempt', 'batch'))
    ap.add_argument('--result')
    ap.add_argument('--out')
    ap.add_argument('--dir')
    ap.add_argument('--draft', help='attempt: Jev 가 본 초안 묶음 폴더(post.html) — 다름 문장을 여기서 뽑는다')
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
        draft = _read_bytes(os.path.join(a.draft, 'post.html')) if a.draft else None
        rec = send_attempt(obj, env, today, post, sleep, log, now=now, post_html=draft)
        if rec is None:
            log('notify: result has no readable request id, draft sha or attempt — nothing sent')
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
                           n=int(e.get('n') or 1), now=now,
                           post_html=_read_bytes(os.path.join(a.dir, f'{i}.post.html')))
        if rec is not None:
            _write_new(os.path.join(a.dir, f'{i}.notice.json'), rec)
    return 0


if __name__ == '__main__':
    sys.exit(main())
