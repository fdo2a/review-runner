#!/usr/bin/env python3
"""Jev 숫자 대상 대조 한 시도 — 초안의 이름표마다 「문장이 이 숫자로 말하는 대상 == 이름표가 가리키는 칸」인지 묻는다.

설계: 공개 레포 계획의 Jev 숫자 대상 대조 v5 §2-4 + v6(로컬). 결과 파일 꼴은 계약 C1 — 키가 정확히 정해져 있다.

  jev_bind.py --rid RID --draft-sha SHA --attempt K --draft DIR --out FILE [--budget 330] [--today YYYY-MM-DD]

- **열쇠(`TYPESAFE_API_KEY`)는 이 스크립트를 부르는 한 단계의 env 에만 있다.** 이 스크립트는 하위 프로세스를 띄우지
  않고 열쇠를 찍지 않는다. 열쇠가 비었으면 `no_key`.
- `--draft` 는 앞 단계가 `contents/drafts/<rid>/<file>?ref=<draft_sha>` 로 받은 `manifest.json`·`post.html`.
  앞 단계가 404 를 보면 `absent` 파일을 남긴다 → `bad_input`(같은 초안은 다시 받아도 없다).
- 칸 설명은 러너의 고정 표 `bin/field_desc.json` 만 쓴다. 표에 없는 꼴은 `no_desc`(묻지 않음).
- 문맥(문장) 글자는 결과에 넣지 않는다.
- 결과를 쓰지 않고 끝나는 경우(종료 코드 ≠ 0): 입력 꼴이 아님 · rid 날짜가 오늘(UTC)보다 30일 넘게 앞 ·
  자기 config_id 가 `bin/jev_config.json` 의 known 에 없음 · 출력 파일이 이미 있음.

전송·응답 검사는 claim-shadow `shadow/jev.py` 의 사본(가져다 쓰지 않는다) + 모델 판이 요청 판과 다르면 그 묶음의
항목은 판정이 아니다(error). 어긋난 항목은 한 번만 다시 묻는다.
"""
import argparse
import datetime as dt
import hashlib
import http.client
import json
import math
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jev_marks  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DESC_PATH = os.path.join(HERE, 'field_desc.json')
CONFIG_PATH = os.path.join(HERE, 'jev_config.json')

RID = re.compile(r'^us-(\d{4}-\d{2}-\d{2})-[0-9a-f]{12}$')
SHA = re.compile(r'^[0-9a-f]{40}$')
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
MAX_AGE_DAYS = 30
MAX_ATTEMPTS = 4
FORMAT = 'jev-result/1'
CHOICES = ('same', 'different', 'unclear', 'error', 'no_desc')
STATUSES = ('ok', 'partial', 'failed', 'no_key', 'bad_input')
RESULT_KEYS = ('format', 'rid', 'draft_sha', 'post_sha256', 'marks_sha', 'attempt', 'config_id', 'model',
               'status', 'counts', 'items')
ITEM_KEYS = ('n', 'ref', 'shown', 'desc_id', 'choice', 'p')
COUNT_KEYS = ('same', 'different', 'unclear', 'error', 'no_desc', 'total')
REF_KEEP, SHOWN_KEEP = 200, 60      # 못 쓰는 표식의 긴 글자는 잘라 적는다(결과에 초안 글을 길게 싣지 않는다)

# ── Jev 전송(shadow/jev.py 사본) ───────────────────────────────────────────

JEV_URL = 'https://api.typesafe.ai/v1/systemone'
JEV_MODEL = 'jev-1.14.0'
TIMEOUT = 20
BATCH = 10
BUDGET_SECONDS = 330      # 작업 전체 8분(timeout-minutes) 안 — 받기·쓰기 단계 몫을 남기고 스스로 멈춘다

OPTIONS = ('same', 'different', 'unclear')
CRITERIA = {
    'same': ('The item (which index, security, maturity, currency pair, commodity, sector or indicator), the '
             'period or date, and the measure (level, change, rate of change, ratio, spread) that the context '
             'uses the 【 】 number for all match the field description.'),
    'different': ('At least one of the item, the period or date, or the measure that the context uses the 【 】 '
                  'number for differs from the field description.'),
    'unclear': 'The context alone is not enough to tell what the 【 】 number refers to.',
}
INSTRUCTIONS = (
    'state.items holds numeric mentions from a Korean market report, one per key. Each has context (the text '
    'around the mention; the number in question is wrapped in 【 】), number (the marked text) and field (a '
    'description of the data field the author tagged this number with). Decide whether the subject the context '
    'uses this number for is the same as the field: the item, the period or date, and the measure. Do not judge '
    'whether the value is correct, and ignore direction, causes and interpretation. Judge only state.items.')


