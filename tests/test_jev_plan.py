import datetime as dt
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))
from jev_fakes import REPO, FakeGH  # noqa: E402
import jev_bind as B  # noqa: E402
import jev_gh  # noqa: E402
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
    return path


def notice_rec(gh, result_path, n, outcome, http=202, mid=None):
    path = jev_gh.notice_of(result_path, n)
    gh.files[path] = json.dumps({'id': mid or '2026-12-10:jev-list:20261201-aaaaaaaaaaaa-a1', 'sha256': '0' * 64,
                                 'outcome': outcome, 'http': http, 'at': '2026-12-10T00:00:00Z'}).encode()
    return path


def run_plan(gh, event='workflow_run', rid='', sha='', res=None, today=TODAY, out=None, run_id=None, attempt_no='1',
             logs=None):
    argv = ['--event', event, '--rid', rid, '--sha', sha, '--results', res or '/nonexistent', '--repo', REPO,
            '--run-attempt', attempt_no]
    if out:
        argv += ['--github-output', str(out)]
    if run_id is not None:
        argv += ['--run-id', str(run_id)]
    return P.main(argv, run=gh, today=today, log=(logs.append if logs is not None else (lambda *_: None)))


def planned(tmp, gh, **kw):
    out = tmp / 'gho'
    if out.exists():
        out.unlink()
    code = run_plan(gh, out=out, **kw)
    if code:
        assert not out.exists()
        return code, None
    lines = dict(l.split('=', 1) for l in out.read_text().splitlines())
    m = json.loads(lines['matrix'])['include']
    assert int(lines['count']) == len(m) <= P.MAX_PAIRS
    return code, {'pairs': m, 'resend': json.loads(lines['resend']), 'cap': lines['cap']}


# ── workflow_run 훑기 ───────────────────────────────────────────────────

def test_scan_plans_the_newest_unasked_one(tmp_path):
    gh = FakeGH(branch=False)
    res = results(tmp_path, [(R3, SHA3), (R1, SHA1), (R2, SHA2)])
    code, o = planned(tmp_path, gh, res=res)
    assert code == 0 and o['pairs'] == [{'rid': R3, 'sha': SHA3, 'k': 1}] and o['cap'] == '0'


def test_new_post_before_retry_of_old_one(tmp_path):
    # 11/28 실제 꼴: 앞 글이 partial 두 번(다시 물을 수 있음), 새 글은 아직 안 물음 → 새 글이 먼저
    gh = FakeGH()
    attempt(gh, R1, SHA1, 1, 'partial')
    attempt(gh, R1, SHA1, 2, 'partial')
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1), (R2, SHA2)]))
    assert o['pairs'] == [{'rid': R2, 'sha': SHA2, 'k': 1}]


def test_retry_oldest_first_when_every_post_was_asked(tmp_path):
    gh = FakeGH()
    attempt(gh, R1, SHA1, 1, 'partial')
    attempt(gh, R2, SHA2, 1, 'failed')
    attempt(gh, R3, SHA3, 1, 'ok')
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1), (R2, SHA2), (R3, SHA3)]))
    assert o['pairs'] == [{'rid': R1, 'sha': SHA1, 'k': 2}]


def test_scan_filters_prefix_sha_and_start_date(tmp_path):
    gh = FakeGH()
    rows = [('kr-2026-12-01-111111111111', SHA1), ('us-2026-12-01-444444444444', 'short'),
            ('us-2026-11-20-555555555555', SHA1), (R2, SHA2)]
    res = results(tmp_path, rows)
    (tmp_path / 'results' / 'junk.json').write_text('{not json')
    _c, o = planned(tmp_path, gh, res=res)
    assert o['pairs'] == [{'rid': R2, 'sha': SHA2, 'k': 1}]


def test_age_rule_utc_30_days(tmp_path):
    res = results(tmp_path, [(R1, SHA1)])
    _c, o = planned(tmp_path, FakeGH(), res=res, today=dt.date(2026, 12, 31))
    assert o['pairs'] == [{'rid': R1, 'sha': SHA1, 'k': 1}]
    _c, o = planned(tmp_path, FakeGH(), res=res, today=dt.date(2027, 1, 1))
    assert o['pairs'] == []


