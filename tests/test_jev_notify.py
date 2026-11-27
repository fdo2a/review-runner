import datetime as dt
import hashlib
import json
import os
import re
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))
from jev_fakes import FakeJev, answer  # noqa: E402
import jev_bind as B  # noqa: E402
import jev_notify as N  # noqa: E402

RID = 'us-2026-11-24-0123456789ab'
SHA = 'c' * 40
NOW = dt.datetime(2026, 11, 24, 23, 30, tzinfo=dt.timezone.utc)      # KST 11/25 08:30
ENV = {'JEV_SUBMIT_KEY': 'k' * 40, 'ALERTS_WORKER_URL': 'https://alerts.example.workers.dev'}
C2_ID = re.compile(r'^(\d{4}-\d{2}-\d{2}):jev-list:(\d{8})-([0-9a-f]{12}-a[1-4]|[a-z_]{3,20})(?:-r([1-9]))?$')


def result(tmp, post, key='k', jev=None):
    d = tmp / 'draft'
    d.mkdir(exist_ok=True)
    (d / 'post.html').write_bytes(post.encode())
    (d / 'manifest.json').write_text(json.dumps({'request_id': RID, 'date': '2026-11-24',
                                                 'files': {'post.html': hashlib.sha256(post.encode()).hexdigest()}}))
    out = tmp / 'r.jev.json'
    if out.exists():
        out.unlink()
    assert B.main(['--rid', RID, '--draft-sha', SHA, '--attempt', '1', '--draft', str(d), '--out', str(out)],
                  env={'TYPESAFE_API_KEY': key}, post_fn=jev or FakeJev(), today=dt.date(2026, 11, 24),
                  log=lambda *_: None) == 0
    return out


class Post:
    def __init__(self, codes):
        self.codes = list(codes)
        self.calls = []

    def __call__(self, url, body, key):
        self.calls.append((url, json.loads(body), key))
        return self.codes.pop(0) if self.codes else 500


def diff_post(n):
    spans = ''.join(f'<span data-ref="md:yields.{m}.level">{i}%</span> '
                    for i, m in zip(range(n), ['2Y', '5Y', '10Y', '30Y'] * 100))
    return f'<p>{spans}</p>'


# ── jev-data 자료 ─────────────────────────────────────────────────────────

FIX = os.path.join(os.path.dirname(__file__), 'fixtures')
REAL_RESULT = os.path.join(FIX, 'jev_us-2026-11-24-b0a3fb98db03.a2.jev.json')    # 11/24 a2 실제 결과
REAL_DRAFT = os.path.join(FIX, 'draft_us-2026-11-24-b0a3fb98db03.post.html')     # 그 초안(drafts 가지 2d70c101)
REAL_SENTENCE = '전날 반도체와 AI 하드웨어로 몰렸던 매수가 되돌려지는 사이 성장주는 1.49% 내리고 가치주는 0.52% 올랐다.'


def real():
    with open(REAL_RESULT, encoding='utf-8') as fh:
        obj = json.load(fh)
    with open(REAL_DRAFT, 'rb') as fh:
        return obj, fh.read()


def draft_bytes(tmp):
    return (tmp / 'draft' / 'post.html').read_bytes()


def test_real_11_24_a2_result_becomes_the_exact_jev_data():
    obj, html = real()
    assert hashlib.sha256(html).hexdigest() == obj['post_sha256']           # Jev 가 본 바로 그 초안
    text = N.text_for(obj, post_html=html)
    assert text == json.dumps({
        'rid': 'us-2026-11-24-b0a3fb98db03', 'draft_sha': '2d70c101cc589e7be093df94f6a6304ec6fa3ae9', 'attempt': 2,
        'final': False, 'status': 'partial',
        'counts': {'same': 28, 'different': 1, 'unclear': 0, 'error': 3, 'no_desc': 7, 'total': 39},
        'different': [{'n': 18, 'ref': 'md:indices.SP500Growth.pct|abs', 'shown': '1.49%', 'name': 'SP500 성장',
                       'sentence': REAL_SENTENCE, 'p': 0.64}]}, ensure_ascii=False, separators=(',', ':'))
    d = json.loads(text)
    assert tuple(d) == N.DATA_KEYS and tuple(d['different'][0]) == N.ROW_KEYS
    assert '<' not in d['different'][0]['sentence']
    assert N.attempt_id(obj, '2026-11-25') == '2026-11-25:jev-data:20261124-2d70c101cc58-a2'


