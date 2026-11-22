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


# ── 본문 ────────────────────────────────────────────────────────────────

def test_text_shape_for_ok_with_differences(tmp_path):
    jev = FakeJev(decide=lambda body, q: answer('different') if q in ('q0', 'q2') else answer('same'))
    obj = json.loads(result(tmp_path, diff_post(4), jev=jev).read_text())
    text = N.text_for(obj)
    lines = text.split('\n')
    assert lines[0] == 'Jev 대상 대조(검증 아님, 초안 기준) — US 일간 11/24 · 실행 1번째'
    assert lines[1] == ' · 다 물었어요'
    assert lines[2] == ' · 이름표 4개 중 다름 2 · 모름 0 · 설명 없음 0 · 못 물음 0'
    assert lines[3] == ' · 다름 칸: 미 10년물×1, 미 2년물×1'               # 장부 순서
    assert lines[4] == N.GUIDE and len(lines) == 5
    assert '발행본' not in text


@pytest.mark.parametrize('key,status', [('', 'no_key')])
def test_text_for_status_without_counts(tmp_path, key, status):
    obj = json.loads(result(tmp_path, diff_post(2), key=key).read_text())
    assert obj['status'] == status
    assert N.text_for(obj).split('\n')[1] == N.STATUS_LINE[status]
    assert '개 중 다름' not in N.text_for(obj) and len(N.text_for(obj).split('\n')) == 3


def test_unknown_names_are_counted_not_dropped(tmp_path):
    jev = FakeJev(decide=lambda body, q: answer('different'))
    obj = json.loads(result(tmp_path, diff_post(3), jev=jev).read_text())
    text = N.attempt_text('2026-11-24', 1, obj, B.recount(obj['items']), {})
    assert ' · 다름 칸: (이름 못 읽음)×3' in text


def test_broken_result_gets_the_bad_text(tmp_path):
    obj = json.loads(result(tmp_path, diff_post(2)).read_text())
    obj['counts']['different'] += 1
    assert N.BAD in N.text_for(obj)


def test_worst_case_is_at_most_1000_codepoints():
    names = {f'd{i}': f'{chr(0xAC00 + i)}' * 12 for i in range(30)}
    items = [{'n': i, 'ref': 'md:x.y', 'shown': '1', 'desc_id': f'd{i % 31}' if i % 31 < 30 else 'zz',
              'choice': 'different', 'p': 0.9} for i in range(400)]
    obj = {'status': 'partial', 'items': items}
    got = {'same': 0, 'different': 400, 'unclear': 0, 'error': 0, 'no_desc': 0, 'total': 400}
    text = N.attempt_text('2026-12-31', 4, obj, got, names)
    assert len(text) <= 1000 and N.BAD not in text           # 31칸(이름 30 + 이름 못 읽음) 이 다 들어간다
    huge = {f'd{i}': '가' * 12 for i in range(30)}
    long_obj = {'status': 'ok', 'items': items}
    assert len(N.attempt_text('2026-12-31', 4, long_obj, got, huge)) <= 1000
    assert len(N.cap_text()) <= 1000


def test_text_function_matches_the_public_copy_except_the_dropped_line():
    src = '/Users/daeyoung/Desktop/AI/report/_wt-jev/scripts/review/jev_digest.py'
    if not os.path.exists(src):
        pytest.skip('public worktree not here')
    text = open(src, encoding='utf-8').read()
    for const in ('STATUS_LINE', 'COUNTS', 'DIFF', 'UNNAMED', 'GUIDE', 'BAD', 'RUN'):
        v = getattr(N, const)
        for s in (v.values() if isinstance(v, dict) else [v]):
            assert repr(s)[1:-1] in text or s in text, const


# ── id ──────────────────────────────────────────────────────────────────

def test_ids_match_the_c2_regex(tmp_path):
    obj = json.loads(result(tmp_path, diff_post(1)).read_text())
    today = N.kst_today(NOW)
    assert today == '2026-11-25'
    mid = N.attempt_id(obj, today)
    assert mid == '2026-11-25:jev-list:20261124-cccccccccccc-a1' and C2_ID.fullmatch(mid)
    assert C2_ID.fullmatch(N.cap_id(today)) and N.cap_id(today) == '2026-11-25:jev-list:20261125-cap'
    assert C2_ID.fullmatch(N.resend_id(obj, None, 409, 3, today, NOW))


def test_resend_reuses_a_live_id_and_renews_an_old_one(tmp_path):
    obj = json.loads(result(tmp_path, diff_post(1)).read_text())
    today = N.kst_today(NOW)
    live = '2026-11-24:jev-list:20261124-cccccccccccc-a1'          # 어제(KST) — 아직 Worker 창 안
    assert N.resend_id(obj, live, 0, 1, today, NOW) == live
    old = '2026-11-22:jev-list:20261124-cccccccccccc-a1'
    assert N.resend_id(obj, old, 0, 1, today, NOW) == '2026-11-25:jev-list:20261124-cccccccccccc-a1'
    assert N.resend_id(obj, live, 409, 2, today, NOW) == '2026-11-25:jev-list:20261124-cccccccccccc-a1-r3'
    other = '2026-11-25:jev-list:20261124-dddddddddddd-a1'           # 다른 쌍의 id 는 쓰지 않는다
    assert N.resend_id(obj, other, 0, 1, today, NOW) == '2026-11-25:jev-list:20261124-cccccccccccc-a1'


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