@pytest.mark.parametrize('history,want', [
    ([], 1), (['partial'], 2), (['failed'], 2), (['no_key'], 2), (['bad_input'], None), (['ok'], None),
    (['partial', 'ok', 'failed'], None), (['partial'] * 3, 4), (['partial'] * 3 + ['failed'], None),
    (['failed', 'bad_input'], None),
])
def test_attempt_rule_auto(tmp_path, history, want):
    gh = FakeGH()
    for k, st in enumerate(history, 1):
        attempt(gh, R1, SHA1, k, st)
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert o['pairs'] == ([] if want is None else [{'rid': R1, 'sha': SHA1, 'k': want}])


def test_unreadable_attempt_skips_the_pair(tmp_path):
    gh = FakeGH()
    gh.files[B.result_path(R1, SHA1, 1)] = json.dumps({'rid': R1, 'draft_sha': 'e' * 40, 'attempt': 1,
                                                       'status': 'failed'}).encode()
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1), (R2, SHA2)]))
    assert o['pairs'] == [{'rid': R2, 'sha': SHA2, 'k': 1}]


def test_listing_failure_fails_closed(tmp_path):
    res = results(tmp_path, [(R1, SHA1)])
    for pre in ('git/trees', 'actions/workflows', 'branches'):
        gh = FakeGH()
        gh.fail[f'repos/{REPO}/{pre}'] = (1, 'gh: Server Error (HTTP 500)')
        assert run_plan(gh, res=res) == 1, pre
    gh = FakeGH()
    gh.truncated = True
    assert run_plan(gh, res=res) == 1


# ── dispatch ────────────────────────────────────────────────────────────

def test_dispatch_ok_only_for_a_reviewed_pair(tmp_path):
    res = results(tmp_path, [(R1, SHA1)])
    _c, o = planned(tmp_path, FakeGH(branch=False), event='workflow_dispatch', rid=R1, sha=SHA1, res=res)
    assert o['pairs'] == [{'rid': R1, 'sha': SHA1, 'k': 1}]
    assert run_plan(FakeGH(), event='workflow_dispatch', rid=R1, sha=SHA2, res=res) == 1


def test_dispatch_after_bad_input_and_before_start_is_allowed(tmp_path):
    gh = FakeGH()
    attempt(gh, R1, SHA1, 1, 'bad_input')
    _c, o = planned(tmp_path, gh, event='workflow_dispatch', rid=R1, sha=SHA1, res=results(tmp_path, [(R1, SHA1)]))
    assert o['pairs'] == [{'rid': R1, 'sha': SHA1, 'k': 2}]
    old = 'us-2026-11-20-111111111111'
    _c, o = planned(tmp_path, FakeGH(), event='workflow_dispatch', rid=old, sha=SHA1,
                    res=results(tmp_path, [(old, SHA1)]), today=dt.date(2026, 11, 22))
    assert o['pairs'] == [{'rid': old, 'sha': SHA1, 'k': 1}]


@pytest.mark.parametrize('rid,sha', [
    ('us-2026-12-01-11111111111', SHA1), ('US-2026-12-01-111111111111', SHA1),
    ('us-2026-12-01-111111111111\n', SHA1), ('us-2026-12-01-111111111111', 'A' * 40),
    ('kr-2026-12-01-111111111111', SHA1), ('us-2026-10-01-111111111111', SHA1),
    ('us-2026-13-45-111111111111', SHA1), ('', ''),
])
def test_dispatch_refused(tmp_path, rid, sha):
    assert run_plan(FakeGH(), event='workflow_dispatch', rid=rid, sha=sha,
                    res=results(tmp_path, [(R1, SHA1)])) == 1


@pytest.mark.parametrize('history', [['ok'], ['failed'] * 4])
def test_dispatch_refused_when_done(tmp_path, history):
    gh = FakeGH()
    for k, st in enumerate(history, 1):
        attempt(gh, R1, SHA1, k, st)
    assert run_plan(gh, event='workflow_dispatch', rid=R1, sha=SHA1, res=results(tmp_path, [(R1, SHA1)])) == 1


