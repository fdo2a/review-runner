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
    f = result_file(tmp_path, gh, key='')            # no_key → 자동 재시도 대상
    assert g(gh, 'put', '--repo', REPO, '--rid', RID, '--sha', SHA, '--attempt', '1', '--file', str(f)) == 0
    res = tmp_path / 'results'
    res.mkdir()
    (res / f'{RID}.json').write_text(json.dumps({'request_id': RID, 'draft_sha': SHA, 'status': 'reviewed'}))
    out = tmp_path / 'gho'
    assert P.main(['--event', 'workflow_run', '--results', str(res), '--repo', REPO, '--github-output', str(out)],
                  run=gh, today=dt.date(2026, 11, 25), log=lambda *_: None) == 0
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
    assert P.main(['--event', 'workflow_run', '--results', str(res), '--repo', REPO, '--github-output', str(out)],
                  run=gh, today=dt.date(2026, 11, 25), log=lambda *_: None) == 0
    assert 'count=0' in out.read_text()
