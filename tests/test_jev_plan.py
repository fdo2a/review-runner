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

def test_first_run_without_branch_plans_the_oldest_one(tmp_path):
    gh = FakeGH(branch=False)
    res = results(tmp_path, [(R3, SHA3), (R1, SHA1), (R2, SHA2)])
    code, m = planned(tmp_path, gh, res=res)
    assert code == 0 and m == [{'rid': R1, 'sha': SHA1, 'k': 1}]       # 한 실행 한 쌍(분 상한)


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
    gh.fail[f'repos/{REPO}/actions/workflows'] = (1, 'gh: Server Error (HTTP 502)')
    assert plan(gh, res=res) == 1
    gh = FakeGH()
    gh.fail[f'repos/{REPO}/branches'] = (1, 'gh: Server Error (HTTP 502)')
    assert plan(gh, res=res) == 1


# ── 월 실행 상한(codex 구현 1회 #6 — 결과 커밋이 아니라 Actions 실행 수) ─────────────

def _runs(gh, n, start=1000):
    gh.runs.extend(range(start, start + n))


def test_cap_counts_runs_not_result_files(tmp_path):
    gh = FakeGH()                                   # 결과 파일은 하나도 없다(쓰기가 실패했거나 plan 만 돈 실행)
    _runs(gh, P.RUN_CAP)
    res = results(tmp_path, [(R1, SHA1)])
    code, m = planned(tmp_path, gh, res=res)
    assert code == 0 and m == [] and gh.files == {}


def test_cap_allows_the_last_run(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP - 1)
    res = results(tmp_path, [(R1, SHA1), (R2, SHA2)])
    _c, m = planned(tmp_path, gh, res=res)
    assert m == [{'rid': R1, 'sha': SHA1, 'k': 1}]          # 한 실행 한 쌍


def test_current_run_is_not_counted_twice(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP - 1)
    gh.runs.append(77)                              # 지금 이 실행도 목록에 있다
    res = results(tmp_path, [(R1, SHA1)])
    out = tmp_path / 'gho'
    assert P.main(['--event', 'workflow_run', '--results', res, '--repo', REPO, '--run-id', '77',
                   '--github-output', str(out)], run=gh, today=TODAY, log=lambda *_: None) == 0
    assert 'count=1' in out.read_text()
    out.unlink()
    assert P.main(['--event', 'workflow_run', '--results', res, '--repo', REPO, '--run-id', '78',
                   '--github-output', str(out)], run=gh, today=TODAY, log=lambda *_: None) == 0
    assert 'count=0' in out.read_text()


def test_runs_are_paginated(tmp_path):
    gh = FakeGH()
    _runs(gh, 250)
    assert jev_gh_month_runs(gh) == 250
    pages = [int(q['page']) for q in gh.run_queries]
    assert pages == [1, 2, 3] and all(q['per_page'] == '100' for q in gh.run_queries)
    assert all(q['created'] == '%3E%3D2026-12-01' for q in gh.run_queries)


def test_run_listing_failure_plans_nothing(tmp_path):
    gh = FakeGH()
    gh.fail[f'repos/{REPO}/actions/'] = (1, 'gh: Server Error (HTTP 500)')
    res = results(tmp_path, [(R1, SHA1)])
    assert plan(gh, res=res) == 1
    gh = FakeGH()
    gh.fail[f'repos/{REPO}/actions/'] = (1, 'gh: Not Found (HTTP 404)')     # 404 도 닫힌 쪽
    assert plan(gh, res=res) == 1
    assert plan(gh, event='workflow_dispatch', rid=R1, sha=SHA1) == 1


def test_inconsistent_listing_fails_closed(tmp_path):
    class Short(FakeGH):
        def __call__(self, cmd, **kw):
            r = super().__call__(cmd, **kw)
            if 'actions/workflows' in cmd[-1]:
                d = json.loads(r.stdout)
                d['total_count'] = 'many'
                r = self._json(d)
            return r
    gh = Short()
    _runs(gh, 3)
    res = results(tmp_path, [(R1, SHA1)])
    assert plan(gh, res=res) == 1


def test_cap_refuses_dispatch(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP)
    assert plan(gh, event='workflow_dispatch', rid=R1, sha=SHA1) == 1


def test_failed_result_write_still_counts(tmp_path):
    """시도가 결과를 못 쓰고 끝나도(같은 쌍을 다시 잡더라도) 실행 수는 늘어 상한에 닿는다."""
    gh = FakeGH()
    res = results(tmp_path, [(R1, SHA1)])
    for i in range(P.RUN_CAP):
        _c, m = planned(tmp_path, gh, res=res)
        assert m == [{'rid': R1, 'sha': SHA1, 'k': 1}], i       # 결과가 없으니 같은 시도를 또 잡는다
        gh.runs.append(5000 + i)                                  # 그 실행은 쓰기에 실패했다
    _c, m = planned(tmp_path, gh, res=res)
    assert m == []


def test_minutes_bound_is_explicit():
    import yaml
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, '..', '.github', 'workflows', 'jev.yml'), encoding='utf-8') as fh:
        jobs = yaml.safe_load(fh)['jobs']
    assert jobs['plan']['timeout-minutes'] == P.PLAN_MINUTES
    assert jobs['ask']['timeout-minutes'] == P.ASK_MINUTES
    per_run = P.PLAN_MINUTES + P.MAX_PAIRS * P.ASK_MINUTES
    assert P.MAX_PAIRS == 1 and per_run == 9
    assert P.RUN_CAP * per_run <= P.MINUTES_BUDGET == 540


def test_month_start_is_utc_first_day():
    assert P.month_start(dt.date(2026, 12, 31)) == '2026-12-01'


def jev_gh_month_runs(gh):
    import jev_gh
    return jev_gh.month_runs(REPO, '2026-12-01', run=gh)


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
