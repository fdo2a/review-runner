from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[1] / '.github/workflows/jp-daily-shadow.yml'


def test_private_trial_has_no_periodic_trigger_or_repository_write_permission():
    text = WORKFLOW.read_text()
    assert '\n  workflow_dispatch:' in text
    assert '\n  schedule:' not in text
    assert 'contents: read' in text
    assert 'contents: write' not in text
    assert 'git push' not in text
    assert 'CODEX_AUTH_JSON_B64' not in text
    assert 'CLAUDE_CODE_OAUTH_TOKEN' in text


def test_author_and_reviewer_use_separate_jobs_and_only_share_the_bundle():
    text = WORKFLOW.read_text()
    author, reviewer = text.split('\n  review:', 1)
    assert 'jp_daily_shadow.py' in author
    assert 'CLAUDE_CODE_OAUTH_TOKEN' not in author
    assert 'CODEX_REPORT_AUTH_JSON_B64' not in reviewer
    assert 'needs: [inputs, author]' in reviewer
    assert 'bin/assemble.py' in reviewer
    assert 'bin/run_claude_review.py' in reviewer
    assert '/trial/bundle' in author
    assert '/trial/author' not in author
