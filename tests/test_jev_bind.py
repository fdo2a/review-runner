import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))
from jev_fakes import FakeJev, answer  # noqa: E402
import jev_bind as B  # noqa: E402

RID = 'us-2026-11-24-0123456789ab'
SHA = 'c' * 40
TODAY = dt.date(2026, 11, 24)
HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, '..', 'bin')
NAME = re.compile(r'^[가-힣A-Za-z0-9 %]{1,12}$')

POST = ('<html><body><h2>채권</h2>'
        '<p>2년물 금리는 <span data-ref="md:yields.2Y.level">4.21%</span>로 마감했다.</p>'
        '<p>S&amp;P 500 은 <span data-ref="md:indices.SP500.pct|abs">1.2%</span> 내렸다.</p>'
        '<p>계산 <span data-ref="dv:diff(md:yields.10Y.level,md:yields.2Y.level)">70bp</span>.</p>'
        '<p>틀린 표식 <span data-ref="Bad Ref">3</span>.</p>'
        '</body></html>')


def draft(tmp, post=POST, rid=RID, date=None, files=None):
    d = tmp / 'draft'
    d.mkdir(exist_ok=True)
    pb = post.encode() if isinstance(post, str) else post
    (d / 'post.html').write_bytes(pb)
    man = {'request_id': rid, 'section': 'us', 'date': date or rid[3:13],
           'files': files if files is not None else {'post.html': hashlib.sha256(pb).hexdigest(),
                                                     'prompt.txt': 'x' * 64}}
    (d / 'manifest.json').write_text(json.dumps(man))
    return d


def run(tmp, jev=None, key='k-test', argv_extra=(), post=POST, d=None, clock=None, today=TODAY, logs=None):
    d = d or draft(tmp, post)
    out = tmp / 'out.json'
    if out.exists():
        out.unlink()
    jev = jev or FakeJev()
    code = B.main(['--rid', RID, '--draft-sha', SHA, '--attempt', '1', '--draft', str(d), '--out', str(out),
                   *argv_extra], env={'TYPESAFE_API_KEY': key}, post_fn=jev,
                  clock=clock or (lambda: 0.0), today=today, log=(logs.append if logs is not None else print))
    res = json.loads(out.read_text()) if out.exists() else None
    return code, res, jev


# ── C1 꼴 ────────────────────────────────────────────────────────────────

def test_c1_shape_exactly(tmp_path):
    code, res, jev = run(tmp_path)
    assert code == 0
    assert list(res) == ['format', 'rid', 'draft_sha', 'post_sha256', 'marks_sha', 'attempt', 'config_id', 'model',
                         'status', 'counts', 'items']
    assert res['format'] == 'jev-result/1' and res['rid'] == RID and res['draft_sha'] == SHA
    assert re.fullmatch(r'[0-9a-f]{64}', res['post_sha256']) and re.fullmatch(r'[0-9a-f]{64}', res['marks_sha'])
    assert res['post_sha256'] == hashlib.sha256(POST.encode()).hexdigest()
    assert res['attempt'] == 1 and type(res['attempt']) is int
    assert re.fullmatch(r'[0-9a-f]{12}', res['config_id']) and res['model'] == B.JEV_MODEL
    assert list(res['counts']) == ['same', 'different', 'unclear', 'error', 'no_desc', 'total']
    for it in res['items']:
        assert list(it) == ['n', 'ref', 'shown', 'desc_id', 'choice', 'p']
    assert B.validate_result(res) == []
    assert [it['choice'] for it in res['items']] == ['same', 'same', 'no_desc', 'error']
    assert res['items'][2]['desc_id'] is None and res['items'][2]['p'] is None
    assert res['items'][3]['desc_id'] is None and res['items'][3]['p'] is None
    assert isinstance(res['items'][0]['p'], float) and res['items'][0]['desc_id'] == 'md:yields.2y.level'
    assert res['status'] == 'partial'          # 못 쓰는 표식이 error 로 남는다


