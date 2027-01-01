import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'bin'))
import assemble  # noqa: E402


def git(repo, *args):
    return subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True,
                          text=True).stdout.strip()


def pub(tmp):
    r = tmp / 'pub'
    (r / 'data').mkdir(parents=True)
    (r / '.claude/agents').mkdir(parents=True)
    (r / 'data/market_data.json').write_text('{"spx": 1}')
    (r / 'data/chart.png').write_bytes(b'png')
    (r / '.claude/agents/STYLE_EXEMPLARS.md').write_text('# style')
    (r / 'secret.txt').write_text('not evidence')
    git(r.parent, 'init', '-q', str(r))
    git(r, 'add', '-A')
    git(r, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'x')
    return r, git(r, 'rev-parse', 'HEAD')


def bundle(tmp, **man):
    b = tmp / 'b'
    b.mkdir()
    (b / 'post.html').write_text('<p>draft</p>')
    (b / 'manifest.json').write_text(json.dumps(man))
    return b


def test_the_tree_holds_the_draft_and_that_commits_evidence_only(tmp_path):
    r, sha = pub(tmp_path)
    b = bundle(tmp_path, post_path='posts/2026-11-07.html', data_commit=sha)
    out = tmp_path / 'tree'
    assert assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(out)]) == 0
    assert (out / 'posts/2026-11-07.html').read_text() == '<p>draft</p>'
    assert (out / 'data/market_data.json').exists()
    assert (out / '.claude/agents/STYLE_EXEMPLARS.md').exists()
    assert not (out / 'data/chart.png').exists() and not (out / 'secret.txt').exists()


def test_a_path_outside_the_known_posts_is_refused(tmp_path):
    r, sha = pub(tmp_path)
    for bad in ('../../etc/passwd', 'posts/../x.html', 'weekly/2026-11-07.html', 'weekly/../2026-W45.html'):
        b = tmp_path / bad.replace('/', '_')
        b.mkdir()
        (b / 'post.html').write_text('x')
        (b / 'manifest.json').write_text(json.dumps({'post_path': bad, 'data_commit': sha}))
        assert assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(tmp_path / 'o')]) == 2


def test_a_bad_commit_is_refused(tmp_path):
    r, _ = pub(tmp_path)
    b = bundle(tmp_path, post_path='posts/2026-11-07.html', data_commit='HEAD; rm -rf /')
    assert assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(tmp_path / 'o')]) == 2


def test_the_writers_research_notes_come_along(tmp_path):
    r, sha = pub(tmp_path)
    b = bundle(tmp_path, post_path='posts/2026-11-07.html', data_commit=sha)
    (b / 'research_notes.md').write_text('# notes')
    out = tmp_path / 'tree'
    assert assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(out)]) == 0
    assert (out / 'research_notes.md').read_text() == '# notes'


def test_a_news_brief_takes_its_evidence_from_data(tmp_path):
    """US 뉴스·산업 브리프(2026-11-28 설계 v1.3 §2.4) — 글은 news/<D>.html, 근거는 일간과 같은 data/."""
    r, sha = pub(tmp_path)
    b = bundle(tmp_path, post_path='news/2026-11-25.html', data_commit=sha)
    out = tmp_path / 'tree'
    assert assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(out)]) == 0
    assert (out / 'news/2026-11-25.html').read_text() == '<p>draft</p>'
    assert (out / 'data/market_data.json').exists()
    assert not (out / 'secret.txt').exists()


def test_other_news_paths_are_still_refused(tmp_path):
    r, sha = pub(tmp_path)
    for bad in ('news/../posts/2026-11-25.html', 'news/2026-11-25.json', 'kr/news/x.html', 'news/x.html',
                'kr/news/../posts/2026-11-25.html', 'jp/news/2026-11-25.html'):
        b = tmp_path / bad.replace('/', '_')
        b.mkdir()
        (b / 'post.html').write_text('x')
        (b / 'manifest.json').write_text(json.dumps({'post_path': bad, 'data_commit': sha}))
        assert assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(tmp_path / 'o')]) == 2


def test_a_kr_news_post_takes_its_evidence_from_kr_data(tmp_path):
    """KR 뉴스(2026-11-30 설계 v1.2 §2.6) — 글은 kr/news/<D>.html, 근거는 KR 일간과 같은 kr/data/."""
    r, sha = pub(tmp_path)
    (r / 'kr/data/news').mkdir(parents=True)
    (r / 'kr/data/news/2026-11-27.json').write_text('{"items": []}')
    git(r, 'add', '-A')
    git(r, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'kr')
    sha = git(r, 'rev-parse', 'HEAD')
    b = bundle(tmp_path, post_path='kr/news/2026-11-27.html', data_commit=sha)
    out = tmp_path / 'tree'
    assert assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(out)]) == 0
    assert (out / 'kr/news/2026-11-27.html').read_text() == '<p>draft</p>'
    assert (out / 'kr/data/news/2026-11-27.json').exists()
    assert not (out / 'data/market_data.json').exists() and not (out / 'secret.txt').exists()


