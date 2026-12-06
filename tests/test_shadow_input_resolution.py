from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[1] / '.github/workflows/jp-daily-shadow.yml'


def test_timed_trial_waits_for_kr_and_pins_one_complete_snapshot():
    text = WORKFLOW.read_text()
    resolve, others = text.split('\n  author:', 1)
    assert 'wait_for_kr.sh' in resolve
    assert 'routine_due.py jp-session' in resolve
    assert '.complete == true and .schema == 2 and .jgb_recollect == false' in resolve
    assert 'CODEX_REPORT_AUTH_JSON_B64' not in resolve
    assert 'CLAUDE_CODE_OAUTH_TOKEN' not in resolve
    assert others.count('needs.inputs.outputs.data_commit') >= 2
