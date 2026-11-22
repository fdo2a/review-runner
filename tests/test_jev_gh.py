import datetime as dt
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from jev_fakes import BRANCH, REPO, FakeGH, FakeJev  # noqa: E402
import jev_bind as B  # noqa: E402
import jev_gh as G  # noqa: E402

RID = 'us-2026-11-24-0123456789ab'
SHA = 'c' * 40
PATH = B.result_path(RID, SHA, 1)
POST = '<p>2년물 <span data-ref="md:yields.2Y.level">4.2%</span></p>'.encode()


def bundle(gh, post=POST):
    gh.drafts[(SHA, f'drafts/{RID}/post.html')] = post
    gh.drafts[(SHA, f'drafts/{RID}/manifest.json')] = json.dumps(
        {'request_id': RID, 'date': '2026-11-24', 'files': {'post.html': hashlib.sha256(post).hexdigest()}}).encode()


def g(gh, *argv):
    return G.main(list(argv), run=gh)


def result_file(tmp, gh=None, key='k'):
    d = tmp / 'draft'
    gh = gh or FakeGH()
    bundle(gh)
    assert g(gh, 'fetch', '--repo', REPO, '--rid', RID, '--sha', SHA, '--out', str(d)) == 0
    out = tmp / 'r.json'
    assert B.main(['--rid', RID, '--draft-sha', SHA, '--attempt', '1', '--draft', str(d), '--out', str(out)],
                  env={'TYPESAFE_API_KEY': key}, post_fn=FakeJev(), today=dt.date(2026, 11, 24),
                  log=lambda *_: None) == 0
    return out


def test_fetch_reads_exact_bytes_at_the_commit(tmp_path):
    gh = FakeGH()
    post = b'<p>\xea\xb0\x80 \r\n bytes</p>'
    bundle(gh, post)
    d = tmp_path / 'd'
    assert g(gh, 'fetch', '--repo', REPO, '--rid', RID, '--sha', SHA, '--out', str(d)) == 0
    assert (d / 'post.html').read_bytes() == post and not (d / 'absent').exists()
    assert all(f'?ref={SHA}' in p for m, p in gh.calls if 'drafts/' in p)


def test_fetch_404_leaves_absent_marker_and_bind_writes_bad_input(tmp_path):
    gh = FakeGH()
    d = tmp_path / 'd'
    assert g(gh, 'fetch', '--repo', REPO, '--rid', RID, '--sha', SHA, '--out', str(d)) == 0
    assert (d / 'absent').exists()
    out = tmp_path / 'r.json'
    assert B.main(['--rid', RID, '--draft-sha', SHA, '--attempt', '1', '--draft', str(d), '--out', str(out)],
                  env={'TYPESAFE_API_KEY': 'k'}, post_fn=FakeJev(), today=dt.date(2026, 11, 24),
                  log=lambda *_: None) == 0
    assert json.loads(out.read_text())['status'] == 'bad_input'


def test_fetch_other_failure_writes_nothing(tmp_path):
    gh = FakeGH()
    bundle(gh)
    gh.fail[f'repos/{REPO}/contents/drafts/'] = (1, 'gh: Bad Gateway (HTTP 502)')
    d = tmp_path / 'd'
    assert g(gh, 'fetch', '--repo', REPO, '--rid', RID, '--sha', SHA, '--out', str(d)) == 1
    assert not (d / 'absent').exists() and not (d / 'post.html').exists()


def test_put_creates_the_branch_as_an_orphan(tmp_path):
    gh = FakeGH(branch=False)
    f = result_file(tmp_path, gh)
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f)) == 0
    assert gh.branch and gh.files[PATH] == f.read_bytes()
    assert gh.commits[0] == f'jev result {PATH}'
    assert not any(p.startswith(f'repos/{REPO}/git/refs/heads/main') for _m, p in gh.calls)


def test_put_on_existing_branch_and_overwrite_refusal(tmp_path):
    gh = FakeGH()
    f = result_file(tmp_path, gh)
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f)) == 0
    first = gh.files[PATH]
    # 같은 경로에 다시 — 어떤 내용이든 덮지 않는다
    (tmp_path / 'x').mkdir()
    f2 = result_file(tmp_path / 'x', gh, key='')
    assert json.loads(f2.read_text())['status'] == 'no_key'
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f2)) == 1
    assert gh.files[PATH] == first
    # 쓰는 곳은 jev-results 뿐
    puts = [p for m, p in gh.calls if m == 'PUT']
    assert puts and all(p == f'repos/{REPO}/contents/{PATH}' for p in puts)