def test_a_japan_daily_post_takes_its_evidence_from_japan_data(tmp_path):
    """일본 일간(2026-12-03 설계 v1.5 §2.6) — 글은 japan/daily/<D>.html, 근거는 그 커밋의 japan/data/ 통째."""
    r, sha = pub(tmp_path)
    (r / 'japan/data/daily/candidate').mkdir(parents=True)
    (r / 'japan/data/daily/candidate/2026-12-02.json').write_text('{"session": "2026-12-02"}')
    (r / 'japan/data/boj').mkdir(parents=True)
    (r / 'japan/data/boj/2026-10-30.txt').write_text('원문')
    git(r, 'add', '-A')
    git(r, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'jp')
    sha = git(r, 'rev-parse', 'HEAD')
    b = bundle(tmp_path, post_path='japan/daily/2026-12-02.html', data_commit=sha)
    out = tmp_path / 'tree'
    assert assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(out)]) == 0
    assert (out / 'japan/daily/2026-12-02.html').read_text() == '<p>draft</p>'
    assert (out / 'japan/data/daily/candidate/2026-12-02.json').exists()
    assert (out / 'japan/data/boj/2026-10-30.txt').exists()
    assert not (out / 'data/market_data.json').exists() and not (out / 'secret.txt').exists()


# ── 주간 3종(2026-12-03, 공개 레포 설계 weekly_prepub v1.4 §2.6) — 근거는 묶음의 ev01…, 커밋에서는 문체 표본만 ──

def weekly_bundle(tmp, post='weekly/2026-W48.html', evidence=None, files=None):
    evidence = evidence if evidence is not None else [['ev01', 'data/weekly/2026-W48.json'],
                                                      ['ev02', 'posts/2026-11-23.html']]
    b = tmp / 'wb'
    b.mkdir(parents=True)
    (b / 'post.html').write_text('<p>weekly draft</p>')
    for name, data in (files if files is not None else {'ev01': '{"key": "2026-W48"}', 'ev02': '<p>daily</p>'}).items():
        (b / name).write_text(data)
    return b


def test_a_weekly_post_places_its_bundled_evidence_and_no_data_dir(tmp_path):
    r, sha = pub(tmp_path)
    for post in ('weekly/2026-W48.html', 'kr/weekly/2026-W48.html', 'japan/posts/2026-W48.html'):
        b = weekly_bundle(tmp_path / post.replace('/', '_'), post)
        man = {'post_path': post, 'data_commit': sha,
               'evidence': [['ev01', 'data/weekly/2026-W48.json'], ['ev02', 'posts/2026-11-23.html']]}
        (b / 'manifest.json').write_text(json.dumps(man))
        out = tmp_path / ('tree_' + post.replace('/', '_'))
        assert assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(out)]) == 0, post
        assert (out / post).read_text() == '<p>weekly draft</p>'
        assert (out / 'data/weekly/2026-W48.json').read_text() == '{"key": "2026-W48"}'
        assert (out / 'posts/2026-11-23.html').read_text() == '<p>daily</p>'
        assert (out / '.claude/agents/STYLE_EXEMPLARS.md').exists()
        assert not (out / 'data/market_data.json').exists()          # 커밋의 data/ 는 꺼내지 않는다


def _weekly(tmp_path, evidence, post='weekly/2026-W48.html'):
    r, sha = pub(tmp_path)
    (tmp_path / 'case').mkdir()
    b = weekly_bundle(tmp_path / 'case', post)
    (b / 'manifest.json').write_text(json.dumps({'post_path': post, 'data_commit': sha, 'evidence': evidence}))
    return assemble.main(['--bundle', str(b), '--pub', str(r), '--out', str(tmp_path / 'o')])


def test_a_weekly_evidence_path_outside_the_closed_table_is_refused(tmp_path):
    for i, bad in enumerate(('../secret.txt', 'secret.txt', 'data/market_data.json', 'posts/../secret.txt',
                             '/etc/passwd', '.claude/agents/x.md')):
        assert _weekly(tmp_path / str(i), [['ev01', bad]]) == 2, bad


def test_a_weekly_evidence_name_must_be_evnn_and_in_the_bundle(tmp_path):
    assert _weekly(tmp_path / 'a', [['post.html', 'data/weekly/2026-W48.json']]) == 2
    assert _weekly(tmp_path / 'b', [['ev03', 'data/weekly/2026-W48.json']]) == 2     # 묶음에 없다
    assert _weekly(tmp_path / 'c', []) == 2                                          # 주간인데 근거가 없다
    assert _weekly(tmp_path / 'd', [['ev01', 'data/weekly/2026-W48.json'], ['ev01', 'posts/2026-11-23.html']]) == 2
    assert _weekly(tmp_path / 'e', [['ev01', 'data/weekly/2026-W48.json'], ['ev02', 'data/weekly/2026-W48.json']]) == 2


def test_a_weekly_evidence_cannot_overwrite_the_draft(tmp_path):
    assert _weekly(tmp_path, [['ev01', 'japan/posts/2026-W48.html']], post='japan/posts/2026-W48.html') == 2


def test_us_weekly_limits_supplements_to_current_raw_and_previous_report(tmp_path):
    assert _weekly(tmp_path/'ok', [['ev01', 'data/weekly_ext/2026-W48.json'],
                                  ['ev02', 'weekly/2026-W47.html']]) == 0
    assert _weekly(tmp_path/'roll', [['ev01', 'weekly/2026-W53.html']], 'weekly/2027-W01.html') == 0
    for i, bad in enumerate(('weekly/2026-W46.html', 'weekly/2026-W48.html', 'weekly/2026-W49.html',
                             'data/weekly_ext/2026-W47.json', 'weekly/../secret.html')):
        assert _weekly(tmp_path/str(i), [['ev01', bad]]) == 2
    assert _weekly(tmp_path/'other', [['ev01', 'weekly/2026-W47.html']], 'kr/weekly/2026-W48.html') == 2
