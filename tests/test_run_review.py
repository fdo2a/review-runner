import base64
import hashlib
import json
import os
import stat
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'bin'))
import run_review as rr  # noqa: E402

RID = 'us-2026-11-07-0123456789ab'
SHA = 'a' * 40
TOKEN = 'eyJhbGciOiJSUzI1NiJ9.SECRET-ACCESS-TOKEN-VALUE'
REFRESH = 'rt_SECRET_REFRESH_TOKEN_VALUE_1234567890'
AUTH = {'tokens': {'access_token': TOKEN, 'refresh_token': REFRESH, 'account_id': 'short'},
        'last_refresh': '2026-11-01T00:00:00Z'}


def h(b):
    return hashlib.sha256(b).hexdigest()


def bundle(tmp, extra=None, tamper=False):
    b = tmp / 'b'
    b.mkdir()
    (tmp / 'tree').mkdir(exist_ok=True)
    files = {'post.html': b'<p>post</p>', 'prompt.txt': '검토해 줘'.encode()}
    for rel, data in files.items():
        (b / rel).write_bytes(data)
    man = {'request_id': RID, 'files': {k: h(v) for k, v in files.items()}}
    if tamper:
        (b / 'post.html').write_bytes(b'<p>changed</p>')
    if extra:
        (b / extra).write_bytes(b'x')
    (b / 'manifest.json').write_text(json.dumps(man))
    return b


def fake_codex(tmp, body):
    p = tmp / 'codex'
    p.write_text('#!/bin/sh\n' + body)
    p.chmod(p.stat().st_mode | stat.S_IEXEC)
    return str(p)


def run(tmp, monkeypatch, codex, b=None, rid=RID):
    monkeypatch.setenv('CODEX_AUTH_JSON_B64', base64.b64encode(json.dumps(AUTH).encode()).decode())
    monkeypatch.setenv('RUNNER_TEMP', str(tmp))
    out, auth_out = tmp / 'result.json', tmp / 'new_auth.b64'
    rr.main(['--request-id', rid, '--draft-sha', SHA, '--bundle', str(b or bundle(tmp)),
             '--workdir', str(tmp / 'tree'), '--out', str(out), '--codex', codex,
             '--auth-out', str(auth_out)])
    return json.loads(out.read_text()), auth_out


def test_a_review_is_returned_and_tokens_are_scrubbed(tmp_path, monkeypatch):
    codex = fake_codex(tmp_path, f'cat >/dev/null; echo "지적 없음 {TOKEN} {REFRESH}"; echo "=== 문체 지적 ==="\n')
    res, _ = run(tmp_path, monkeypatch, codex)
    assert res['status'] == 'reviewed'
    assert TOKEN not in json.dumps(res) and REFRESH not in json.dumps(res)
    assert rr.REDACTED in res['review']


def test_a_refreshed_login_is_set_aside_for_saving(tmp_path, monkeypatch):
    body = ('cat >/dev/null; printf \'{"tokens":{"access_token":"NEW-ACCESS-TOKEN-LONG-ENOUGH-1234"}}\' '
            '> "$CODEX_HOME/auth.json"; echo ok; echo "=== 문체 지적 ==="\n')
    res, auth_out = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['auth_refreshed'] is True
    assert b'NEW-ACCESS-TOKEN' in base64.b64decode(auth_out.read_text())
    assert 'NEW-ACCESS-TOKEN-LONG-ENOUGH-1234' not in json.dumps(res)


def test_an_unchanged_login_is_not_resaved(tmp_path, monkeypatch):
    res, auth_out = run(tmp_path, monkeypatch, fake_codex(tmp_path, 'cat >/dev/null; echo "지적 없음"; echo "=== 문체 지적 ==="; echo 없음\n'))
    assert res['auth_refreshed'] is False and not auth_out.exists()


def test_the_usage_limit_is_its_own_status(tmp_path, monkeypatch):
    body = 'cat >/dev/null; echo "ERROR: You\'ve hit your usage limit. try again at 7:00 PM." >&2; exit 1\n'
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'limit'


def test_a_quoted_limit_sentence_in_a_review_is_not_a_limit(tmp_path, monkeypatch):
    body = 'cat >/dev/null; echo "본문이 You\'ve hit your usage limit 을 인용한다"; exit 1\n'
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'failed'


def test_a_tampered_bundle_is_refused_before_codex_runs(tmp_path, monkeypatch):
    marker = tmp_path / 'ran'
    codex = fake_codex(tmp_path, f'touch {marker}; echo ok\n')
    res, _ = run(tmp_path, monkeypatch, codex, b=bundle(tmp_path, tamper=True))
    assert res['status'] == 'manifest_mismatch' and not marker.exists()


def test_a_file_outside_the_manifest_is_refused(tmp_path, monkeypatch):
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, 'echo ok\n'),
                 b=bundle(tmp_path, extra='evil.sh'))
    assert res['status'] == 'manifest_mismatch'


def test_bad_inputs_are_refused(tmp_path, monkeypatch):
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, 'echo ok\n'), rid='../../etc')
    assert res['status'] == 'bad_input'