def test_dispatch_regex_matches_review_yml():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, '..', '.github', 'workflows', 'review.yml'), encoding='utf-8') as fh:
        text = fh.read()
    # review.yml 은 2026-11-28 부터 us-news(US 뉴스·산업 브리프)도 받는다 — Jev 는 그대로 us|kr|jp 만(설계 v1.3 §2.4).
    # 그래서 같은 글자 대조 대신: Jev 가 받는 요청 ID 는 review.yml 도 받고, review.yml 이 더 받는 것은 us-news·kr-news(11/30) 뿐이다.
    import re
    import subprocess
    pat = re.search(r"echo \"\$RID\" \| grep -Eq '([^']+)'", text).group(1)
    assert P.DISPATCH_SHA.pattern in text
    for rid in ('us-2026-11-25-0123456789ab', 'kr-2026-11-25-0123456789ab', 'jp-2026-11-25-0123456789ab',
                'us-news-2026-11-25-0123456789ab', 'kr-news-2026-11-25-0123456789ab', 'us-2026-11-25-0123'):
        yml = subprocess.run(['grep', '-Eq', pat], input=rid, text=True).returncode == 0
        jev = bool(P.DISPATCH_RID.fullmatch(rid))
        assert yml == (jev or rid.startswith(('us-news-', 'kr-news-'))), rid


def test_unknown_event_refused():
    assert run_plan(FakeGH(), event='push') == 1


# ── 재실행 막기(v7 §1) ─────────────────────────────────────────────────

@pytest.mark.parametrize('n', ['2', '3', '', 'x'])
def test_rerun_does_nothing(tmp_path, n):
    gh = FakeGH()
    out = tmp_path / 'gho'
    assert run_plan(gh, res=results(tmp_path, [(R1, SHA1)]), out=out, attempt_no=n) == 0
    assert 'count=0' in out.read_text() and 'resend=[]' in out.read_text() and 'cap=0' in out.read_text()
    assert gh.calls == []


# ── 월 상한과 끄기(v7 §1) ───────────────────────────────────────────────

def _runs(gh, n, start=1000):
    gh.runs.extend(range(start, start + n))


def test_minutes_bound_is_explicit():
    import yaml
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, '..', '.github', 'workflows', 'jev.yml'), encoding='utf-8') as fh:
        jobs = yaml.safe_load(fh)['jobs']
    assert jobs['plan']['timeout-minutes'] == P.PLAN_MINUTES
    assert jobs['ask']['timeout-minutes'] == P.ASK_MINUTES
    assert jobs['notices']['timeout-minutes'] == P.NOTICE_MINUTES
    per_run = P.PLAN_MINUTES + P.MAX_PAIRS * P.ASK_MINUTES + P.NOTICE_MINUTES
    assert P.MAX_PAIRS == 1 and per_run == 11
    assert P.MEASURED_RUN_MINUTES <= per_run      # 실측은 최악보다 클 수 없다
    assert P.RUN_CAP * P.MEASURED_RUN_MINUTES <= P.MINUTES_BUDGET == 540 and P.RUN_CAP == 180


def test_below_cap_does_not_disable(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP - 2)
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert o['pairs'] and o['cap'] == '0' and not gh.disabled


def test_the_cap_run_asks_and_disables_and_announces(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP - 1)
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert o['pairs'] == [{'rid': R1, 'sha': SHA1, 'k': 1}] and o['cap'] == '1' and gh.disabled


def test_over_the_cap_asks_nothing_and_disables_again(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP)
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert o['pairs'] == [] and o['cap'] == '0' and gh.disabled          # 안내는 상한째 실행이 한 번만


def test_over_the_cap_refuses_dispatch(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP + 3)
    _c, o = planned(tmp_path, gh, event='workflow_dispatch', rid=R1, sha=SHA1, res=results(tmp_path, [(R1, SHA1)]))
    assert o['pairs'] == [] and gh.disabled


def test_disable_failure_still_plans_within_cap_and_is_loud(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP - 1)
    gh.fail[f'repos/{REPO}/actions/workflows/jev.yml/disable'] = (1, 'gh: Forbidden (HTTP 403)')
    logs = []
    out = tmp_path / 'gho'
    assert run_plan(gh, res=results(tmp_path, [(R1, SHA1)]), out=out, logs=logs) == 0
    assert any(str(x).startswith('::error::') for x in logs)


def test_current_run_is_not_counted_twice(tmp_path):
    gh = FakeGH()
    _runs(gh, P.RUN_CAP - 2)
    gh.runs.append(77)
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]), run_id=77)
    assert o['cap'] == '0' and not gh.disabled
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]), run_id=78)
    assert o['cap'] == '1' and gh.disabled


def test_runs_are_paginated():
    gh = FakeGH()
    _runs(gh, 250)
    assert jev_gh.month_runs(REPO, '2026-12-01', run=gh) == 250
    assert [int(q['page']) for q in gh.run_queries] == [1, 2, 3]
    assert all(q['created'] == '%3E%3D2026-12-01' for q in gh.run_queries)


