import datetime as dt
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))
from jev_fakes import REPO, FakeGH  # noqa: E402
import jev_bind as B  # noqa: E402
import jev_plan as P  # noqa: E402

TODAY = dt.date(2026, 12, 10)
SHA1, SHA2, SHA3 = 'a' * 40, 'b' * 40, 'd' * 40
R1, R2, R3 = 'us-2026-12-01-111111111111', 'us-2026-12-02-222222222222', 'us-2026-12-03-333333333333'


def results(tmp, rows):
    d = tmp / 'results'
    d.mkdir(exist_ok=True)
    for rid, sha in rows:
        (d / f'{rid}.json').write_text(json.dumps({'request_id': rid, 'draft_sha': sha, 'status': 'reviewed'}))
    return str(d)


def attempt(gh, rid, sha, k, status):
    path = B.result_path(rid, sha, k)
    gh.files[path] = json.dumps({'rid': rid, 'draft_sha': sha, 'attempt': k, 'status': status}).encode()
    gh.commits.insert(0, f'jev result {path}')


def plan(gh, event='workflow_run', rid='', sha='', res=None, today=TODAY, out=None, logs=None):
    argv = ['--event', event, '--rid', rid, '--sha', sha, '--results', res or '/nonexistent', '--repo', REPO]
    if out:
        argv += ['--github-output', str(out)]
    return P.main(argv, run=gh, today=today, log=(logs.append if logs is not None else (lambda *_: None)))


def planned(tmp, gh, **kw):
    out = tmp / 'gho'
    if out.exists():
        out.unlink()
    code = plan(gh, out=out, **kw)
    if code:
        return code, None
    lines = dict(l.split('=', 1) for l in out.read_text().splitlines())
    m = json.loads(lines['matrix'])['include']
    assert int(lines['count']) == len(m)
    return code, m


# ── workflow_run 훑기 ───────────────────────────────────────────────────

def test_first_run_without_branch_plans_oldest_two(tmp_path):
    gh = FakeGH(branch=False)
    res = results(tmp_path, [(R3, SHA3), (R1, SHA1), (R2, SHA2)])
    code, m = planned(tmp_path, gh, res=res)
    assert code == 0 and m == [{'rid': R1, 'sha': SHA1, 'k': 1}, {'rid': R2, 'sha': SHA2, 'k': 1}]


def test_scan_filters_prefix_sha_and_start_date(tmp_path):
    gh = FakeGH()
    rows = [('kr-2026-12-01-111111111111', SHA1), ('jp-2026-12-01-111111111111', SHA1),
            ('us-2026-12-01-444444444444', 'short'), ('us-2026-11-20-555555555555', SHA1), (R2, SHA2)]
    res = results(tmp_path, rows)
    (tmp_path / 'results' / 'junk.json').write_text('{not json')
    (tmp_path / 'results' / 'nosha.json').write_text(json.dumps({'request_id': R1, 'status': 'failed'}))
    _code, m = planned(tmp_path, gh, res=res)
    assert m == [{'rid': R2, 'sha': SHA2, 'k': 1}]


def test_age_rule_utc_30_days(tmp_path):
    gh = FakeGH()
    res = results(tmp_path, [(R1, SHA1)])
    _c, m = planned(tmp_path, gh, res=res, today=dt.date(2026, 12, 31))       # 30일 — 아직 대상
    assert m == [{'rid': R1, 'sha': SHA1, 'k': 1}]
    _c, m = planned(tmp_path, gh, res=res, today=dt.date(2027, 1, 1))         # 31일 — 대상 아님
    assert m == []


@pytest.mark.parametrize('history,want', [
    ([], 1),
    (['partial'], 2),
    (['failed'], 2),
    (['no_key'], 2),
    (['bad_input'], None),
    (['ok'], None),
    (['partial', 'ok', 'failed'], None),          # ok 가 하나라도 있으면 끝
    (['partial', 'partial', 'partial'], 4),
    (['partial', 'partial', 'partial', 'failed'], None),     # 4번 다 씀
    (['failed', 'bad_input'], None),               # 가장 최근이 bad_input — 자동은 멈춤
])
def test_attempt_rule_auto(tmp_path, history, want):
    gh = FakeGH()
    for k, st in enumerate(history, 1):
        attempt(gh, R1, SHA1, k, st)
    res = results(tmp_path, [(R1, SHA1)])
    _c, m = planned(tmp_path, gh, res=res)
    assert m == ([] if want is None else [{'rid': R1, 'sha': SHA1, 'k': want}])


def test_attempt_k_is_smallest_missing(tmp_path):
    gh = FakeGH()
    attempt(gh, R1, SHA1, 1, 'failed')
    attempt(gh, R1, SHA1, 3, 'failed')
    res = results(tmp_path, [(R1, SHA1)])
    _c, m = planned(tmp_path, gh, res=res)
    assert m == [{'rid': R1, 'sha': SHA1, 'k': 2}]


def test_other_draft_of_same_rid_is_its_own_pair(tmp_path):
    gh = FakeGH()
    attempt(gh, R1, SHA2, 1, 'ok')
    res = results(tmp_path, [(R1, SHA1)])
    _c, m = planned(tmp_path, gh, res=res)
    assert m == [{'rid': R1, 'sha': SHA1, 'k': 1}]


