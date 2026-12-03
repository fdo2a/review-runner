"""jev.yml 의 안전 경계 — 열쇠는 한 단계 env 에만, main 의 코드만, 공개 레포 없음, 작업마다 권한."""
import os
import re

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
WF = os.path.join(ROOT, '.github', 'workflows', 'jev.yml')


def load():
    with open(WF, encoding='utf-8') as fh:
        text = fh.read()
    doc = yaml.safe_load(text)
    doc['on'] = doc.pop(True, doc.get('on'))        # PyYAML 은 `on:` 을 True 로 읽는다
    return text, doc


def steps(doc):
    for jname, job in doc['jobs'].items():
        for st in job.get('steps', []):
            yield jname, st


MONTHLY = os.path.join(ROOT, '.github', 'workflows', 'jev-monthly.yml')
KEYS = {'TYPESAFE_API_KEY': [('ask', 'ask Jev')],
        'JEV_SUBMIT_KEY': [('ask', 'notify'), ('notices', 'notify')],
        'ALERTS_WORKER_URL': [('ask', 'notify'), ('notices', 'notify')]}


def load_monthly():
    with open(MONTHLY, encoding='utf-8') as fh:
        text = fh.read()
    doc = yaml.safe_load(text)
    doc['on'] = doc.pop(True, doc.get('on'))
    return text, doc


def test_triggers():
    text, doc = load()
    on = doc['on']
    assert set(on) == {'workflow_run', 'workflow_dispatch'}           # v7 §1 — 검토가 끝나면 자동(클라우드)
    assert on['workflow_run'] == {'workflows': ['prepub-review'], 'types': ['completed']}
    assert set(on['workflow_dispatch']['inputs']) == {'request_id', 'draft_sha'}
    with open(os.path.join(ROOT, '.github', 'workflows', 'review.yml'), encoding='utf-8') as fh:
        assert yaml.safe_load(fh)['name'] == 'prepub-review'


def test_concurrency_and_workflow_permissions():
    _t, doc = load()
    assert doc['concurrency'] == {'group': 'jev', 'cancel-in-progress': False}
    assert doc['permissions'] == {}


def test_job_permissions_and_timeouts():
    _t, doc = load()
    jobs = doc['jobs']
    assert set(jobs) == {'plan', 'ask', 'notices'}
    assert jobs['plan']['permissions'] == {'contents': 'read', 'actions': 'write'}     # 상한에서 끄기
    assert jobs['ask']['permissions'] == {'contents': 'write'}
    assert jobs['notices']['permissions'] == {'contents': 'write'}
    assert (jobs['plan']['timeout-minutes'], jobs['ask']['timeout-minutes'], jobs['notices']['timeout-minutes']) \
        == (1, 8, 2)
    assert jobs['ask']['needs'] == 'plan' and jobs['notices']['needs'] == 'plan'
    st = jobs['ask']['strategy']
    assert st['max-parallel'] == 1 and st['fail-fast'] is False
    assert 'fromJSON(needs.plan.outputs.matrix)' in st['matrix']
    assert "needs.plan.outputs.count != '0'" in jobs['ask']['if']
    assert "needs.plan.outputs.resend != '[]'" in jobs['notices']['if'] and "cap == '1'" in jobs['notices']['if']


def test_rerun_guard_on_every_job():
    _t, doc = load()
    for name, job in doc['jobs'].items():
        assert job['if'].startswith('github.run_attempt == 1'), name
    first = doc['jobs']['ask']['steps'][0]
    assert first['env'] == {'ATTEMPT': '${{ github.run_attempt }}'} and 'exit 1' in first['run']
    plan_run = doc['jobs']['plan']['steps'][1]['run']
    assert '--run-attempt "$GITHUB_RUN_ATTEMPT"' in plan_run


def test_keys_only_in_their_steps():
    text, doc = load()
    code = '\n'.join(l for l in text.splitlines() if not l.lstrip().startswith('#'))
    assert code.count('secrets.') == 5
    seen = {k: [] for k in KEYS}
    for jname, st in steps(doc):
        env = st.get('env') or {}
        for k, v in env.items():
            if 'secrets.' in str(v):
                assert k in KEYS and v == '${{ secrets.%s }}' % k, (jname, k)
                seen[k].append((jname, st.get('name')))
        held = [k for k in KEYS if k in env]
        if held:
            assert 'GH_TOKEN' not in env and 'GITHUB_TOKEN' not in env       # 열쇠 단계엔 GitHub 토큰 없음
            assert 'gh ' not in st['run'] and 'git ' not in st['run']
        if 'TYPESAFE_API_KEY' in env:
            assert set(env) == {'TYPESAFE_API_KEY', 'RID', 'SHA', 'K'}
            assert st['run'].strip().startswith('python3 bin/jev_bind.py')
        if 'JEV_SUBMIT_KEY' in env:
            assert 'TYPESAFE_API_KEY' not in env and 'ALERTS_WORKER_URL' in env
            assert st['run'].strip().startswith('python3 bin/jev_notify.py')
    assert seen == KEYS
    for jname, job in doc['jobs'].items():
        assert 'env' not in job
    assert 'env' not in doc


def test_notify_comes_after_the_result_is_written_and_is_recorded():
    _t, doc = load()
    names = [st.get('name') for st in doc['jobs']['ask']['steps']]
    assert names.index('write the result to jev-results (never overwrite)') < names.index('notify') \
        < names.index('record the notice (never overwrite)')
    assert names[-1] == 'record the notice (never overwrite)'
    rec = doc['jobs']['ask']['steps'][-1]
    assert 'jev_gh.py put-notice' in rec['run']
    nst = [st.get('name') for st in doc['jobs']['notices']['steps']]
    assert nst[1:] == ['fetch the results to send again (and the drafts Jev saw)', 'notify', 'record the notices (never overwrite)']


