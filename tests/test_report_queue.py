"""All writers sharing the report account must preserve pending requests."""
from pathlib import Path

import yaml


def test_report_queue_preserves_pending_requests():
    consumers = set()
    for file in (Path(__file__).resolve().parents[1] / '.github/workflows').glob('*.yml'):
        workflow = yaml.safe_load(file.read_text())
        for owner in (workflow, *workflow['jobs'].values()):
            group = owner.get('concurrency', {})
            if 'codex-report-auth' not in str(group):
                continue
            assert isinstance(group, dict), file.name
            assert group.get('queue') == 'max', file.name
            assert 'cancel-in-progress' not in group, file.name
            consumers.add(file.stem)
    assert {'ja-cloud', 'jp-native', 'jp-daily-shadow', 'codex-report-replay'} <= consumers