def test_n_continuity_and_counts_equal_recount(tmp_path):
    _code, res, _ = run(tmp_path)
    assert [it['n'] for it in res['items']] == list(range(len(res['items'])))
    c = {k: 0 for k in B.COUNT_KEYS}
    for it in res['items']:
        c[it['choice']] += 1
    c['total'] = len(res['items'])
    assert res['counts'] == c
    assert sum(res['counts'][k] for k in ('same', 'different', 'unclear', 'error', 'no_desc')) == c['total']


def test_no_context_text_in_output(tmp_path):
    _code, res, jev = run(tmp_path)
    blob = json.dumps(res, ensure_ascii=False)
    assert '마감했다' not in blob and '내렸다' not in blob and '【' not in blob
    # 문맥은 Jev 에만 간다
    sent = json.dumps(jev.requests[0][0], ensure_ascii=False)
    assert '2년물 금리는 【4.21%】로 마감했다.' in sent


def test_marks_sha_matches_items(tmp_path):
    import jev_marks
    _code, res, _ = run(tmp_path)
    assert res['marks_sha'] == jev_marks.marks_sha(res['items'])


def test_validate_rejects_broken_results(tmp_path):
    _code, res, _ = run(tmp_path)
    for mut in (lambda r: r['counts'].update(different=r['counts']['different'] + 1),
                lambda r: r['items'][0].update(n=5),
                lambda r: r['items'][0].update(choice='maybe'),
                lambda r: r.update(extra=1),
                lambda r: r['items'][1].update(p=None),
                lambda r: r.update(status='ok')):
        bad = json.loads(json.dumps(res))
        mut(bad)
        assert B.validate_result(bad), mut


# ── 묻기 ─────────────────────────────────────────────────────────────────

def test_no_desc_is_not_asked_and_bad_marks_are_error(tmp_path):
    _code, res, jev = run(tmp_path)
    (body, key), = jev.requests
    assert key == 'k-test'
    fields = [v['field'] for v in body['state']['items'].values()]
    assert len(fields) == 2
    assert all('dv:' not in json.dumps(v) for v in body['state']['items'].values())
    assert res['counts']['no_desc'] == 1 and res['counts']['error'] == 1


def test_question_shape_and_options():
    q = B.question('q0')
    assert q['type'] == 'choice' and list(q['criteria']) == ['same', 'different', 'unclear']


def test_at_most_10_per_request(tmp_path):
    post = '<p>' + ''.join(f'<span data-ref="md:yields.10Y.level">{i}%</span> ' for i in range(23)) + '</p>'
    _code, res, jev = run(tmp_path, post=post)
    assert [len(b['questions']) for b, _ in jev.requests] == [10, 10, 3]
    assert res['status'] == 'ok' and res['counts']['same'] == 23


def test_drift_is_error_then_retried_once(tmp_path):
    jev = FakeJev(model='jev-1.15.0')
    _code, res, _ = run(tmp_path, jev=jev)
    assert len(jev.requests) == 2                  # 첫 바퀴 + 한 번 다시
    assert [it['choice'] for it in res['items'][:2]] == ['error', 'error']
    assert all(it['p'] is None for it in res['items'][:2])
    assert res['status'] == 'failed'


def test_drift_only_on_first_round_is_recovered(tmp_path):
    jev = FakeJev(model=lambda i: 'jev-9.9.9' if i == 1 else 'jev-1.14.0')
    _code, res, _ = run(tmp_path, jev=jev)
    assert [it['choice'] for it in res['items'][:2]] == ['same', 'same']


def test_bad_answers_are_error_and_only_they_are_retried(tmp_path):
    seen = []

    def decide(body, q):
        seen.append(q)
        num = body['state']['items'][q]['number']
        if num == '4.21%':
            return answer('different', {'same': 0.5, 'different': 0.2, 'unclear': 0.3})   # argmax 어긋남
        return answer('different')

    jev = FakeJev(decide=decide)
    _code, res, _ = run(tmp_path, jev=jev)
    assert len(jev.requests) == 2 and len(jev.requests[1][0]['questions']) == 1
    assert res['items'][0]['choice'] == 'error' and res['items'][1]['choice'] == 'different'
    assert res['status'] == 'partial'


