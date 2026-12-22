from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[1] / '.github/workflows/jp-daily-shadow.yml'


def test_only_pinned_main_inputs_reach_the_author():
    text = WORKFLOW.read_text()
    assert 'wait_for_kr.sh' not in text and 'needs.inputs' not in text
    assert 'inputs.data_commit' in text and '== current' not in text
    before = text.split('CODEX_REPORT_AUTH_JSON_B64')[0]
    assert 'f59512246ea4f0e418592918ef8c7a9b09b1b083' in before
    assert 'e849e33fe3af402dbf481f17e4f7b71749071417' in before
    assert 'case "$SOURCE_SHA" in' in before
    assert 'compare/$DATA_SHA...main' in before
    assert '.complete == true and .schema == 2 and .jgb_recollect == false' in before
    assert "github.ref == 'refs/heads/main'" in before