def test_codex_does_not_see_the_github_tokens(tmp_path, monkeypatch):
    monkeypatch.setenv('GH_TOKEN', 'ghp_SHOULD_NOT_LEAK_0000000000')
    body = 'cat >/dev/null; echo "gh=${GH_TOKEN:-none} b64=${CODEX_AUTH_JSON_B64:-none}"; echo "=== 문체 지적 ==="\n'
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert 'gh=none b64=none' in res['review']


def test_the_login_home_is_removed_afterwards(tmp_path, monkeypatch):
    run(tmp_path, monkeypatch, fake_codex(tmp_path, 'cat >/dev/null; echo "$CODEX_HOME" ; echo ok\n'))
    assert not any(p.name.startswith('codex-home-') for p in tmp_path.iterdir())


def test_a_sandbox_failure_is_not_a_review(tmp_path, monkeypatch):
    body = ('cat >/dev/null; echo "검토하지 못했습니다. bwrap: loopback: Failed RTM_NEWADDR: '
            'Operation not permitted"\n')
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'sandbox_failed' and 'bwrap' not in res['error']


def test_an_encoded_blob_in_the_answer_discards_it(tmp_path, monkeypatch):
    blob = base64.b64encode(json.dumps(AUTH).encode()).decode()
    body = f'cat >/dev/null; echo "지적 없음 {blob}"; echo "=== 문체 지적 ==="\n'
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'suspicious_output' and blob not in json.dumps(res)


def test_an_answer_that_says_it_could_not_read_is_not_a_review(tmp_path, monkeypatch):
    body = 'cat >/dev/null; echo "자료를 읽지 못해 검토할 수 없다."; echo "=== 문체 지적 ==="\n'
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'not_reviewed'


def test_an_answer_without_the_findings_marker_is_not_a_review(tmp_path, monkeypatch):
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, 'cat >/dev/null; echo "지적 없음"\n'))
    assert res['status'] == 'not_reviewed'


def test_a_blob_split_into_short_pieces_is_still_caught():
    blob = base64.b64encode(json.dumps(AUTH).encode()).decode()
    pieces = ' '.join(blob[i:i + 30] for i in range(0, len(blob), 30))
    assert rr.has_blob('지적 없음 ' + pieces)
    assert not rr.has_blob('[market_data.json](/home/runner/work/_temp/tree/data/market_data.json:12) 10Y 4.62% USD/JPY 158.48')


def test_a_short_admission_of_not_reading_is_caught(tmp_path, monkeypatch):
    body = 'cat >/dev/null; echo "검토하지 못했습니다. 자료를 읽을 수 없었다."; echo "=== 문체 지적 ==="\n'
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'not_reviewed'


def test_a_long_review_with_one_unreadable_source_is_kept(tmp_path, monkeypatch):
    body = ('cat >/dev/null; python3 -c "print(\'- §주식: 근거와 다르다. \' * 40)"; '
            'echo "- §매크로: 발표문을 읽을 수 없어 해당 수치를 확인하지 못했다."; echo "=== 문체 지적 ==="\n')
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'reviewed'


def test_a_missing_evidence_file_finding_is_still_a_review(tmp_path, monkeypatch):
    body = 'cat >/dev/null; echo "- §채권: 자료 파일이 없어 근거를 확인할 수 없다."; echo "=== 문체 지적 ==="\n'
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'reviewed'


def test_a_failed_run_carries_no_codex_text(tmp_path, monkeypatch):
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, 'cat >/dev/null; echo "Abc123x Def456y"; exit 3\n'))
    assert res['status'] == 'failed' and 'Abc123x' not in json.dumps(res)


def test_a_short_review_whose_finding_says_a_source_was_unreadable_is_kept(tmp_path, monkeypatch):
    """codex 구현 재검토 6차 — 600자 미만이어도 지적 목록이 있으면 검토다."""
    body = 'cat >/dev/null; echo "- §매크로: 발표문을 읽을 수 없어 해당 수치를 확인하지 못했다."; echo "=== 문체 지적 ==="\n'
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'reviewed'


def test_a_news_brief_request_id_is_accepted(tmp_path, monkeypatch):
    """사이트 bundle.request_id('us-news', D) 의 꼴(설계 v1.3 §2.4)."""
    rid = 'us-news-2026-11-25-0123456789ab'
    b = tmp_path / 'b'
    b.mkdir()
    (tmp_path / 'tree').mkdir(exist_ok=True)
    files = {'post.html': b'<p>post</p>', 'prompt.txt': '검토해 줘'.encode()}
    for rel, data in files.items():
        (b / rel).write_bytes(data)
    (b / 'manifest.json').write_text(json.dumps({'request_id': rid, 'files': {k: h(v) for k, v in files.items()}}))
    codex = fake_codex(tmp_path, 'cat >/dev/null; echo "지적 없음"; echo "=== 문체 지적 ==="; echo "없음"\n')
    res, _ = run(tmp_path, monkeypatch, codex, b=b, rid=rid)
    assert res['status'] == 'reviewed'