@pytest.mark.parametrize('ans', [
    {'type': 'choice', 'choice': 'yes', 'probabilities': {'same': 1, 'different': 0, 'unclear': 0}, 'confidence': 1},
    {'type': 'choice', 'choice': 'same', 'probabilities': {'same': 0.5, 'different': 0.2, 'unclear': 0.1},
     'confidence': 0.5},
    {'type': 'choice', 'choice': 'same', 'probabilities': {'same': 1.0}, 'confidence': 1},
    {'type': 'text', 'choice': 'same', 'probabilities': {'same': 1, 'different': 0, 'unclear': 0}, 'confidence': 1},
    # 숫자가 아닌 확률·확신도(codex 구현 3회 #8) — 참·거짓, 글자, null 은 float() 가 받아 주더라도 판정이 아니다
    {'type': 'choice', 'choice': 'different', 'probabilities': {'same': False, 'different': True, 'unclear': False},
     'confidence': 1},
    {'type': 'choice', 'choice': 'same', 'probabilities': {'same': '1', 'different': '0', 'unclear': '0'},
     'confidence': 1},
    {'type': 'choice', 'choice': 'same', 'probabilities': {'same': 1, 'different': 0, 'unclear': 0}, 'confidence': True},
    {'type': 'choice', 'choice': 'same', 'probabilities': {'same': 1, 'different': 0, 'unclear': 0}, 'confidence': '1'},
    {'type': 'choice', 'choice': 'same', 'probabilities': {'same': 1, 'different': 0, 'unclear': 0}, 'confidence': None},
    {'type': 'choice', 'choice': 'same', 'probabilities': {'same': float('nan'), 'different': 0, 'unclear': 0},
     'confidence': 1},
    {'type': 'choice', 'choice': ['same'], 'probabilities': {'same': 1, 'different': 0, 'unclear': 0}, 'confidence': 1},
    None,
])
def test_parse_rejects_off_answers(ans):
    resp = {'model': B.JEV_MODEL, 'answers': {} if ans is None else {'q0': ans}}
    with pytest.raises(B.SchemaError):
        B.parse(resp, 'q0')


def test_parse_drift_and_ok():
    good = {'model': B.JEV_MODEL, 'answers': {'q0': answer('unclear')}}
    assert B.parse(good, 'q0') == ('unclear', 0.9)
    with pytest.raises(B.SchemaError):
        B.parse(dict(good, model='jev-1.14.1'), 'q0')
    with pytest.raises(B.SchemaError):
        B.parse(dict(good, model=None), 'q0')


def test_transport_failure_is_error_and_401_stops(tmp_path):
    jev = FakeJev(raise_kind='http:401')
    _code, res, _ = run(tmp_path, jev=jev)
    assert len(jev.requests) == 1
    assert res['status'] == 'failed' and res['counts']['error'] == 3


def test_time_budget_stops_and_fills_error(tmp_path):
    post = '<p>' + ''.join(f'<span data-ref="md:yields.10Y.level">{i}%</span> ' for i in range(30)) + '</p>'
    t = {'now': 0.0}

    def clock():
        return t['now']

    def decide(body, q):
        return answer('same')

    class Slow(FakeJev):
        def __call__(self, body, key, timeout):
            t['now'] += 200.0
            return super().__call__(body, key, timeout)

    jev = Slow(decide=decide)
    _code, res, _ = run(tmp_path, jev=jev, post=post, clock=clock)
    # 330초 예산: 0초에 1번, 200초에 2번(남은 130 ≥ 20), 400초에는 멈춤
    assert len(jev.requests) == 2
    assert res['counts']['same'] == 20 and res['counts']['error'] == 10
    assert res['status'] == 'partial'


