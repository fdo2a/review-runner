"""Run with the site checkout on PYTHONPATH, as in astra-retry.yml."""
from pathlib import Path
import sys
from unittest.mock import Mock

import pytest

pytest.importorskip('scripts.ci.retry_gate')
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'bin'))
import astra_retry as worker


@pytest.mark.parametrize('diagnostic,blocked', [
    ('{"type":"turn.failed","error":{"message":"401 Unauthorized private-text"}}',True),
    ('{"type":"error","message":"Your access token could not be refreshed. Please log out and sign in again."}',True),
    ('{"type":"item.completed","item":{"text":"401 Unauthorized"}}',False),
    ('{"type":"error","message":"network timeout"}',False),
])
def test_failed_codex_releases_lease_and_only_auth_stops_followup(tmp_path,monkeypatch,diagnostic,blocked):
    name = 'jpd-2026-12-28'
    monkeypatch.setattr(worker,"SITE",Path(worker.gate.__file__).resolve().parents[2])
    lease = tmp_path/'lease'
    cli = tmp_path/'codex'
    cli.write_text("#!/bin/sh\ncat >/dev/null\necho '"+diagnostic+"'\nexit 1\n")
    cli.chmod(0o700)
    monkeypatch.setenv('JA_CODEX_BIN',str(cli))
    monkeypatch.setattr(worker.retry_resume,'callback',lambda probe: None)
    monkeypatch.setattr(worker,'target',lambda *a: name)
    monkeypatch.setattr(worker.release,'lease_file',lambda *a: lease)
    def git(*args,**kwargs):
        if args[0]=='clone' and '--bare' not in args:
            Path(args[-1]).mkdir()
        return b'a'*40
    monkeypatch.setattr(worker,'git',git)
    def lock(action,key):
        if action=='release':
            lease.with_suffix('.released').write_text('b'*40)
    monkeypatch.setattr(worker,'lock',lock)
    monkeypatch.setattr(worker.release,'request',Mock())
    with pytest.raises(worker.translate.AuthExpired if blocked else RuntimeError) as exc:
        worker.main('jp_daily','2026-12-28','',False)
    assert 'private-text' not in str(exc.value)
    assert lease.with_suffix('.released').exists()
    assert worker.release.request.call_count == (0 if blocked else 1)


@pytest.mark.parametrize('mode,ready',[('fresh',False),('probe',True),('callback',True)])
def test_login_pause_preserves_probe_and_callback(monkeypatch,tmp_path,mode,ready):
    output=tmp_path/'out'
    monkeypatch.setenv('GITHUB_OUTPUT',str(output))
    monkeypatch.setenv('RUNNER_TEMP',str(tmp_path))
    row={'conclusion':'success'} if mode=='callback' else None
    monkeypatch.setattr(worker.retry_resume,'callback',lambda probe: row)
    monkeypatch.setattr(worker.retry_resume,'load',lambda event: {'base':'base'})
    monkeypatch.setattr(worker,'git',lambda *args: b'base')
    monkeypatch.setattr(worker.retry_resume,'login_blocks',lambda now: [42])
    monkeypatch.setattr(worker,'target',lambda *args: pytest.fail('must not take a new lease'))
    worker.preflight('jp_daily','2026-12-28','',mode=='probe')
    assert (output.exists() and output.read_text()=='ready=true\n') is ready