def test_absent_check(tmp_path):
    gh = FakeGH()
    args = ('absent', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1')
    assert g(gh, *args) == 0
    gh.files[PATH] = b'{}'
    assert g(gh, *args) == 1
    gh2 = FakeGH(branch=False)
    assert g(gh2, *args) == 0
    gh3 = FakeGH()
    gh3.fail[f'repos/{REPO}/contents/'] = (1, 'gh: Server Error (HTTP 500)')
    assert g(gh3, *args) == 1


def test_put_refuses_a_result_for_another_pair_or_bad_shape(tmp_path):
    gh = FakeGH()
    f = result_file(tmp_path, gh)
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '2', '--file', str(f)) == 1
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', 'd' * 40, '--attempt', '1', '--file', str(f)) == 1
    obj = json.loads(f.read_text())
    obj['counts']['same'] += 1
    f.write_text(json.dumps(obj))
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f)) == 1
    assert PATH not in gh.files


def test_bad_inputs(tmp_path):
    gh = FakeGH()
    assert g(gh, 'absent', '--repo', 'x y', '--rid', RID, '--sha', SHA, '--attempt', '1') == 2
    assert g(gh, 'absent', '--repo', REPO, '--rid', RID + '\n', '--sha', SHA, '--attempt', '1') == 2
    assert g(gh, 'absent', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '5') == 2
    assert gh.calls == []


def test_round_trip_bind_put_plan(tmp_path):
    """실제 결과 파일 → jev-results → P 가 읽고 다음 시도를 정한다(가짜 꼴이 아니라 C1 그대로)."""
    import jev_plan as P
    gh = FakeGH(branch=False)
    f = result_file(tmp_path, gh, key='')            # no_key → 다시 띄우면 2번째
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f)) == 0
    res = tmp_path / 'results'
    res.mkdir()
    (res / f'{RID}.json').write_text(json.dumps({'request_id': RID, 'draft_sha': SHA, 'status': 'reviewed'}))
    out = tmp_path / 'gho'
    argv = ['--event', 'workflow_dispatch', '--rid', RID, '--sha', SHA, '--results', str(res), '--repo', REPO,
            '--github-output', str(out)]
    assert P.main(argv, run=gh, today=dt.date(2026, 11, 25), log=lambda *_: None) == 0
    assert '"k":2' in out.read_text() and 'count=1' in out.read_text()
    # ok 결과가 들어가면 더 잡지 않는다
    (tmp_path / 'y').mkdir()
    d2 = tmp_path / 'y' / 'draft'
    assert g(gh, 'fetch', '--repo', REPO, '--rid', RID, '--sha', SHA, '--out', str(d2)) == 0
    r2 = tmp_path / 'y' / 'r.json'
    assert B.main(['--rid', RID, '--draft-sha', SHA, '--attempt', '2', '--draft', str(d2), '--out', str(r2)],
                  env={'TYPESAFE_API_KEY': 'k'}, post_fn=FakeJev(), today=dt.date(2026, 11, 25),
                  log=lambda *_: None) == 0
    assert json.loads(r2.read_text())['status'] == 'ok'
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '2', '--file', str(r2)) == 0
    out.unlink()
    assert P.main(argv, run=gh, today=dt.date(2026, 11, 25), log=lambda *_: None) == 1      # 거부
    assert not out.exists()


# ── 알림 기록(v7 §2) ────────────────────────────────────────────────────

def _notice_file(tmp, name='n.json', outcome='accepted'):
    f = tmp / name
    f.write_text(json.dumps({'id': '2026-11-25:jev-list:20261124-cccccccccccc-a1', 'sha256': '1' * 64,
                             'outcome': outcome, 'http': 202, 'at': '2026-11-24T23:30:00Z'}))
    return f


def test_put_notice_writes_next_to_the_result_and_never_overwrites(tmp_path):
    gh = FakeGH()
    f = _notice_file(tmp_path)
    args = ('put-notice', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f))
    assert g(gh, *args) == 0
    path = G.notice_of(PATH, 0)
    assert path == PATH[:-5] + '.notice.json' and gh.files[path] == f.read_bytes()
    assert gh.commits[0] == f'jev notice {path}'
    first = gh.files[path]
    f2 = _notice_file(tmp_path, 'n2.json', outcome='failed')
    assert g(gh, 'put-notice', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f2)) == 1
    assert gh.files[path] == first


