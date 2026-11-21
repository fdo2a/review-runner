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


def plan(gh, rid='', sha='', res=None, today=TODAY, out=None, logs=None, run_id=None):
    argv = ['--rid', rid, '--sha', sha, '--results', res or '/nonexistent', '--repo', REPO]
    if out:
        argv += ['--github-output', str(out)]
    if run_id is not None:
        argv += ['--run-id', str(run_id)]
    return P.main(argv, run=gh, today=today, log=(logs.append if logs is not None else (lambda *_: None)))


def planned(tmp, gh, rid=R1, sha=SHA1, **kw):
    out = tmp / 'gho'
    if out.exists():
        out.unlink()
    if 'res' not in kw:
        kw['res'] = results(tmp, [(rid, sha)])
    code = plan(gh, rid=rid, sha=sha, out=out, **kw)
    if code:
        assert not out.exists()                     # 거부하면 아무것도 내지 않는다
        return code, None
    lines = dict(l.split('=', 1) for l in out.read_text().splitlines())
    m = json.loads(lines['matrix'])['include']
    assert int(lines['count']) == len(m) == 1
    return code, m


# ── 대상(dispatch 로만 뜬다 — codex 구현 2회 #6) ─────────────────────────────

def test_first_run_without_branch(tmp_path):
    gh = FakeGH(branch=False)
    code, m = planned(tmp_path, gh)
    assert code == 0 and m == [{'rid': R1, 'sha': SHA1, 'k': 1}]


def test_only_a_reviewed_pair_on_main_is_asked(tmp_path):
    gh = FakeGH()
    res = results(tmp_path, [(R1, SHA1)])
    assert planned(tmp_path, gh, rid=R1, sha=SHA2, res=res)[0] == 1          # 같은 요청, 다른 초안
    assert planned(tmp_path, gh, rid=R2, sha=SHA1, res=res)[0] == 1          # 검토 결과가 없는 요청
    assert planned(tmp_path, gh, res='/nonexistent')[0] == 1
    (tmp_path / 'results' / f'{R2}.json').write_text('{not json')
    assert planned(tmp_path, gh, rid=R2, sha=SHA2, res=res)[0] == 1
    (tmp_path / 'results' / f'{R2}.json').write_text(json.dumps([R2, SHA2]))
    assert planned(tmp_path, gh, rid=R2, sha=SHA2, res=res)[0] == 1
    assert gh.calls == []                                                    # 거부는 아무것도 읽기 전에
    assert planned(tmp_path, gh, res=res) == (0, [{'rid': R1, 'sha': SHA1, 'k': 1}])


def test_age_rule_utc_30_days(tmp_path):
    gh = FakeGH()
    assert planned(tmp_path, gh, today=dt.date(2026, 12, 31))[0] == 0         # 30일 — 아직 대상
    assert planned(tmp_path, gh, today=dt.date(2027, 1, 1))[0] == 1           # 31일 — 대상 아님


@pytest.mark.parametrize('history,want', [
    ([], 1),
    (['partial'], 2),
    (['failed'], 2),
    (['no_key'], 2),
    (['bad_input'], 2),                            # 손으로 다시 띄울 수 있다(자동으로 띄울지는 띄우는 쪽이 정한다)
    (['ok'], None),
    (['partial', 'ok', 'failed'], None),          # ok 가 하나라도 있으면 끝
    (['partial', 'partial', 'partial'], 4),
    (['partial', 'partial', 'partial', 'failed'], None),     # 4번 다 씀
])
def test_attempt_rule(tmp_path, history, want):
    gh = FakeGH()
    for k, st in enumerate(history, 1):
        attempt(gh, R1, SHA1, k, st)
    code, m = planned(tmp_path, gh)
    assert (code, m) == ((1, None) if want is None else (0, [{'rid': R1, 'sha': SHA1, 'k': want}]))


def test_attempt_k_is_smallest_missing(tmp_path):
    gh = FakeGH()
    attempt(gh, R1, SHA1, 1, 'failed')
    attempt(gh, R1, SHA1, 3, 'failed')
    _c, m = planned(tmp_path, gh)
    assert m == [{'rid': R1, 'sha': SHA1, 'k': 2}]


def test_other_draft_of_same_rid_is_its_own_pair(tmp_path):
    gh = FakeGH()
    attempt(gh, R1, SHA2, 1, 'ok')
    _c, m = planned(tmp_path, gh)
    assert m == [{'rid': R1, 'sha': SHA1, 'k': 1}]


