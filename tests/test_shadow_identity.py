import json

import pytest

from test_run_review import bundle
import run_claude_review as runner


def japan_bundle(tmp_path):
    path = bundle(tmp_path)
    manifest = path / 'manifest.json'
    data = json.loads(manifest.read_bytes())
    data.update(request_id='jp-2026-12-04-0123456789ab', section='jp', date='2026-12-04',
                data_commit='a' * 40, post_path='japan/daily/2026-12-04.html')
    manifest.write_text(json.dumps(data))
    return path


def test_shadow_identity_is_derived_from_the_bundle(tmp_path):
    path = japan_bundle(tmp_path)
    rid, digest = runner.shadow_identity(path, '2026-12-04', 'a' * 40)
    assert rid == 'jp-2026-12-04-0123456789ab'
    assert digest == runner.existing.sha256_file(path / 'manifest.json')[:40]
    assert (rid, digest) == runner.shadow_identity(path, '2026-12-04', 'a' * 40)


@pytest.mark.parametrize('session,sha', [('2026-12-03', 'a' * 40), ('2026-12-04', 'b' * 40)])
def test_shadow_identity_refuses_wrong_session_or_commit(tmp_path, session, sha):
    with pytest.raises(ValueError, match='Japan daily trial'):
        runner.shadow_identity(japan_bundle(tmp_path), session, sha)