def test_checkout_is_main_without_credentials_and_never_another_repo():
    text, doc = load()
    checkouts = [(j, st) for j, st in steps(doc) if str(st.get('uses', '')).startswith('actions/checkout')]
    assert [j for j, _ in checkouts] == ['plan', 'ask', 'notices']
    for _j, st in checkouts:
        w = st['with']
        assert w == {'ref': 'main', 'persist-credentials': False}
    for _j, st in steps(doc):
        uses = st.get('uses')
        assert uses is None or uses == 'actions/checkout@v4'


def test_monthly_only_enables_jev():
    text, doc = load_monthly()
    assert doc['permissions'] == {'actions': 'write'}
    assert set(doc['on']) == {'schedule', 'workflow_dispatch'}
    assert doc['on']['schedule'] == [{'cron': '5 0 1 * *'}]
    (job,) = doc['jobs'].values()
    assert 'permissions' not in job and job['timeout-minutes'] == 1
    (st,) = job['steps']
    assert 'uses' not in st                                            # 아무것도 체크아웃하지 않는다
    assert st['run'].strip() == 'gh workflow enable jev.yml -R "$GITHUB_REPOSITORY"'
    assert st['env'] == {'GH_TOKEN': '${{ github.token }}'}
    assert 'secrets.' not in text and 'checkout' not in text


def test_plan_disables_only_jev_yml():
    import sys
    sys.path.insert(0, os.path.join(ROOT, 'bin'))
    from jev_fakes import FakeGH, REPO
    import jev_gh
    gh = FakeGH()
    jev_gh.disable_workflow(REPO, gh)
    assert gh.calls == [('PUT', f'repos/{REPO}/actions/workflows/jev.yml/disable')]


def test_no_public_repo_anywhere():
    text, _doc = load()
    assert 'fdo2a.github.io' not in text and 'github.com/' not in text
    for name in os.listdir(os.path.join(ROOT, 'bin')):
        if name.startswith('jev_'):
            with open(os.path.join(ROOT, 'bin', name), encoding='utf-8') as fh:
                assert 'fdo2a.github.io' not in fh.read(), name


def test_runs_only_runner_code_and_no_expression_in_run():
    _t, doc = load()
    for _j, st in steps(doc):
        run = st.get('run')
        if run is None:
            continue
        assert '${{' not in run, st.get('name')                    # 입력·행렬 값은 env 로만
        for cmd in re.findall(r'python3\s+(\S+)', run):
            assert cmd.startswith('bin/jev_'), cmd
        assert 'git clone' not in run and 'git fetch' not in run and 'npm' not in run and 'pip' not in run


def test_writes_go_to_jev_results_only():
    text, doc = load()
    assert 'git push' not in text and 'HEAD:main' not in text
    names = [st.get('name') for _j, st in steps(doc)]
    assert 'write the result to jev-results (never overwrite)' in names
    import sys
    sys.path.insert(0, os.path.join(ROOT, 'bin'))
    import jev_gh
    assert jev_gh.BRANCH == 'jev-results'


def test_gh_token_steps_do_not_hold_the_key():
    _t, doc = load()
    for _j, st in steps(doc):
        env = st.get('env') or {}
        if 'GH_TOKEN' in env:
            assert env['GH_TOKEN'] == '${{ github.token }}'
            assert not set(KEYS) & set(env)


def test_untouched_files():
    import subprocess
    got = subprocess.run(['git', '-C', ROOT, 'diff', '--stat', 'origin/main', '--', '.github/workflows/review.yml',
                          'bin/run_review.py', 'bin/assemble.py'], capture_output=True, text=True)
    assert got.returncode == 0 and got.stdout == ''


def test_news_review_does_not_wake_jev():
    """뉴스 검토 완료로 깨어나면 plan 부터 건너뛴다 — 이름표는 review.yml run-name 의 요청 ID(2026-11-28)."""
    import jev_gh
    text, doc = load()
    assert doc['run-name'] == 'jev-binding ${{ github.event.workflow_run.display_title || inputs.request_id }}'
    assert doc['jobs']['plan']['if'] == "github.run_attempt == 1" + ''.join(
        f" && !contains(github.event.workflow_run.display_title, '{m}')" for m in jev_gh.SKIP_RUN_MARKS)
    for name in ('ask', 'notices'):                  # plan 이 건너뛰면 따라 건너뛴다(always() 없음)
        assert doc['jobs'][name]['needs'] == 'plan' and 'always()' not in doc['jobs'][name]['if']
    with open(os.path.join(ROOT, '.github', 'workflows', 'review.yml'), encoding='utf-8') as fh:
        assert yaml.safe_load(fh)['run-name'] == 'prepub-review ${{ inputs.request_id }}'
    def skipped(title):
        return any(m in title for m in jev_gh.SKIP_RUN_MARKS)
    for rid in ('us-news-2026-12-01-0123456789ab', 'kr-2026-12-01-0123456789ab', 'kr-news-2026-12-01-0123456789ab',
                'jp-2026-12-01-0123456789ab', 'us-weekly-2026-11-27-0123456789ab', 'kr-weekly-2026-11-27-0123456789ab',
                'jp-weekly-2026-11-27-0123456789ab'):
        assert skipped('jev-binding prepub-review ' + rid), rid           # KR 일간·KR 뉴스(11/30)·일본 일간(12/03)도 건너뛴다
    assert not skipped('jev-binding prepub-review us-2026-12-01-0123456789ab')
    assert not skipped('jev-binding us-2026-12-01-0123456789ab')          # 손 재실행(inputs.request_id)