def test_sentence_is_null_without_the_draft_or_with_another_draft():
    obj, html = real()
    assert json.loads(N.text_for(obj))['different'][0]['sentence'] is None
    other = html.replace('1.49%'.encode(), '1.50%'.encode())
    assert json.loads(N.text_for(obj, post_html=other))['different'][0]['sentence'] is None


def test_json_shape_for_ok_with_differences(tmp_path):
    jev = FakeJev(decide=lambda body, q: answer('different') if q in ('q0', 'q2') else answer('same'))
    obj = json.loads(result(tmp_path, diff_post(4), jev=jev).read_text())
    d = json.loads(N.text_for(obj, post_html=draft_bytes(tmp_path)))
    assert tuple(d) == N.DATA_KEYS
    assert (d['rid'], d['draft_sha'], d['attempt'], d['final'], d['status']) == (RID, SHA, 1, True, 'ok')
    assert d['counts'] == {'same': 2, 'different': 2, 'unclear': 0, 'error': 0, 'no_desc': 0, 'total': 4}
    assert [r['n'] for r in d['different']] == [0, 2]
    assert [r['name'] for r in d['different']] == ['미 2년물', '미 10년물']
    assert [r['shown'] for r in d['different']] == ['0%', '2%']
    assert all(type(r['p']) is float and r['sentence'] == '0% 1% 2% 3%' for r in d['different'])


def test_unknown_names_are_null(tmp_path):
    jev = FakeJev(decide=lambda body, q: answer('different'))
    obj = json.loads(result(tmp_path, diff_post(3), jev=jev).read_text())
    d = json.loads(N.text_for(obj, names={}))
    assert [r['name'] for r in d['different']] == [None, None, None]


@pytest.mark.parametrize('key,status', [('', 'no_key')])
def test_status_without_answers_has_counts_and_no_rows(tmp_path, key, status):
    obj = json.loads(result(tmp_path, diff_post(2), key=key).read_text())
    d = json.loads(N.text_for(obj))
    assert d['status'] == status and d['different'] == [] and d['counts']['total'] == 2


def test_broken_result_is_bad_result_without_counts(tmp_path):
    obj = json.loads(result(tmp_path, diff_post(2)).read_text())
    obj['counts']['different'] += 1
    d = json.loads(N.text_for(obj))
    assert d == {'rid': RID, 'draft_sha': SHA, 'attempt': 1, 'final': True, 'status': 'bad_result',
                 'counts': None, 'different': []}


@pytest.mark.parametrize('broken', [{'rid': 'x'}, {'draft_sha': 'c' * 12}, {'attempt': 5}, {'attempt': '1'}])
def test_unreadable_pair_or_attempt_sends_nothing(tmp_path, broken):
    obj = json.loads(result(tmp_path, diff_post(1)).read_text())
    obj.update(broken)
    assert N.text_for(obj) is None
    assert N.send_attempt(obj, ENV, '2026-11-25', Post([202])) is None


# final — 러너(jev_plan)가 자동으로 더 묻지 않는가
@pytest.mark.parametrize('status,k,final', [
    ('ok', 1, True), ('ok', 4, True),
    ('partial', 1, False), ('partial', 3, False), ('partial', 4, True),
    ('failed', 1, False), ('failed', 4, True),
    ('no_key', 2, False), ('no_key', 4, True),
    ('bad_input', 1, True), ('bad_result', 1, True)])
def test_final_follows_the_plan_rules(status, k, final):
    assert N.is_final(status, k, RID) is final


