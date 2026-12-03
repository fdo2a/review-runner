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
    for bad in ('../../etc/passwd', 'posts/../x.html', 'weekly/2026-W45.html'):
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