def test_unreadable_or_mismatched_attempt_skips_the_pair(tmp_path):
    gh = FakeGH()
    attempt(gh, R1, SHA1, 1, 'failed')
    gh.files[B.result_path(R1, SHA1, 1)] = json.dumps({'rid': R1, 'draft_sha': 'e' * 40, 'attempt': 1,
                                                       'status': 'failed'}).encode()
    res = results(tmp_path, [(R1, SHA1), (R2, SHA2)])
    _c, m = planned(tmp_path, gh, res=res)
    assert m == [{'rid': R2, 'sha': SHA2, 'k': 1}]


def test_listing_failure_fails_closed(tmp_path):
    gh = FakeGH()
    gh.fail[f'repos/{REPO}/git/trees'] = (1, 'gh: Server Error (HTTP 500)')
    res = results(tmp_path, [(R1, SHA1)])
    assert plan(gh, res=res) == 1
    gh = FakeGH()
    gh.truncated = True
    assert plan(gh, res=res) == 1
    gh = FakeGH()
    gh.fail[f'repos/{REPO}/commits'] = (1, 'gh: Server Error (HTTP 502)')
    assert plan(gh, res=res) == 1


# ── 월 상한 ─────────────────────────────────────────────────────────────

def _fill_month(gh, n):
    for i in range(n):
        gh.commits.append(f'jev result results/us-2026-12-01-{i:012x}.{"f" * 12}.a1.jev.json')


def test_monthly_cap_plans_nothing(tmp_path):
    gh = FakeGH()
    _fill_month(gh, 60)
    res = results(tmp_path, [(R1, SHA1)])
    code, m = planned(tmp_path, gh, res=res)
    assert code == 0 and m == []


def test_monthly_cap_limits_to_room(tmp_path):
    gh = FakeGH()
    _fill_month(gh, 59)
    gh.commits.append('merge something else')            # 다른 커밋은 세지 않는다
    res = results(tmp_path, [(R1, SHA1), (R2, SHA2)])
    _c, m = planned(tmp_path, gh, res=res)
    assert m == [{'rid': R1, 'sha': SHA1, 'k': 1}]


def test_monthly_cap_refuses_dispatch(tmp_path):
    gh = FakeGH()
    _fill_month(gh, 60)
    assert plan(gh, event='workflow_dispatch', rid=R1, sha=SHA1) == 1


def test_month_start_is_utc_first_day():
    assert P.month_start(dt.date(2026, 12, 31)) == '2026-12-01T00:00:00Z'


def test_commit_message_counted_is_what_put_writes():
    import jev_gh
    assert jev_gh.COMMIT_MSG.match(f'jev result {B.result_path(R1, SHA1, 4)}')


# ── dispatch ────────────────────────────────────────────────────────────

def test_dispatch_ok(tmp_path):
    gh = FakeGH(branch=False)
    code, m = planned(tmp_path, gh, event='workflow_dispatch', rid=R1, sha=SHA1)
    assert code == 0 and m == [{'rid': R1, 'sha': SHA1, 'k': 1}]


def test_dispatch_after_bad_input_is_allowed(tmp_path):
    gh = FakeGH()
    attempt(gh, R1, SHA1, 1, 'bad_input')
    _c, m = planned(tmp_path, gh, event='workflow_dispatch', rid=R1, sha=SHA1)
    assert m == [{'rid': R1, 'sha': SHA1, 'k': 2}]


def test_dispatch_before_auto_start_is_allowed(tmp_path):
    gh = FakeGH()
    rid = 'us-2026-11-20-111111111111'
    _c, m = planned(tmp_path, gh, event='workflow_dispatch', rid=rid, sha=SHA1, today=dt.date(2026, 11, 22))
    assert m == [{'rid': rid, 'sha': SHA1, 'k': 1}]


@pytest.mark.parametrize('rid,sha', [
    ('us-2026-12-01-11111111111', SHA1),            # 11자리
    ('us-2026-12-01-11111111111G', SHA1),
    ('US-2026-12-01-111111111111', SHA1),
    ('us-2026-12-01-111111111111\n', SHA1),
    ('us-2026-12-01-111111111111', 'A' * 40),
    ('us-2026-12-01-111111111111', 'a' * 39),
    ('us-2026-12-01-111111111111;rm', SHA1),
    ('kr-2026-12-01-111111111111', SHA1),           # review.yml 꼴은 맞지만 us 만
    ('jp-2026-12-01-111111111111', SHA1),
    ('us-2026-10-01-111111111111', SHA1),           # 30일 넘음
    ('us-2026-13-45-111111111111', SHA1),           # 없는 날짜
    ('', ''),
])
def test_dispatch_refused(tmp_path, rid, sha):
    gh = FakeGH()
    assert plan(gh, event='workflow_dispatch', rid=rid, sha=sha) == 1


def test_dispatch_regex_matches_review_yml():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, '..', '.github', 'workflows', 'review.yml'), encoding='utf-8') as fh:
        text = fh.read()
    assert P.DISPATCH_RID.pattern in text and P.DISPATCH_SHA.pattern in text


@pytest.mark.parametrize('history', [['ok'], ['failed'] * 4])
def test_dispatch_refused_when_done(tmp_path, history):
    gh = FakeGH()
    for k, st in enumerate(history, 1):
        attempt(gh, R1, SHA1, k, st)
    assert plan(gh, event='workflow_dispatch', rid=R1, sha=SHA1) == 1


def test_unknown_event_refused(tmp_path):
    assert plan(FakeGH(), event='push') == 1