def test_final_matches_next_attempt_for_every_case():
    """is_final 이 jev_plan.next_attempt(auto) 와 같은 답을 내는지 — 앞 시도 하나만 있는 경우를 전부."""
    import jev_plan as P
    for status in B.STATUSES:
        for k in range(1, B.MAX_ATTEMPTS + 1):
            paths = {B.result_path(RID, SHA, j) for j in range(1, k + 1)}

            def read(path, status=status):
                j = int(path.rsplit('.a', 1)[1][0])
                return {'rid': RID, 'draft_sha': SHA, 'attempt': j,
                        'status': status if j == k else 'partial'}

            nxt = P.next_attempt(RID, SHA, paths, read, auto=True)
            assert N.is_final(status, k, RID) is (nxt is None), (status, k)


def test_final_before_the_auto_date():
    assert N.is_final('partial', 1, 'us-2026-11-23-0123456789ab') is True     # AUTO_FROM 앞 — 자동으로 안 묻는다


def test_real_a2_final_and_last_attempt():
    obj, html = real()
    obj4 = dict(obj, attempt=4)
    assert json.loads(N.text_for(obj4, post_html=html))['final'] is True


# 문장 — 초안 HTML 에서 표식을 둘러싼 한 문장
def test_sentence_is_one_plain_sentence_around_the_tag():
    import jev_marks as M
    html = ('<p>첫 문장이다. 나스닥은 <b><span data-ref="md:indices.Nasdaq.pct">1.2%</span></b> 내렸고 '
            '<a href="x">다우</a>는 <span data-ref="md:indices.Dow.pct">0.5%</span> 올랐다. 끝 문장이다.</p>'
            '<table><tr><td>10년물</td><td><span data-ref="md:yields.10Y.level">4.91</span></td></tr></table>'
            '<p>U.S. 국채 금리는 <span data-ref="md:yields.2Y.level">4.21%</span>였다?! 다음.</p>')
    parts = M.sentence_parts(html.encode(), [0, 1, 2, 3, 9])
    assert M.clip(parts[0]) == '나스닥은 1.2% 내렸고 다우는 0.5% 올랐다.'
    assert M.clip(parts[1]) == '나스닥은 1.2% 내렸고 다우는 0.5% 올랐다.'
    assert M.clip(parts[2]) == '10년물 4.91'                       # 표 칸은 그 행
    assert M.clip(parts[3]) == '국채 금리는 4.21%였다?!'              # 「U.S.」 뒤 빈칸은 끝으로 본다(알던 한계)
    assert 9 not in parts


def test_long_sentence_is_clipped_around_the_number():
    import jev_marks as M
    parts = ('가' * 400, '1.49%', '나' * 400)
    s = M.clip(parts, 100)
    assert s == '…' + '가' * 47 + '1.49%' + '나' * 48 + '…'
    assert M.clip(parts, 0) == '' and M.clip(('가', '1%', '나'), 100) == '가1%나'
    assert M.clip(('', 'x' * 50, ''), 10) == 'x' * 50                 # 숫자는 늘 남긴다


# 길이 상한
def _many_diff_obj(n_rows, ref='md:yields.10Y.level', shown='4.91%'):
    items = [{'n': i, 'ref': ref, 'shown': shown, 'desc_id': 'md:yields.10y.level', 'choice': 'different',
              'p': 0.9} for i in range(n_rows)]
    from jev_marks import marks_sha
    return {'format': 'jev-result/1', 'rid': RID, 'draft_sha': SHA, 'post_sha256': '0' * 64,
            'marks_sha': marks_sha(items), 'attempt': 1, 'config_id': '0' * 12, 'model': 'jev-1.14.0',
            'status': 'ok', 'counts': B.recount(items), 'items': items}


def _long_draft(n_rows, words=60):
    body = ''.join(f'<p>{"긴 문장 " * words}<span data-ref="md:yields.10Y.level">4.91%</span>{" 뒤 글자" * words}.</p>'
                   for _ in range(n_rows))
    return body.encode()


def test_size_limit_rows_over_20_go_to_different_more():
    obj = _many_diff_obj(25)
    d = json.loads(N.text_for(obj, names={}))
    assert len(d['different']) == 20 and d['different_more'] == 5 and 'sentence_max' not in d
    assert [r['n'] for r in d['different']] == list(range(20))