def test_put_notice_rejects_a_non_notice_and_a_missing_file(tmp_path):
    gh = FakeGH()
    bad = tmp_path / 'b.json'
    bad.write_text(json.dumps({'id': 'x', 'outcome': 'accepted'}))
    for f in (bad, tmp_path / 'missing.json'):
        assert g(gh, 'put-notice', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f)) == 1
    assert gh.files == {}


def test_notice_paths_and_bounds():
    assert [G.notice_of(PATH, n) for n in range(4)] == [PATH[:-5] + s for s in
                                                         ('.notice.json', '.notice.r1.json', '.notice.r2.json',
                                                          '.notice.r3.json')]
    assert [G.chain_index(G.notice_of(PATH, n)) for n in range(4)] == [0, 1, 2, 3]
    assert G.chain_index(PATH[:-5] + '.notice.r4.json') is None and G.chain_index(PATH) is None
    import jev_plan as P
    assert P.notice_chain(PATH) == [G.notice_of(PATH, n) for n in range(4)] and P.RESEND_MAX == 3


def test_resend_round_trip_writes_new_files_only(tmp_path):
    import jev_notify as N
    gh = FakeGH()
    f = result_file(tmp_path, gh)
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f)) == 0
    gh.files[G.notice_of(PATH, 0)] = _notice_file(tmp_path, outcome='failed').read_bytes()
    entries = [{'result': PATH, 'notice': G.notice_of(PATH, 1), 'prev_id': None, 'prev_http': 0},
               {'result': PATH, 'notice': PATH[:-5] + '.notice.r9.json'},
               {'result': 'results/../x.jev.json', 'notice': 'x'}]
    out = tmp_path / 'resend'
    assert g(gh, 'get-resend', '--repo', REPO, '--list', json.dumps(entries), '--out', str(out)) == 0
    lst = json.loads((out / 'list.json').read_text())
    assert [e['notice'] for e in lst] == [G.notice_of(PATH, 1)] and lst[0]['n'] == 1
    calls = []
    env = {'JEV_SUBMIT_KEY': 'k' * 40, 'ALERTS_WORKER_URL': 'https://a.example'}
    assert N.main(['batch', '--dir', str(out)], env=env, post=lambda u, b, k: calls.append(b) or 202,
                  sleep=lambda s: None, log=lambda *_: None, clock=lambda: 0.0) == 0
    before = dict(gh.files)
    assert g(gh, 'put-notices', '--repo', REPO, '--out', str(out)) == 0
    assert set(gh.files) - set(before) == {G.notice_of(PATH, 1)}
    assert all(gh.files[k] == v for k, v in before.items())       # 앞 기록은 그대로
    # 같은 목록으로 다시 쓰면 거절(덮지 않음)
    assert g(gh, 'put-notices', '--repo', REPO, '--out', str(out)) == 1


def test_put_retries_when_the_branch_tip_moved(monkeypatch):
    """두 작업(ask·notices)이 같은 가지에 동시에 쓰면 contents PUT 이 409 「is at X but expected Y」 —
    2026-11-22 둘째 손 실행(run 44998291514)에서 실측. 가지 끝이 움직였을 뿐이므로 다시 쓴다(있는 경로는 422 로 그대로 거절)."""
    import jev_gh
    calls = []

    def fake_post(path, body, run, method='POST'):
        calls.append(method)
        if len(calls) == 1:
            raise jev_gh.GhError(f'PUT {path}: gh: is at aaa but expected bbb (HTTP 409)')
        return {}

    monkeypatch.setattr(jev_gh, 'branch_exists', lambda repo, run=None: True)
    monkeypatch.setattr(jev_gh, 'post_json', fake_post)
    monkeypatch.setattr(jev_gh.time, 'sleep', lambda s: None)
    jev_gh.put('o/r', 'results/x.json', b'{}')
    assert calls == ['PUT', 'PUT']


def test_put_does_not_retry_an_existing_path(monkeypatch):
    import jev_gh
    calls = []

    def fake_post(path, body, run, method='POST'):
        calls.append(method)
        raise jev_gh.GhError(f'PUT {path}: gh: Invalid request. "sha" wasn\'t supplied. (HTTP 422)')

    monkeypatch.setattr(jev_gh, 'branch_exists', lambda repo, run=None: True)
    monkeypatch.setattr(jev_gh, 'post_json', fake_post)
    monkeypatch.setattr(jev_gh.time, 'sleep', lambda s: None)
    import pytest
    with pytest.raises(jev_gh.GhError):
        jev_gh.put('o/r', 'results/x.json', b'{}')
    assert calls == ['PUT']