def test_failed_result_write_still_counts(tmp_path):
    gh = FakeGH()
    res = results(tmp_path, [(R1, SHA1)])
    for i in range(P.RUN_CAP - 1):
        _c, o = planned(tmp_path, gh, res=res)
        assert o['pairs'] == [{'rid': R1, 'sha': SHA1, 'k': 1}], i
        gh.runs.append(5000 + i)
    _c, o = planned(tmp_path, gh, res=res)
    assert o['cap'] == '1' and gh.disabled


def test_month_start_is_utc_first_day():
    assert P.month_start(dt.date(2026, 12, 31)) == '2026-12-01'


# ── 알림 다시 내기(v7 §2) ──────────────────────────────────────────────

def test_failed_notice_is_resent_with_the_next_name(tmp_path):
    gh = FakeGH()
    r = attempt(gh, R1, SHA1, 1, 'ok')
    notice_rec(gh, r, 0, 'failed', http=0)
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert o['resend'] == [{'result': r, 'notice': jev_gh.notice_of(r, 1),
                            'prev_id': '2026-12-10:jev-list:20261201-aaaaaaaaaaaa-a1', 'prev_http': 0}]
    assert gh.graphql_calls == 1


def test_result_without_any_notice_is_sent(tmp_path):
    gh = FakeGH()
    r = attempt(gh, R1, SHA1, 1, 'partial')
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert o['resend'][0]['notice'] == jev_gh.notice_of(r, 0) and o['resend'][0]['prev_id'] is None


def test_accepted_anywhere_in_the_chain_stops_resending(tmp_path):
    gh = FakeGH()
    r = attempt(gh, R1, SHA1, 1, 'ok')
    notice_rec(gh, r, 0, 'failed')
    notice_rec(gh, r, 1, 'accepted')
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert o['resend'] == []


def test_resends_stop_after_three(tmp_path):
    gh = FakeGH()
    r = attempt(gh, R1, SHA1, 1, 'ok')
    for n in range(4):
        notice_rec(gh, r, n, 'failed')
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert o['resend'] == []


def test_at_most_two_resends_per_run_oldest_first(tmp_path):
    gh = FakeGH()
    rs = [attempt(gh, rid, sha, 1, 'ok') for rid, sha in ((R3, SHA3), (R1, SHA1), (R2, SHA2))]
    for r in rs:
        notice_rec(gh, r, 0, 'failed')
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert [x['result'] for x in o['resend']] == [rs[1], rs[2]]


def test_each_attempt_has_its_own_chain(tmp_path):
    gh = FakeGH()
    r1 = attempt(gh, R1, SHA1, 1, 'partial')
    r2 = attempt(gh, R1, SHA1, 2, 'ok')
    notice_rec(gh, r1, 0, 'failed')
    notice_rec(gh, r2, 0, 'accepted')
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert [x['result'] for x in o['resend']] == [r1]          # a1 의 다름이 a2 접수로 묻히지 않는다


def test_old_results_are_not_resent(tmp_path):
    gh = FakeGH()
    r = attempt(gh, R1, SHA1, 1, 'ok')
    notice_rec(gh, r, 0, 'failed')
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]), today=dt.date(2027, 1, 5))
    assert o['resend'] == []


def test_notice_read_failure_does_not_block_planning(tmp_path):
    gh = FakeGH()
    r = attempt(gh, R2, SHA2, 1, 'ok')
    notice_rec(gh, r, 0, 'failed')
    gh.fail['graphql'] = (1, 'gh: Server Error (HTTP 502)')
    _c, o = planned(tmp_path, gh, res=results(tmp_path, [(R1, SHA1)]))
    assert o['resend'] == [] and o['pairs'] == [{'rid': R1, 'sha': SHA1, 'k': 1}]


def test_a_news_brief_review_result_is_not_a_jev_candidate(tmp_path):
    """뉴스 글 검토(us-news-…)는 Jev 대상이 아니다(설계 v1.3 §2.4 — Jev 는 바꾸지 않는다)."""
    import json as _json
    res = tmp_path / 'results'
    res.mkdir()
    for rid in ('us-news-2026-11-25-0123456789ab', 'us-2026-11-25-0123456789ab'):
        (res / f'{rid}.json').write_text(_json.dumps({'request_id': rid, 'draft_sha': 'a' * 40, 'status': 'reviewed'}))
    got = [rid for _d, rid, _s in P.candidates(str(res), dt.date(2026, 11, 26))]
    assert got == ['us-2026-11-25-0123456789ab']