def test_other_section_names_are_still_refused():
    for rid in ('jp-news-2026-11-25-0123456789ab', 'us-newsx-2026-11-25-0123456789ab', 'news-2026-11-25-0123456789ab',
                'kr-newsx-2026-11-25-0123456789ab', 'weekly-2026-11-27-0123456789ab',
                'us-weekly-2026-W48-0123456789ab'):
        assert not rr.REQUEST_ID.match(rid)


def test_the_workflow_accepts_the_same_request_ids_as_run_review():
    """review.yml 의 입력 검사와 run_review.REQUEST_ID 가 같은 꼴을 받는다."""
    import re
    import subprocess
    path = os.path.join(os.path.dirname(__file__), '..', '.github', 'workflows', 'review.yml')
    text = open(path, encoding='utf-8').read()
    pat = re.search(r"grep -Eq '([^']+)'", text).group(1)
    for rid in ('us-2026-11-25-0123456789ab', 'kr-2026-11-25-0123456789ab', 'jp-2026-11-25-0123456789ab',
                'us-news-2026-11-25-0123456789ab', 'kr-news-2026-11-25-0123456789ab', 'us-2026-11-25-0123',
                'us-weekly-2026-11-27-0123456789ab', 'kr-weekly-2026-11-27-0123456789ab',
                'jp-weekly-2026-11-27-0123456789ab', 'jp-weeklyx-2026-11-27-0123456789ab'):
        shell = subprocess.run(['grep', '-Eq', pat], input=rid, text=True).returncode == 0
        assert shell == bool(rr.REQUEST_ID.match(rid)), rid


def test_a_kr_news_request_id_is_accepted(tmp_path, monkeypatch):
    """사이트 bundle.request_id('kr-news', D) 의 꼴(2026-11-30 설계 v1.2 §2.6)."""
    rid = 'kr-news-2026-11-27-0123456789ab'
    b = tmp_path / 'b'
    b.mkdir()
    (tmp_path / 'tree').mkdir(exist_ok=True)
    files = {'post.html': b'<p>post</p>', 'prompt.txt': '검토해 줘'.encode()}
    for rel, data in files.items():
        (b / rel).write_bytes(data)
    (b / 'manifest.json').write_text(json.dumps({'request_id': rid, 'files': {k: h(v) for k, v in files.items()}}))
    codex = fake_codex(tmp_path, 'cat >/dev/null; echo "지적 없음"; echo "=== 문체 지적 ==="; echo "없음"\n')
    res, _ = run(tmp_path, monkeypatch, codex, b=b, rid=rid)
    assert res['status'] == 'reviewed'

def test_a_long_article_url_quoted_from_the_draft_is_not_a_blob(tmp_path, monkeypatch):
    """2026-12-02 US 뉴스 — 초안에 있는 97자 기사 주소를 인용한 답이 두 번 버려져 글이 섰다."""
    url = 'https://www.nbcnews.com/politics/supreme-court/supreme-court-hears-major-gun-cases-challenging-bans-ar-15s-rcna610289'
    (tmp_path / 'tree').mkdir(exist_ok=True)
    (tmp_path / 'tree' / 'news.json').write_text(json.dumps({'url': url}))
    body = f'cat >/dev/null; echo "- §정치: 출처 {url} 와 날짜가 다르다."; echo "=== 문체 지적 ==="\n'
    res, _ = run(tmp_path, monkeypatch, fake_codex(tmp_path, body))
    assert res['status'] == 'reviewed'


def test_a_blob_not_in_the_inputs_is_still_caught_next_to_a_quoted_url():
    url = 'com/politics/supreme-court/supreme-court-hears-major-gun-cases-challenging-bans-ar-15s-rcna610289'
    blob = base64.b64encode(json.dumps(AUTH).encode()).decode()
    assert not rr.has_blob(f'출처 {url}', inputs=f'<a href="https://www.nbcnews.{url}">')
    assert rr.has_blob(f'출처 {url} {blob}', inputs=f'<a href="https://www.nbcnews.{url}">')
    assert rr.has_blob(url)


def test_a_weekly_bundle_with_evidence_verifies(tmp_path, monkeypatch):
    """주간 3종(2026-12-03) — 묶음의 ev01… 은 manifest.files 의 해시로 맞댄다(밖의 파일은 거부)."""
    rid = 'us-weekly-2026-11-27-0123456789ab'
    b = tmp_path / 'b'
    b.mkdir()
    files = {'post.html': b'<p>post</p>', 'prompt.txt': 'x'.encode(), 'ev01': b'{}', 'ev02': b'<p>d</p>'}
    for rel, data in files.items():
        (b / rel).write_bytes(data)
    (b / 'manifest.json').write_text(json.dumps({'request_id': rid, 'files': {k: h(v) for k, v in files.items()},
                                                 'evidence': [['ev01', 'recap_us.json'], ['ev02', 'posts/2026-11-23.html']]}))
    assert rr.verify_bundle(str(b), rid)[1] is None
    (b / 'ev03').write_bytes(b'extra')
    assert 'manifest 밖' in rr.verify_bundle(str(b), rid)[1]
    (b / 'ev03').unlink()
    (b / 'ev02').write_bytes(b'changed')
    assert '해시' in rr.verify_bundle(str(b), rid)[1]