def test_size_limit_cuts_every_sentence_the_same_way():
    html = _long_draft(20)
    obj = _many_diff_obj(20, ref='md:yields.' + 'a' * 120)            # 문장 300자 × 20행 + 긴 ref → 8,000 초과
    full = json.loads(N.text_for(dict(obj, post_sha256='1' * 64), names={}))
    assert full['different'][0]['sentence'] is None
    obj['post_sha256'] = hashlib.sha256(html).hexdigest()
    text = N.text_for(obj, names={}, post_html=html)
    d = json.loads(text)
    assert N.utf16_len(text) <= N.DATA_MAX
    assert len(d['different']) == 20 and 'different_more' not in d
    assert d['sentence_max'] in N.SENTENCE_CAPS[1:]
    lens = {len(r['sentence']) for r in d['different']}
    assert len(lens) == 1 and lens.pop() <= d['sentence_max'] + 2
    assert all('4.91%' in r['sentence'] for r in d['different'])
    assert text == N.text_for(obj, names={}, post_html=html)          # 같은 입력 → 같은 본문(다시 내기 id 재사용)


def test_size_limit_drops_rows_when_even_empty_sentences_do_not_fit():
    ref = 'md:' + '"' * 197                                            # JSON 에서 두 배로 늘어나는 글자(ref ≤ 200)
    obj = _many_diff_obj(20, ref=ref, shown='"' * 40)
    text = N.text_for(obj, names={})
    d = json.loads(text)
    assert N.utf16_len(text) <= N.DATA_MAX
    assert len(d['different']) + d['different_more'] == 20 and d['different_more'] > 0


def test_real_result_is_far_below_the_limit():
    obj, html = real()
    assert N.utf16_len(N.text_for(obj, post_html=html)) < 1000


# 상한 안내 — 글자·kind·id 그대로(jev-list)
def test_cap_notice_is_unchanged():
    assert N.cap_text() == ('Jev 대상 대조(검증 아님)\n · 이번 달 Jev 실행 상한에 닿아 다음 달 1일까지 Jev 를 묻지 않아요\n'
                            ' · Jev 는 검증이 아니에요 — 다르다고 본 숫자는 사람이 확인할 후보예요. 이름표가 달린 숫자만 봐요.')
    assert len(N.cap_text()) <= N.TEXT_MAX
    assert N.cap_id('2026-11-25') == '2026-11-25:jev-list:20261125-cap'
    p = Post([202])
    N.submit(N.cap_id('2026-11-25'), '2026-11-25', N.cap_text(), ENV, p, lambda s: None, lambda *_: None)
    assert p.calls[0][1]['kind'] == 'jev-list'


# ── id ──────────────────────────────────────────────────────────────────

DATA_ID = re.compile(r'^(\d{4}-\d{2}-\d{2}):jev-data:(\d{8})-([0-9a-f]{12})-a([1-4])(?:-r([1-9]))?$')


def test_ids_match_the_contract(tmp_path):
    obj = json.loads(result(tmp_path, diff_post(1)).read_text())
    today = N.kst_today(NOW)
    assert today == '2026-11-25'
    mid = N.attempt_id(obj, today)
    assert mid == '2026-11-25:jev-data:20261124-cccccccccccc-a1' and DATA_ID.fullmatch(mid)
    assert C2_ID.fullmatch(N.cap_id(today)) and N.cap_id(today) == '2026-11-25:jev-list:20261125-cap'
    assert DATA_ID.fullmatch(N.resend_id(obj, None, 409, 3, today, NOW))
    assert N.kind_of(mid) == 'jev-data' and N.kind_of(N.cap_id(today)) == 'jev-list'


