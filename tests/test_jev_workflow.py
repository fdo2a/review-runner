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


def test_triggers():
    _t, doc = load()
    on = doc['on']
    assert set(on) == {'workflow_run', 'workflow_dispatch'}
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
    assert set(jobs) == {'plan', 'ask'}
    assert jobs['plan']['permissions'] == {'contents': 'read', 'actions': 'read'}
    assert jobs['plan']['timeout-minutes'] == 1
    assert jobs['ask']['permissions'] == {'contents': 'write'}
    assert jobs['ask']['timeout-minutes'] == 8
    assert jobs['ask']['needs'] == 'plan'
    st = jobs['ask']['strategy']
    assert st['max-parallel'] == 1 and st['fail-fast'] is False
    assert 'fromJSON(needs.plan.outputs.matrix)' in st['matrix']
    assert "needs.plan.outputs.count != '0'" in jobs['ask']['if']


def test_key_only_in_one_step_env():
    text, doc = load()
    code = '\n'.join(l for l in text.splitlines() if not l.lstrip().startswith('#'))
    assert code.count('secrets.') == 1 and code.count('TYPESAFE_API_KEY') == 2   # env 이름과 값
    holders = []
    for jname, st in steps(doc):
        env = st.get('env') or {}
        if any('secrets.' in str(v) for v in env.values()):
            holders.append((jname, st.get('name')))
            assert set(env) == {'TYPESAFE_API_KEY', 'RID', 'SHA', 'K'}          # GitHub 토큰 없음
            assert env['TYPESAFE_API_KEY'] == '${{ secrets.TYPESAFE_API_KEY }}'
            assert st['run'].strip().startswith('python3 bin/jev_bind.py')
            assert 'gh ' not in st['run'] and 'git ' not in st['run']
    assert holders == [('ask', 'ask Jev')]
    for jname, job in doc['jobs'].items():
        assert 'env' not in job
    assert 'env' not in doc


def test_checkout_is_main_without_credentials_and_never_another_repo():
    text, doc = load()
    checkouts = [(j, st) for j, st in steps(doc) if str(st.get('uses', '')).startswith('actions/checkout')]
    assert [j for j, _ in checkouts] == ['plan', 'ask']
    for _j, st in checkouts:
        w = st['with']
        assert w == {'ref': 'main', 'persist-credentials': False}
    for _j, st in steps(doc):
        uses = st.get('uses')
        assert uses is None or uses == 'actions/checkout@v4'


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
            assert 'TYPESAFE_API_KEY' not in env


def test_untouched_files():
    import subprocess
    got = subprocess.run(['git', '-C', ROOT, 'diff', '--stat', 'origin/main', '--', '.github/workflows/review.yml',
                          'bin/run_review.py', 'bin/assemble.py'], capture_output=True, text=True)
    assert got.returncode == 0 and got.stdout == ''