def test_default_budget_fits_the_job_timeout():
    assert B.BUDGET_SECONDS + B.TIMEOUT < 8 * 60 - 60


# ── 상태 ─────────────────────────────────────────────────────────────────

def test_no_key(tmp_path):
    code, res, jev = run(tmp_path, key='  ')
    assert code == 0 and jev.requests == []
    assert res['status'] == 'no_key'
    assert [it['choice'] for it in res['items']] == ['error', 'error', 'no_desc', 'error']
    assert B.validate_result(res) == []


def test_all_answered_is_ok(tmp_path):
    post = '<p><span data-ref="md:yields.2Y.level">4.2%</span> <span data-ref="md:zz.unknown">1</span></p>'
    _code, res, _ = run(tmp_path, post=post)
    assert res['status'] == 'ok' and res['counts'] == {'same': 1, 'different': 0, 'unclear': 0, 'error': 0,
                                                       'no_desc': 1, 'total': 2}


def test_no_marks_is_ok_with_zero_items(tmp_path):
    _code, res, jev = run(tmp_path, post='<p>숫자 없음</p>')
    assert res['status'] == 'ok' and res['items'] == [] and jev.requests == []


def test_more_than_400_marks_is_bad_input(tmp_path):
    post = '<p>' + '<span data-ref="md:yields.2Y.level">1</span>' * 401 + '</p>'
    _code, res, jev = run(tmp_path, post=post)
    assert res['status'] == 'bad_input' and res['items'] == [] and jev.requests == []
    assert res['counts'] == {k: 0 for k in B.COUNT_KEYS}
    assert B.validate_result(res) == []


@pytest.mark.parametrize('kind', ['absent', 'rid', 'hash', 'date', 'garbage'])
def test_bad_bundles_are_bad_input(tmp_path, kind):
    if kind == 'absent':
        d = draft(tmp_path)
        (d / 'absent').write_text('manifest.json\n')
        (d / 'manifest.json').unlink()
    elif kind == 'rid':
        d = draft(tmp_path, rid='us-2026-11-24-ffffffffffff')
    elif kind == 'hash':
        d = draft(tmp_path, files={'post.html': '0' * 64})
    elif kind == 'date':
        d = draft(tmp_path, date='2026-11-23')
    else:
        d = draft(tmp_path)
        (d / 'manifest.json').write_text('{not json')
    code, res, jev = run(tmp_path, d=d)
    assert code == 0 and res['status'] == 'bad_input' and jev.requests == []
    assert B.validate_result(res) == []


# ── 쓰지 않고 끝나는 경우 ─────────────────────────────────────────────────

def test_too_old_writes_nothing(tmp_path):
    code, res, jev = run(tmp_path, today=dt.date(2026, 12, 25))
    assert code == 3 and res is None and jev.requests == []
    code, res, _ = run(tmp_path, today=dt.date(2026, 12, 24))       # 30일째는 아직 된다
    assert code == 0 and res is not None


def test_unknown_config_writes_nothing(tmp_path):
    cfg = tmp_path / 'cfg.json'
    cfg.write_text(json.dumps({'current': 'aaaaaaaaaaaa', 'known': {'aaaaaaaaaaaa': {'names': {}}}}))
    code, res, jev = run(tmp_path, argv_extra=('--config', str(cfg)))
    assert code == 4 and res is None and jev.requests == []


def test_bad_inputs_write_nothing(tmp_path):
    d = draft(tmp_path)
    for rid, sha, k in (('kr-2026-11-24-0123456789ab', SHA, '1'), (RID, 'C' * 40, '1'), (RID, SHA, '5')):
        out = tmp_path / 'o.json'
        code = B.main(['--rid', rid, '--draft-sha', sha, '--attempt', k, '--draft', str(d), '--out', str(out)],
                      env={'TYPESAFE_API_KEY': 'k'}, post_fn=FakeJev(), today=TODAY, log=lambda *_: None)
        assert code == 2 and not out.exists()