def test_resend_reuses_a_live_id_and_renews_an_old_one(tmp_path):
    obj = json.loads(result(tmp_path, diff_post(1)).read_text())
    today = N.kst_today(NOW)
    live = '2026-11-24:jev-data:20261124-cccccccccccc-a1'          # 어제(KST) — 아직 Worker 창 안
    assert N.resend_id(obj, live, 0, 1, today, NOW) == live
    assert N.resend_id(obj, live + '-r2', 0, 3, today, NOW) == live + '-r2'
    old = '2026-11-22:jev-data:20261124-cccccccccccc-a1'
    assert N.resend_id(obj, old, 0, 1, today, NOW) == '2026-11-25:jev-data:20261124-cccccccccccc-a1'
    assert N.resend_id(obj, live, 409, 2, today, NOW) == '2026-11-25:jev-data:20261124-cccccccccccc-a1-r3'
    other = '2026-11-25:jev-data:20261124-dddddddddddd-a1'           # 다른 쌍의 id 는 쓰지 않는다
    assert N.resend_id(obj, other, 0, 1, today, NOW) == '2026-11-25:jev-data:20261124-cccccccccccc-a1'
    legacy = '2026-11-25:jev-list:20261124-cccccccccccc-a1'          # 옛 kind 의 실패 기록 → 새 kind 의 새 id
    assert N.resend_id(obj, legacy, 0, 1, today, NOW) == '2026-11-25:jev-data:20261124-cccccccccccc-a1'


def test_resend_with_yesterdays_id_sends_that_ids_date(tmp_path):
    """codex 구현 4회차 #8 — 어제(KST) id 를 그대로 다시 낼 때 요청 date 도 그 id 의 날짜여야 한다.
    Worker 는 id 의 날짜 칸 == date 가 아니면 400 id 로 거절한다(core.js submit)."""
    obj = json.loads(result(tmp_path, diff_post(1)).read_text())
    today = N.kst_today(NOW)                                         # 2026-11-25
    live = '2026-11-24:jev-data:20261124-cccccccccccc-a1'
    post = Post([202])
    rec = N.send_attempt(obj, ENV, today, post, lambda *_: None, lambda *_: None, prev=(live, 403), n=1, now=NOW)
    body = post.calls[0][1]
    assert body['id'] == live and body['date'] == '2026-11-24' and body['id'].split(':')[0] == body['date']
    assert rec['outcome'] == 'accepted'
    # 새 id(오늘 날짜)로 낼 때는 오늘
    post = Post([202])
    N.send_attempt(obj, ENV, today, post, lambda *_: None, lambda *_: None, prev=(live, 409), n=1, now=NOW)
    body = post.calls[0][1]
    assert body['date'] == today and body['id'].startswith(today + ':')


# ── 제출 ────────────────────────────────────────────────────────────────

def test_submit_body_and_auth():
    p = Post([202])
    assert N.submit('2026-11-25:jev-list:20261125-cap', '2026-11-25', 'x', ENV, p, lambda s: None,
                    lambda *_: None) == ('accepted', 202)
    url, body, key = p.calls[0]
    assert url == 'https://alerts.example.workers.dev/digest' and key == ENV['JEV_SUBMIT_KEY']
    assert body == {'format': 'digest-submit/1', 'id': '2026-11-25:jev-list:20261125-cap', 'date': '2026-11-25',
                    'kind': 'jev-list', 'text': 'x'}


def test_submit_retries_three_times_with_waits():
    p, waits = Post([500, 0, 503]), []
    assert N.submit('i', 'd', 't', ENV, p, waits.append, lambda *_: None) == ('failed', 503)
    assert len(p.calls) == 3 and waits == [5, 15]
    p = Post([0, 200])
    assert N.submit('i', 'd', 't', ENV, p, lambda s: None, lambda *_: None) == ('accepted', 200)


@pytest.mark.parametrize('code', [409, 401])
def test_submit_does_not_retry_conflict_or_auth(code):
    p = Post([code, 202])
    assert N.submit('i', 'd', 't', ENV, p, lambda s: None, lambda *_: None) == ('failed', code)
    assert len(p.calls) == 1


@pytest.mark.parametrize('env', [{}, {'JEV_SUBMIT_KEY': 'k' * 40},
                                 {'JEV_SUBMIT_KEY': 'k' * 40, 'ALERTS_WORKER_URL': 'http://insecure.example'},
                                 {'JEV_SUBMIT_KEY': 'k' * 40, 'ALERTS_WORKER_URL': 'https://u:p@x.example'},
                                 {'JEV_SUBMIT_KEY': '', 'ALERTS_WORKER_URL': 'https://x.example'}])
