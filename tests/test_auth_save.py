"""Exercise the actual Actions save scripts with a rejected GitHub write."""
import json
import os
from pathlib import Path
import subprocess

import pytest
import yaml

FLOWS = Path(__file__).resolve().parents[1] / '.github/workflows'
SAVES = {f'{p.stem}/{name}': step for p in FLOWS.glob('*.yml')
         for name, job in yaml.safe_load(p.read_text())['jobs'].items()
         for step in job.get('steps', [])
         if 'CODEX_AUTH_WRITER_PAT' in str(step.get('env', {})) and p.stem != 'codex-writer-check'}


@pytest.mark.parametrize('job', sorted(SAVES))
def test_rejected_save_fails_loudly(job, tmp_path):
    step = SAVES[job]
    script = step['run']
    # Only synthetic credentials. Stub Linux utilities and the three review retries.
    mock = """
    gh() { cat >/dev/null; touch "$RUNNER_TEMP/attempted"; return 1; }
    sleep() { :; }
    sha256sum() { return 1; }
    base64() { cat "$2" ; }
    """
    data = json.dumps({'tokens': {'access_token':'FAKE-ACCESS','refresh_token':'FAKE-REFRESH'}})
    for folder in ('report-auth', 'replay-auth'):
        (tmp_path/folder).mkdir()
        (tmp_path/folder/'auth.json').write_text(data)
        (tmp_path/(folder+'.sha256')).touch()
    for name in ('new_auth.b64','renew.b64'):
        (tmp_path/name).write_text('FAKE-ACCESS')
    (tmp_path/'result.json').write_text('{"auth_refreshed":true}')
    result = subprocess.run(['bash', '-eo', 'pipefail', '-c', mock+script],
                            env={'PATH':os.environ['PATH'], 'RUNNER_TEMP':str(tmp_path),
                                 'GITHUB_REPOSITORY':'example/test'}, text=True, capture_output=True)
    assert (tmp_path/'attempted').exists()
    assert result.returncode != 0 and not step.get('continue-on-error')
    assert '::error title=Codex login save failed::' in result.stdout
    assert 'FAKE-' not in result.stdout+result.stderr
    if job == 'review/review':
        assert json.loads((tmp_path/'result.json').read_text())['auth_saved'] is False


def test_all_login_writers_are_covered():
    assert len(SAVES) == 8
    assert all('always()' in step['if'] for step in SAVES.values())


@pytest.mark.parametrize('job', sorted(SAVES))
@pytest.mark.parametrize('unchanged', [False, True])
def test_no_renewal_does_not_write_or_alert(job, unchanged, tmp_path):
    if unchanged:
        for folder in ('report-auth', 'replay-auth'):
            (tmp_path/folder).mkdir()
            (tmp_path/folder/'auth.json').write_text('{}')
            (tmp_path/(folder+'.sha256')).touch()
    mock = """
    gh() { touch "$RUNNER_TEMP/attempted"; return 1; }
    sha256sum() { return 0; }
    """
    result = subprocess.run(['bash','-eo','pipefail','-c',mock+SAVES[job]['run']],
                            env={'PATH':os.environ['PATH'], 'RUNNER_TEMP':str(tmp_path)},
                            text=True, capture_output=True)
    assert not (tmp_path/'attempted').exists()
    assert result.returncode == 0 and '::error' not in result.stdout


def test_review_can_save_even_without_result(tmp_path):
    new = tmp_path/'new_auth.b64'
    new.write_text('FAKE')
    result = subprocess.run(['bash','-eo','pipefail','-c',
                             'gh() { cat >/dev/null; touch "$RUNNER_TEMP/attempted"; }\n'
                             + SAVES['review/review']['run']],
                            env={'PATH':os.environ['PATH'], 'RUNNER_TEMP':str(tmp_path)},
                            text=True, capture_output=True)
    assert result.returncode == 0 and '::error' not in result.stdout
    assert (tmp_path/'attempted').exists() and not new.exists()


def test_writer_check_only_touches_canary(tmp_path):
    flow = yaml.safe_load((FLOWS/'codex-writer-check.yml').read_text())
    assert flow['permissions'] == {}
    job = flow['jobs']['check']
    assert 'refs/heads/main' in job['if']
    step, = job['steps']
    assert set(step['env']) == {'GH_TOKEN'}
    assert not step.get('continue-on-error')
    mock = 'gh() { cat >/dev/null; echo "$@"; return 1; }\n'
    result = subprocess.run(['bash','-eo','pipefail','-c',mock+step['run']],
                            env={'PATH':os.environ['PATH'], 'GITHUB_REPOSITORY':'example/test'},
                            text=True, capture_output=True)
    assert result.returncode and '::error title=Codex login save failed::' in result.stdout
    assert 'secret set CODEX_WRITER_CHECK --repo example/test' in result.stdout
