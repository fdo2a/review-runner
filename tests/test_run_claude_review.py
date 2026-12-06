import json
import subprocess

import pytest

from test_run_review import RID, SHA, bundle, h
import run_claude_review as claude

TOKEN = 'test-claude-subscription-token-value'


def args(tmp_path, *, tamper=False, local=False):
    b = bundle(tmp_path, tamper=tamper)
    manifest = json.loads((b / 'manifest.json').read_bytes())
    manifest['post_path'] = 'posts/2026-11-07.html'
    (b / 'manifest.json').write_text(json.dumps(manifest))
    post = tmp_path / 'tree' / manifest['post_path']
    post.parent.mkdir()
    post.write_bytes((b / 'post.html').read_bytes())
    return ['--request-id', RID, '--draft-sha', SHA, '--bundle', str(b),
            '--workdir', str(tmp_path / 'tree'), '--out', str(tmp_path / 'result.json'),
            *(['--local-login'] if local else [])]


def answer(text='지적 없음\n=== 문체 지적 ===\n없음', **fields):
    return json.dumps({'subtype': 'success', 'is_error': False, 'result': text} | fields)


def invoke(tmp_path, monkeypatch, run, **kw):
    monkeypatch.setenv('CLAUDE_CODE_OAUTH_TOKEN', TOKEN)
    monkeypatch.setenv('GH_TOKEN', 'github-credential')
    monkeypatch.setenv('ANTHROPIC_API_KEY', 'billable-key')
    assert claude.main(args(tmp_path, **kw), run=run) == 0
    return json.loads((tmp_path / 'result.json').read_text())


def test_claude_reads_only_inputs_and_binds_result_to_manifest(tmp_path, monkeypatch):
    def run(command, **options):
        assert command[command.index('--tools') + 1] == 'Read,Glob,Grep'
        assert command[command.index('--permission-mode') + 1] == 'dontAsk'
        assert json.loads(command[command.index('--settings') + 1])['permissions']['blockReadsOutsideWorkingDirectories']
        assert options['cwd'] == tmp_path / 'tree'
        assert options['env']['CLAUDE_CODE_OAUTH_TOKEN'] == TOKEN
        assert not {'GH_TOKEN', 'ANTHROPIC_API_KEY'}.intersection(options['env'])
        return subprocess.CompletedProcess(command, 0, answer(), '')

    result = invoke(tmp_path, monkeypatch, run)
    assert result['status'] == 'reviewed'
    assert result['reviewer'] == 'claude'
    assert result['request_id'] == RID and result['draft_sha'] == SHA
    assert result['manifest_sha256'] == h((tmp_path / 'b' / 'manifest.json').read_bytes())


@pytest.mark.parametrize('code,response,state', [
    (0, answer('지적 없음'), 'not_reviewed'),
    (0, answer('지적 없음\n=== 문체 지적 ===\n없음', permission_denials=[{'tool_name': 'Read'}]), 'not_reviewed'),
    (1, answer('You have hit your usage limit', is_error=True), 'limit'),
    (1, answer(f'Auth failed {TOKEN}', is_error=True), 'failed'),
    (0, answer(f'지적 없음 {TOKEN}\n=== 문체 지적 ==='), 'suspicious_output'),
])
def test_failed_or_suspicious_run_has_no_review(tmp_path, monkeypatch, code, response, state):
    def run(command, **options):
        return subprocess.CompletedProcess(command, code, response, '')

    result = invoke(tmp_path, monkeypatch, run)
    assert result['status'] == state
    assert 'review' not in result and TOKEN not in json.dumps(result)


def test_changed_draft_is_never_sent_to_model(tmp_path, monkeypatch):
    def run(*args, **kw):
        pytest.fail('tampered bundle reached Claude')

    assert invoke(tmp_path, monkeypatch, run, tamper=True)['status'] == 'manifest_mismatch'


def test_local_review_uses_native_login_instead_of_ci_token(tmp_path, monkeypatch):
    def run(command, **options):
        assert 'CLAUDE_CODE_OAUTH_TOKEN' not in options['env']
        return subprocess.CompletedProcess(command, 0, answer(), '')

    assert invoke(tmp_path, monkeypatch, run, local=True)['status'] == 'reviewed'