def test_existing_output_is_not_overwritten(tmp_path):
    d = draft(tmp_path)
    out = tmp_path / 'out.json'
    out.write_text('old')
    code = B.main(['--rid', RID, '--draft-sha', SHA, '--attempt', '1', '--draft', str(d), '--out', str(out)],
                  env={'TYPESAFE_API_KEY': 'k'}, post_fn=FakeJev(), today=TODAY, log=lambda *_: None)
    assert code == 5 and out.read_text() == 'old'


def test_key_is_never_printed(tmp_path):
    logs = []
    run(tmp_path, key='SECRET-KEY-VALUE', logs=logs)
    assert not any('SECRET-KEY-VALUE' in str(x) for x in logs)


# ── 설명 표·설정 장부 ──────────────────────────────────────────────────────

def test_lookup_normalises_like_numsrc():
    table, _ = B.load_desc()
    for ref in ('md:indices.SP500.pct', 'md:indices.S&P500.pct|abs', 'md:indices.sp500.PCT|lvl'):
        assert B.lookup(ref, table, '2026-11-24')[0] == 'md:indices.sp500.pct', ref
    assert B.lookup('md:indices[SP500].pct', table, 'd') is None     # 사전에 목록 고르기 — numsrc 도 칸 없음
    assert B.lookup('mm:indicators[UNRATE].actual', table, 'd')[0] == 'mm:indicators.unrate.actual'
    assert B.lookup('mm:indicators[UnemploymentRate].actual', table, 'd')[0] == 'mm:indicators.unrate.actual'
    assert B.lookup('md:yields.2Y.level', table, 'd')[0] != B.lookup('md:yields.10Y.level', table, 'd')[0]
    for ref in ('dv:diff(md:a,md:b)', 'md:indices.SP500.foo', 'zz:indices.SP500.last', 'md:memory.Micron.pct',
                'cal:x.y', 'lq:a.b'):
        assert B.lookup(ref, table, 'd') is None, ref
    did, desc = B.lookup('md:yields.10Y.bp', table, '2026-11-24')
    assert '10년물' in desc and '2026-11-24' in desc and 'bp' in desc


def test_short_names_obey_the_contract():
    table, _ = B.load_desc()
    names = B.names_of(table)
    assert all(NAME.match(n) for n in names.values()), [n for n in names.values() if not NAME.match(n)]
    assert len(set(names.values())) <= 30
    # desc_id 하나에 이름 하나
    seen = {}
    for did, name, _ in table.values():
        assert seen.setdefault(did, name) == name
    # 설명은 표의 고정 글자로만 — 남은 자리 표시는 {date} 하나
    for _did, _n, desc in table.values():
        assert '{label}' not in desc and set(re.findall(r'\{[a-z_]+\}', desc)) <= {'{date}'}


def test_maturities_have_distinct_names():
    table, _ = B.load_desc()
    names = B.names_of(table)
    got = {names[f'md:yields.{m}.level'] for m in ('2y', '5y', '10y', '30y')}
    assert len(got) == 4


def test_config_current_is_known_and_matches_this_code():
    with open(os.path.join(BIN, 'jev_config.json'), encoding='utf-8') as fh:
        cfg = json.load(fh)
    assert set(cfg) == {'current', 'known'}
    table, raw = B.load_desc()
    assert cfg['current'] == B.config_id(raw)
    assert cfg['current'] in cfg['known']
    names = cfg['known'][cfg['current']]['names']
    assert names == B.names_of(table)
    for entry in cfg['known'].values():
        assert set(entry) == {'names'}
        assert all(NAME.match(n) for n in entry['names'].values())
        assert len(set(entry['names'].values())) <= 30