def test_missing_or_bad_config_is_failed_without_sending(env):
    p = Post([202])
    assert N.submit('i', 'd', 't', env, p, lambda s: None, lambda *_: None) == ('failed', 0)
    assert p.calls == []


def test_attempt_cli_writes_a_notice_and_never_overwrites(tmp_path):
    r = result(tmp_path, diff_post(2))
    out = tmp_path / 'notice.json'
    p = Post([202])
    assert N.main(['attempt', '--result', str(r), '--out', str(out)], env=ENV, post=p, sleep=lambda s: None,
                  now=NOW, log=lambda *_: None) == 0
    rec = json.loads(out.read_text())
    assert tuple(rec) == N.NOTICE_KEYS and N.validate_notice(rec)
    assert rec['outcome'] == 'accepted' and rec['http'] == 202
    assert rec['sha256'] == hashlib.sha256(N.text_for(json.loads(r.read_text())).encode()).hexdigest()
    assert rec['id'] == p.calls[0][1]['id']
    with pytest.raises(FileExistsError):
        N.main(['attempt', '--result', str(r), '--out', str(out)], env=ENV, post=Post([202]),
               sleep=lambda s: None, now=NOW, log=lambda *_: None)


def test_key_is_never_logged(tmp_path):
    r = result(tmp_path, diff_post(2))
    logs = []
    N.main(['attempt', '--result', str(r), '--out', str(tmp_path / 'n.json')], env=ENV, post=Post([500] * 3),
           sleep=lambda s: None, now=NOW, log=logs.append)
    assert not any(ENV['JEV_SUBMIT_KEY'] in str(x) for x in logs)


def _batch_dir(tmp, n):
    d = tmp / 'resend'
    d.mkdir()
    r = result(tmp, diff_post(2))
    entries = []
    for i in range(n):
        (d / f'{i}.jev.json').write_bytes(r.read_bytes())
        entries.append({'result': B.result_path(RID, SHA, 1), 'notice': 'x', 'n': i + 1,
                        'prev_id': None, 'prev_http': 0})
    (d / 'list.json').write_text(json.dumps(entries))
    return d


def test_batch_sends_cap_first_then_resends(tmp_path):
    d = _batch_dir(tmp_path, 2)
    p = Post([202, 202, 500, 500, 500])
    assert N.main(['batch', '--dir', str(d), '--cap', '1'], env=ENV, post=p, sleep=lambda s: None, now=NOW,
                  log=lambda *_: None, clock=lambda: 0.0) == 0
    assert p.calls[0][1]['id'].endswith('-cap')
    assert json.loads((d / '0.notice.json').read_text())['outcome'] == 'accepted'
    assert json.loads((d / '1.notice.json').read_text())['outcome'] == 'failed'


def test_batch_stops_before_the_job_timeout(tmp_path):
    d = _batch_dir(tmp_path, 2)
    t = {'now': 0.0}

    def post(url, body, key):
        t['now'] += 30.0
        return 202

    assert N.main(['batch', '--dir', str(d)], env=ENV, post=post, sleep=lambda s: None, now=NOW,
                  log=lambda *_: None, clock=lambda: t['now']) == 0
    assert (d / '0.notice.json').exists() and not (d / '1.notice.json').exists()   # 기록 없음 → 다음 실행이 다시
    assert N.PER_MESSAGE_MAX == 50 and N.BATCH_BUDGET + 30 <= 2 * 60


def test_batch_with_cap_only(tmp_path):
    d = tmp_path / 'resend'
    d.mkdir()
    (d / 'list.json').write_text('[]')
    p = Post([202])
    assert N.main(['batch', '--dir', str(d), '--cap', '1'], env=ENV, post=p, sleep=lambda s: None, now=NOW,
                  log=lambda *_: None, clock=lambda: 0.0) == 0
    assert len(p.calls) == 1 and p.calls[0][1]['text'] == N.cap_text()