class JevError(Exception):
    def __init__(self, kind):
        super().__init__(kind)
        self.kind = kind


class SchemaError(Exception):
    pass


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise JevError(f'http:{code}')


def _no_dup(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError('duplicate key')
        out[k] = v
    return out


def _no_const(name):
    raise ValueError('non-finite number')


class RawFloat(float):
    """JSON 숫자 — 원문 글자(`raw`)를 들고 다닌다(부호 검사용, codex 구현 5회 #8)."""
    raw = ''


class RawInt(int):
    raw = ''


def _raw_float(s):
    v = RawFloat(s)
    v.raw = s
    return v


def _raw_int(s):
    v = RawInt(s)
    v.raw = s
    return v


def decode(raw):
    """응답 바이트 → 객체. 같은 이름이 두 번 나오는 객체(뒤의 값이 앞의 값을 덮는다)와 NaN·Infinity 는 응답이
    아니다 — 묶음째 다시 묻는다(codex 구현 4회 #8). 숫자는 원문 글자를 단 채로 읽는다."""
    try:
        return json.loads(raw.decode('utf-8'), object_pairs_hook=_no_dup, parse_constant=_no_const,
                          parse_float=_raw_float, parse_int=_raw_int)
    except ValueError as e:
        raise JevError(f'transport:{type(e).__name__}') from None


def post(body, key, timeout=TIMEOUT):
    """공식 호스트 고정, 리다이렉트 거부, 열쇠는 헤더에만. 오류는 종류만 남긴다."""
    ctx = ssl.create_default_context()
    try:
        import certifi
        ctx.load_verify_locations(certifi.where())
    except ImportError:
        pass
    opener = urllib.request.build_opener(_NoRedirect, urllib.request.HTTPSHandler(context=ctx))
    req = urllib.request.Request(JEV_URL, data=json.dumps(body, ensure_ascii=False).encode('utf-8'),
                                 headers={'Authorization': f'Bearer {key}',
                                          'Content-Type': 'application/json'}, method='POST')
    try:
        with opener.open(req, timeout=timeout) as r:
            raw = r.read()
    except urllib.error.HTTPError as e:
        raise JevError(f'http:{e.code}') from None
    except (urllib.error.URLError, OSError, http.client.HTTPException) as e:
        raise JevError(f'transport:{type(e).__name__}') from None
    return decode(raw)


_MODEL_ID = re.compile(r'jev-\d{1,3}\.\d{1,3}\.\d{1,3}')


def response_model(resp):
    model = resp.get('model') if isinstance(resp, dict) else None
    return model if isinstance(model, str) and _MODEL_ID.fullmatch(model) else 'other'


def parse(resp, qname, options=OPTIONS, requested=JEV_MODEL):
    """한 질문의 답 → (choice, p). shadow `parse` 와 같은 검사(선택지·확률 합·argmax) + 모델 판 바뀜은 SchemaError."""
    if response_model(resp) != requested:
        raise SchemaError('drift')
    try:
        ans = resp['answers'][qname]
        choice, probs, conf = ans['choice'], ans['probabilities'], ans.get('confidence')
    except (KeyError, TypeError):
        raise SchemaError('shape') from None
    if not isinstance(ans, dict) or ans.get('type', 'choice') != 'choice':
        raise SchemaError('type')
    if choice not in options or not isinstance(probs, dict) or set(probs) != set(options):
        raise SchemaError('labels')
    # JSON 숫자만 — 참·거짓·글자·null 은 float() 가 받아 주더라도 판정이 아니다(codex 구현 3회 #8)
    if not isinstance(choice, str) or not all(isinstance(v, (int, float)) and not isinstance(v, bool)
                                              for v in list(probs.values()) + [conf]):
        raise SchemaError('numbers')
    probs = {k: float(v) for k, v in probs.items()}
    conf = float(conf)
    if not all(0 <= v <= 1 for v in probs.values()) or not 0 <= conf <= 1:
        raise SchemaError('range')
    if abs(sum(probs.values()) - 1) > 0.02:
        raise SchemaError('sum')
    if probs[choice] + 1e-9 < max(probs.values()):
        raise SchemaError('argmax')
    return choice, round(probs[choice], 4)


def check_batch(resp, qnames, requested=JEV_MODEL):
    """묶음 전체 검사 — 응답 모델이 요청 판이고, 답의 질문 이름 집합이 요청한 집합과 정확히 같아야 한다(빠짐·덧붙음
    없음). 어기면 묶음째 판정이 아니다(codex 구현 1회 #8 — 잘린·꼴이 다른 응답의 살아 있는 조각을 판정으로 세지 않는다)."""
    if response_model(resp) != requested:
        raise SchemaError('drift')
    answers = resp.get('answers') if isinstance(resp, dict) else None
    if not isinstance(answers, dict):
        raise SchemaError('answers')
    if set(answers) != set(qnames):
        raise SchemaError('answer set')
    for ans in answers.values():
        probs = ans.get('probabilities') if isinstance(ans, dict) else None
        vals = list(probs.values()) if isinstance(probs, dict) else []
        if isinstance(ans, dict) and 'confidence' in ans:
            vals.append(ans['confidence'])
        for v in vals:
            if negative(v):
                raise SchemaError('negative')


def negative(v):
    """음수 부호가 붙은 숫자 — 값이 음수이거나 -0.0(`-1e-999` 는 -0.0 으로 읽힌다)이거나 원문이 `-` 로 시작한다
    (codex 구현 5회 #8). 지수의 `-`(`1e-05`)는 부호가 아니다 — 작은 확률을 그렇게 적는 직렬화기가 흔하다."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return False
    return math.copysign(1.0, float(v)) < 0 or str(getattr(v, 'raw', '')).lstrip().startswith('-')


def question(qname, options=OPTIONS):
    return {'type': 'choice', 'instructions': INSTRUCTIONS + f' Answer for state.items.{qname} only.',
            'criteria': {o: CRITERIA[o] for o in options}}


def body(batch, model=JEV_MODEL):
    """batch = [(qname, {'context', 'number', 'field'})] (≤ BATCH). 요청·응답 꼴은 이 함수와 `parse` 에만 있다.
    가정: 한 요청에 이름 붙은 질문 여럿을 싣고, 답은 `answers[<질문 이름>]` 로 온다."""
    return {'model': model, 'state': {'items': {q: v for q, v in batch}},
            'questions': {q: question(q) for q, _ in batch}}


# ── 칸 설명 표 ──────────────────────────────────────────────────────────────

_SEG = re.compile(r'([^.\[\]]+)|\[([^\]]+)\]')
# 경로 전체의 문법: 이름, 그 뒤로 `.이름` 또는 `[고르기]` — 조각만 맞는 경로(짝 없는 괄호·빈 이름)는 꼴이 아니다
_PATH = re.compile(r'[^.\[\]]+(?:\.[^.\[\]]+|\[[^\[\]]+\])*')


def _key(s):
    """numsrc `facts._key` 와 같은 정규화 — 공백·& 를 빼고 대소문자 없이."""
    return re.sub(r'[\s&]', '', str(s)).casefold()


def canon(ref):
    """`별칭:경로[|abs][|lvl]` → 정규화한 열쇠 글자(표 찾기용). 꼴이 아니면 None."""
    base = ref.split('|', 1)[0]
    alias, sep, path = base.partition(':')
    if not sep or not alias or not path or not _PATH.fullmatch(path):
        return None                            # 맞는 조각만 주워 표의 다른 칸에 닿지 않게(codex 구현 3회 #9)
    out = ''
    for m in _SEG.finditer(path):
        name, sel = m.group(1), m.group(2)
        k = _key(name if name is not None else sel)
        if not k:
            return None                        # 정규화하면 사라지는 조각(`&`·공백뿐) — 조각이 빠진 채 다른 칸에 닿지 않게
        out += (('.' if out else '') + k) if name is not None else ('[' + k + ']')
    a = _key(alias)
    return f'{a}:{out}' if out and a else None


def load_desc(path=DESC_PATH):
    """→ (표 {정규화 열쇠: (desc_id, 짧은 이름, 설명 틀)}, 파일 바이트)."""
    with open(path, 'rb') as fh:
        raw = fh.read()
    spec = json.loads(raw.decode('utf-8'))
    if spec.get('format') != 'jev-field-desc/1':
        raise ValueError('field_desc format')
    table = {}

    def put(k, v):
        if k in table:
            raise ValueError(f'field_desc 열쇠 중복: {k}')
        table[k] = v

    for g in spec['groups']:
        alias, prefix, lst = g['alias'], g['prefix'], bool(g.get('list'))
        for akey, a in g['assets'].items():
            name = a.get('name') or g.get('name')
            for fld, tmpl in g['fields'].items():
                desc_id = f"{alias}:{prefix}.{a['id']}.{fld}"
                desc = tmpl.replace('{label}', a['label'])
                for sel in [akey] + list(a.get('keys') or []):
                    if lst:
                        k = f'{_key(alias)}:{_key(prefix)}[{_key(sel)}].{_key(fld)}'
                    else:
                        k = f'{_key(alias)}:{_key(prefix)}.{_key(sel)}.{_key(fld)}'
                    put(k, (desc_id, name, desc))
    for p, e in spec.get('paths', {}).items():
        put(canon(p), (e['desc_id'], e['name'], e['desc']))
    return table, raw


def names_of(table):
    """{desc_id: 짧은 이름} — 설정 장부의 `names` 와 같아야 한다."""
    return {d: n for d, n, _ in table.values()}


def lookup(ref, table, date):
    """→ (desc_id, 설명) | None. 설명의 {date} 는 글 날짜."""
    k = canon(ref)
    hit = table.get(k) if k else None
    if hit is None:
        return None
    return hit[0], hit[2].replace('{date}', date)


def config_id(desc_bytes, model=JEV_MODEL, options=OPTIONS):
    """모델·문구·선택지 순서·설명 표·표식 읽기 판의 해시 — 요청 전에 정해진다."""
    blob = json.dumps({'model': model, 'options': list(options), 'criteria': CRITERIA,
                       'instructions': INSTRUCTIONS, 'batch': BATCH,
                       'desc_sha256': hashlib.sha256(desc_bytes).hexdigest(),
                       'marks': jev_marks.MARKS_VERSION}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode('utf-8')).hexdigest()[:12]


# ── 묻기 ──────────────────────────────────────────────────────────────────

def ask_all(asks, key, post_fn=post, clock=time.monotonic, deadline=None, log=print):
    """asks = {n: {'context','number','field'}} → {n: (choice, p)}. 못 받은 n 은 빠진다(호출자가 error 로).

    두 바퀴: 첫 바퀴에서 어긋난 n(형식·판 바뀜·전송 실패)만 한 번 더 묻는다. 남은 시간이 한 요청 상한보다
    적으면 멈춘다. 401·403 이면 더 묻지 않는다."""
    got = {}
    todo = sorted(asks)
    halt = False
    for _round in (1, 2):
        failed = []
        for i in range(0, len(todo), BATCH):
            chunk = todo[i:i + BATCH]
            if not halt and deadline is not None and deadline - clock() < TIMEOUT:
                log('jev: time budget reached — the rest stay error')
                halt = True
            if halt:
                failed.extend(chunk)
                continue
            batch = [(f'q{j}', asks[n]) for j, n in enumerate(chunk)]
            try:
                resp = post_fn(body(batch), key, TIMEOUT)
            except JevError as e:
                log(f'jev: request failed ({e.kind}) for {len(chunk)} items')
                failed.extend(chunk)
                if e.kind in ('http:401', 'http:403'):
                    halt = True
                continue
            try:
                check_batch(resp, [q for q, _ in batch])
            except SchemaError as e:
                log(f'jev: batch of {len(chunk)} not judged ({e})')
                failed.extend(chunk)
                continue
            for (q, _), n in zip(batch, chunk):
                try:
                    got[n] = parse(resp, q)
                except SchemaError as e:
                    log(f'jev: item {n} not judged ({e})')
                    failed.append(n)
        todo = failed
        if not todo or halt:
            break
    return got


# ── 결과 ──────────────────────────────────────────────────────────────────

def recount(items):
    c = {k: 0 for k in COUNT_KEYS}
    for it in items:
        c[it['choice']] += 1
    c['total'] = len(items)
    return c


def status_of(items, no_key=False):
    c = recount(items)
    if no_key:
        return 'no_key'
    if c['error'] == 0:
        return 'ok'
    if c['same'] + c['different'] + c['unclear'] == 0:
        return 'failed'
    return 'partial'


def result(rid, sha, attempt, cid, post_sha, items, status):
    return {'format': FORMAT, 'rid': rid, 'draft_sha': sha, 'post_sha256': post_sha,
            'marks_sha': jev_marks.marks_sha(items), 'attempt': attempt, 'config_id': cid, 'model': JEV_MODEL,
            'status': status, 'counts': recount(items), 'items': items}


def validate_result(obj):
    """C1 꼴 검사 → 어긋난 이유 목록(비었으면 맞음). 쓰기 단계와 시험이 같이 쓴다."""
    bad = []
    if not isinstance(obj, dict) or tuple(obj) != RESULT_KEYS:
        return ['keys']
    if obj['format'] != FORMAT:
        bad.append('format')
    if not (isinstance(obj['rid'], str) and RID.fullmatch(obj['rid'])):
        bad.append('rid')
    if not (isinstance(obj['draft_sha'], str) and SHA.fullmatch(obj['draft_sha'])):
        bad.append('draft_sha')
    for k in ('post_sha256', 'marks_sha'):
        if not (isinstance(obj[k], str) and re.fullmatch(r'[0-9a-f]{64}', obj[k])):
            bad.append(k)
    if not (type(obj['attempt']) is int and 1 <= obj['attempt'] <= MAX_ATTEMPTS):
        bad.append('attempt')
    if not (isinstance(obj['config_id'], str) and re.fullmatch(r'[0-9a-f]{12}', obj['config_id'])):
        bad.append('config_id')
    if not isinstance(obj['model'], str):
        bad.append('model')
    if obj['status'] not in STATUSES:
        bad.append('status')
    items = obj['items']
    if not isinstance(items, list):
        return bad + ['items']
    if any(not isinstance(it, dict) or it.get('choice') not in CHOICES for it in items):
        return bad + ['choice']
    for i, it in enumerate(items):
        if not isinstance(it, dict) or tuple(it) != ITEM_KEYS:
            return bad + [f'item {i} keys']
        if type(it['n']) is not int or it['n'] != i:
            bad.append(f'item {i} n')
        if not isinstance(it['ref'], str) or not isinstance(it['shown'], str):
            bad.append(f'item {i} text')
        if it['choice'] == 'no_desc' and (it['desc_id'] is not None or it['p'] is not None):
            bad.append(f'item {i} no_desc')
        if it['choice'] == 'error' and it['p'] is not None:
            bad.append(f'item {i} error p')
        if it['choice'] in OPTIONS:
            if not isinstance(it['desc_id'], str) or not isinstance(it['p'], float):
                bad.append(f'item {i} judged')
        if it['desc_id'] is not None and not isinstance(it['desc_id'], str):
            bad.append(f'item {i} desc_id')
    counts = obj['counts']
    if not isinstance(counts, dict) or tuple(counts) != COUNT_KEYS:
        bad.append('counts keys')
    elif counts != recount(items):
        bad.append('counts')
    if obj['status'] == 'bad_input' and items:
        bad.append('bad_input items')
    if not bad and obj['marks_sha'] != jev_marks.marks_sha(items):
        bad.append('marks_sha')
    if not bad and obj['status'] not in ('bad_input', 'no_key') and obj['status'] != status_of(items):
        bad.append('status rule')
    return bad


def result_path(rid, sha, attempt):
    return f'results/{rid}.{sha[:12]}.a{attempt}.jev.json'


def rid_date(rid):
    m = RID.fullmatch(rid or '')
    if not m:
        return None
    try:
        return dt.date.fromisoformat(m.group(1))
    except ValueError:
        return None


def too_old(rid, today):
    d = rid_date(rid)
    return d is None or (today - d).days > MAX_AGE_DAYS


def _sha256(b):
    return hashlib.sha256(b).hexdigest()


def build(rid, sha, attempt, draft_dir, key, table, cid, post_fn=post, clock=time.monotonic, deadline=None,
          log=print):
    """→ 결과 사전(C1)."""
    def bad_input(post_sha, why):
        log(f'jev: bad_input — {why}')
        return result(rid, sha, attempt, cid, post_sha, [], 'bad_input')

    post_bytes = b''
    try:
        with open(os.path.join(draft_dir, 'post.html'), 'rb') as fh:
            post_bytes = fh.read()
    except OSError:
        pass
    post_sha = _sha256(post_bytes)
    if os.path.exists(os.path.join(draft_dir, 'absent')):
        return bad_input(post_sha, 'the draft bundle is not at that commit (404)')
    try:
        with open(os.path.join(draft_dir, 'manifest.json'), encoding='utf-8') as fh:
            manifest = json.load(fh)
    except (OSError, ValueError):
        return bad_input(post_sha, 'manifest unreadable')
    if not isinstance(manifest, dict) or manifest.get('request_id') != rid:
        return bad_input(post_sha, 'manifest request_id differs')
    files = manifest.get('files')
    if not isinstance(files, dict) or files.get('post.html') != post_sha:
        return bad_input(post_sha, 'post.html hash differs from manifest')
    date = manifest.get('date')
    if not (isinstance(date, str) and DATE.fullmatch(date)) or date != rid[3:13]:
        return bad_input(post_sha, 'manifest date missing or not the rid date')
    marks = jev_marks.read_marks(post_bytes)
    if len(marks) > jev_marks.MAX_MARKS:
        return bad_input(post_sha, f'{len(marks)} marks > {jev_marks.MAX_MARKS}')

    items, asks = [], {}
    for m in marks:
        hit = lookup(m['ref'], table, date) if jev_marks.ref_ok(m['ref']) else None
        it = {'n': m['n'], 'ref': m['ref'][:REF_KEEP], 'shown': m['shown'][:SHOWN_KEEP],
              'desc_id': hit[0] if hit else None, 'choice': 'error', 'p': None}
        if m['bad']:
            pass                                    # 못 쓰는 표식 — 묻지 않고 error(N 에 든다)
        elif hit is None:
            it['choice'] = 'no_desc'
        else:
            asks[m['n']] = {'context': m['context'], 'number': m['shown'], 'field': hit[1]}
        items.append(it)
    if not key:
        return result(rid, sha, attempt, cid, post_sha, items, 'no_key')
    got = ask_all(asks, key, post_fn=post_fn, clock=clock, deadline=deadline, log=log) if asks else {}
    for it in items:
        if it['n'] in got:
            it['choice'], it['p'] = got[it['n']]
    return result(rid, sha, attempt, cid, post_sha, items, status_of(items))


def dumps(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1) + '\n'


def main(argv=None, env=None, post_fn=post, clock=time.monotonic, today=None, log=print):
    env = os.environ if env is None else env
    start = clock()
    ap = argparse.ArgumentParser()
    ap.add_argument('--rid', required=True)
    ap.add_argument('--draft-sha', required=True)
    ap.add_argument('--attempt', required=True)
    ap.add_argument('--draft', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--desc', default=DESC_PATH)
    ap.add_argument('--config', default=CONFIG_PATH)
    ap.add_argument('--budget', type=float, default=BUDGET_SECONDS)
    ap.add_argument('--today', default=None, help='UTC 날짜(시험용)')
    a = ap.parse_args(argv)
    if not RID.fullmatch(a.rid) or not SHA.fullmatch(a.draft_sha) or not re.fullmatch(r'[1-4]', a.attempt):
        log('jev: bad inputs — nothing written')
        return 2
    today = today or (dt.date.fromisoformat(a.today) if a.today else dt.datetime.now(dt.timezone.utc).date())
    if too_old(a.rid, today):
        log(f'jev: {a.rid} is more than {MAX_AGE_DAYS} days old (UTC) — nothing written')
        return 3
    table, raw = load_desc(a.desc)
    cid = config_id(raw)
    with open(a.config, encoding='utf-8') as fh:
        known = json.load(fh).get('known') or {}
    if cid not in known:
        log(f'jev: config {cid} is not in jev_config.json known — nothing written')
        return 4
    if os.path.exists(a.out):
        log('jev: output already exists — nothing written')
        return 5
    key = (env.get('TYPESAFE_API_KEY') or '').strip()
    res = build(a.rid, a.draft_sha, int(a.attempt), a.draft, key, table, cid, post_fn=post_fn, clock=clock,
                deadline=start + a.budget, log=log)
    why = validate_result(res)
    if why:
        log(f'jev: result failed its own check ({", ".join(why)}) — nothing written')
        return 6
    with open(a.out, 'x', encoding='utf-8') as fh:
        fh.write(dumps(res))
    c = res['counts']
    log(f"jev: {res['status']} — total {c['total']}, different {c['different']}, error {c['error']}, "
        f"no_desc {c['no_desc']}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