def test_config_known_is_append_only():
    repo = os.path.join(HERE, '..')
    got = subprocess.run(['git', '-C', repo, 'show', 'origin/main:bin/jev_config.json'], capture_output=True,
                         text=True)
    if got.returncode:
        pytest.skip('no jev_config.json on origin/main yet')
    old = json.loads(got.stdout)['known']
    with open(os.path.join(BIN, 'jev_config.json'), encoding='utf-8') as fh:
        new = json.load(fh)['known']
    for cid, entry in old.items():
        assert new.get(cid) == entry, cid


def test_config_id_changes_with_the_table():
    _t, raw = B.load_desc()
    assert B.config_id(raw) != B.config_id(raw + b' ')
    assert B.config_id(raw) != B.config_id(raw, model='jev-1.15.0')
    assert B.config_id(raw) != B.config_id(raw, options=('different', 'same', 'unclear'))


# ── 묶음 단위 응답 검사(codex 구현 1회 #8) ──────────────────────────────────

def _many(n):
    return '<p>' + ''.join(f'<span data-ref="md:yields.10Y.level">{i}%</span> ' for i in range(n)) + '</p>'


def test_partial_answer_set_makes_the_whole_batch_error_after_retry(tmp_path):
    jev = FakeJev(decide=lambda body, q: answer('same') if q == 'q0' else None)     # q0 만 돌아온다
    _code, res, _ = run(tmp_path, jev=jev, post=_many(10))
    assert len(jev.requests) == 2 and len(jev.requests[1][0]['questions']) == 10   # 묶음째 한 번 다시
    assert [it['choice'] for it in res['items']] == ['error'] * 10                  # q0 도 판정이 아니다
    assert all(it['p'] is None for it in res['items']) and res['status'] == 'failed'


def test_partial_answer_set_only_on_first_round_is_recovered(tmp_path):
    def decide(body, q):
        return None if (len(jevr.requests) == 1 and q != 'q0') else answer('different')

    jevr = FakeJev(decide=decide)
    _code, res, _ = run(tmp_path, jev=jevr, post=_many(3))
    assert [it['choice'] for it in res['items']] == ['different'] * 3


def test_extra_answer_key_makes_the_batch_error(tmp_path):
    class Extra(FakeJev):
        def __call__(self, body, key, timeout):
            resp = super().__call__(body, key, timeout)
            resp['answers']['q99'] = answer('same')
            return resp

    jev = Extra()
    _code, res, _ = run(tmp_path, jev=jev, post=_many(2))
    assert len(jev.requests) == 2
    assert [it['choice'] for it in res['items']] == ['error', 'error']


@pytest.mark.parametrize('answers', [None, [], 'x'])
def test_answers_not_a_mapping_is_batch_error(tmp_path, answers):
    class Odd(FakeJev):
        def __call__(self, body, key, timeout):
            self.requests.append((body, key))
            return {'model': B.JEV_MODEL, 'answers': answers}

    _code, res, _ = run(tmp_path, jev=Odd(), post=_many(2))
    assert [it['choice'] for it in res['items']] == ['error', 'error']


def test_drift_is_whole_batch_even_if_answers_look_fine(tmp_path):
    jev = FakeJev(model='jev-1.14.1')
    _code, res, _ = run(tmp_path, jev=jev, post=_many(12))
    assert res['counts']['error'] == 12 and len(jev.requests) == 4


@pytest.mark.parametrize('ref', [
    'md:indices.Nasdaq].last', 'md:indices[Nasdaq.last', 'md:indices[[Nasdaq]].last', 'md:indices..last',
    'md:.indices.last', 'md:indices.last.', 'md:indices[].last', 'md:[Nasdaq]', 'md:indices]Nasdaq[.last',
    'md:indices[Nasdaq]last', 'md:', ':x', 'md',
    'md:&.indices.Nasdaq.last', 'md:indices.&.Nasdaq.last', 'md:indices[&].last', 'md:indices[ ].last',   # 4회 #9
    '&:indices.Nasdaq.last',
])
def test_canon_rejects_paths_that_are_not_whole_grammar(ref):
    """codex 구현 3회 #9 — 맞는 조각만 주워 표의 다른 칸에 닿지 않는다. 꼴이 아닌 경로는 설명 없음(no_desc)."""
    assert B.canon(ref) is None
    assert B.lookup(ref, B.load_desc(), '2026-11-24') is None