def test_unreadable_or_mismatched_attempt_refuses(tmp_path):
    gh = FakeGH()
    attempt(gh, R1, SHA1, 1, 'failed')
    gh.files[B.result_path(R1, SHA1, 1)] = json.dumps({'rid': R1, 'draft_sha': 'e' * 40, 'attempt': 1,
                                                       'status': 'failed'}).encode()
    assert planned(tmp_path, gh)[0] == 1


def test_listing_failure_fails_closed(tmp_path):
    for prefix, err in ((f'repos/{REPO}/git/trees', 'gh: Server Error (HTTP 500)'),
                        (f'repos/{REPO}/actions/workflows', 'gh: Server Error (HTTP 502)'),
                        (f'repos/{REPO}/branches', 'gh: Server Error (HTTP 502)')):
        gh = FakeGH()
        gh.fail[prefix] = (1, err)
        assert planned(tmp_path, gh)[0] == 1
    gh = FakeGH()
    gh.truncated = True
    assert planned(tmp_path, gh)[0] == 1


# ── 월 실행 상한(codex 구현 1회 #6 — 결과 커밋이 아니라 Actions 실행 수) ─────────────

def _runs(gh, n, start=1000):
    gh.runs.extend(range(start, start + n))


def test_cap_counts_runs_not_result_files(tmp_path):
    gh = FakeGH()                                   # 결과 파일은 하나도 없다(쓰기가 실패했거나 plan 만 돈 실행)
    _runs(gh, P.RUN_CAP)
    logs = []
    assert planned(tmp_path, gh, logs=logs)[0] == 1 and gh.files == {}
    assert any('monthly run cap reached' in l for l in logs)


def test_cap_allows_the_last_run(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP - 1)
    assert planned(tmp_path, gh) == (0, [{'rid': R1, 'sha': SHA1, 'k': 1}])


def test_current_run_is_not_counted_twice(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP - 1)
    gh.runs.append(77)                              # 지금 이 실행도 목록에 있다
    assert planned(tmp_path, gh, run_id=77)[0] == 0
    assert planned(tmp_path, gh, run_id=78)[0] == 1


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
    assert planned(tmp_path, gh)[0] == 1
    gh = FakeGH()
    gh.fail[f'repos/{REPO}/actions/'] = (1, 'gh: Not Found (HTTP 404)')     # 404 도 닫힌 쪽
    assert planned(tmp_path, gh)[0] == 1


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
    assert planned(tmp_path, gh)[0] == 1


def test_failed_result_write_still_counts(tmp_path):
    """시도가 결과를 못 쓰고 끝나도(같은 쌍을 다시 잡더라도) 실행 수는 늘어 상한에 닿는다."""
    gh = FakeGH()
    for i in range(P.RUN_CAP):
        _c, m = planned(tmp_path, gh)
        assert m == [{'rid': R1, 'sha': SHA1, 'k': 1}], i       # 결과가 없으니 같은 시도를 또 잡는다
        gh.runs.append(5000 + i)                                  # 그 실행은 쓰기에 실패했다
    assert planned(tmp_path, gh)[0] == 1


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


# ── 입력 검사 ───────────────────────────────────────────────────────────

def test_request_before_the_start_date_is_allowed_by_hand(tmp_path):
    gh = FakeGH()
    rid = 'us-2026-11-20-111111111111'
    _c, m = planned(tmp_path, gh, rid=rid, today=dt.date(2026, 11, 22))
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
def test_bad_input_refused(tmp_path, rid, sha):
    gh = FakeGH()
    assert plan(gh, rid=rid, sha=sha) == 1 and gh.calls == []


def test_input_regex_matches_review_yml():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, '..', '.github', 'workflows', 'review.yml'), encoding='utf-8') as fh:
        text = fh.read()
    assert P.DISPATCH_RID.pattern in text and P.DISPATCH_SHA.pattern in text


def test_no_automatic_scan_is_left():
    """검토 결과를 훑어 스스로 대상을 고르는 길이 없다 — 띄운 쌍 하나만 본다."""
    assert not hasattr(P, 'candidates') and not hasattr(P, 'AUTO_FROM')
    with pytest.raises(SystemExit):
        P.main(['--event', 'workflow_run', '--results', 'x', '--repo', REPO], run=FakeGH(), today=TODAY)