def test_canon_accepts_the_table_and_usual_paths():
    assert B.canon('md:indices[Nasdaq].last') == 'md:indices[nasdaq].last'
    assert B.canon('md:indices.Nasdaq.last|abs') == 'md:indices.nasdaq.last'
    assert B.canon('md:a[S&P 500][x].b') == 'md:a[sp500][x].b'


def test_decode_rejects_duplicate_names_and_non_finite_numbers():
    """codex 구현 4회 #8 — 같은 질문 이름이 두 번 오면 뒤의 값이 앞의 값을 덮는다. 그런 응답은 응답이 아니다."""
    good = b'{"model": "jev-1.14.0", "answers": {"q0": {"choice": "same"}}}'
    assert B.decode(good)['answers']['q0'] == {'choice': 'same'}
    for raw in (b'{"model": "jev-1.14.0", "answers": {"q0": {"choice": "same"}, "q0": {"choice": "different"}}}',
                b'{"model": "a", "model": "jev-1.14.0", "answers": {}}',
                b'{"answers": {"q0": {"choice": "same", "choice": "different"}}}',
                b'{"answers": {"q0": {"confidence": NaN}}}', b'{"x": Infinity}', b'{"x": -Infinity}',
                b'{not json', b'\xff\xfe'):
        with pytest.raises(B.JevError):
            B.decode(raw)


# ── 음수 부호 확률(codex 구현 5회 #8, v7 §5-8) ─────────────────────────────

class RawJev(FakeJev):
    """응답을 바이트로 지어 실제 해독(`decode`)을 거친다."""

    def __init__(self, probs_text):
        super().__init__()
        self.probs_text = probs_text

    def __call__(self, body, key, timeout):
        self.requests.append((body, key))
        ans = ','.join(f'"{q}":{{"type":"choice","choice":"same","probabilities":{self.probs_text},'
                       f'"confidence":0.9}}' for q in body['questions'])
        return B.decode(f'{{"model":"{B.JEV_MODEL}","answers":{{{ans}}}}}'.encode())


@pytest.mark.parametrize('probs', [
    '{"same":1.0,"different":-0.0,"unclear":0.0}',
    '{"same":1.0,"different":-1e-999,"unclear":0.0}',          # -0.0 으로 읽힌다
    '{"same":1,"different":-0,"unclear":0}',
    '{"same":1.0,"different":-0.0e5,"unclear":0.0}',
])
def test_negative_signed_probability_rejects_the_batch(tmp_path, probs):
    jev = RawJev(probs)
    _code, res, _ = run(tmp_path, jev=jev, post=_many(3))
    assert len(jev.requests) == 2                                # 묶음째 한 번 다시
    assert [it['choice'] for it in res['items']] == ['error'] * 3


@pytest.mark.parametrize('probs', [
    '{"same":1.0,"different":0.0,"unclear":0.0}',
    '{"same":0.99998,"different":1e-05,"unclear":1E-5}',        # 지수의 - 는 부호가 아니다
    '{"same":1,"different":0,"unclear":0}',
])
def test_plain_probabilities_still_pass(tmp_path, probs):
    _code, res, _ = run(tmp_path, jev=RawJev(probs), post=_many(2))
    assert [it['choice'] for it in res['items']] == ['same', 'same']
    assert all(type(it['p']) is float for it in res['items'])


def test_negative_helper():
    assert B.negative(-0.0) and B.negative(-1) and B.negative(B._raw_float('-0.0'))
    assert B.negative(B._raw_int('-0'))
    assert not B.negative(0.0) and not B.negative(B._raw_float('1e-05')) and not B.negative(True)
