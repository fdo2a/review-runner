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
    monkeypatch.setattr(worker.retry_resume,'load',lambda event: dict(base='base',name='us-2026-12-30',owner='a'*40))
    monkeypatch.setattr(worker,'git',lambda *args: b'base' if args[0]=='rev-parse' else b'a'*40+b' refs/heads/locks/us-2026-12-30')
    monkeypatch.setattr(worker.retry_resume,'login_blocks',lambda now: [42])
    monkeypatch.setattr(worker,'target',lambda *args: pytest.fail('must not take a new lease'))
    worker.preflight('jp_daily','2026-12-28','',mode=='probe')
    assert (output.exists() and output.read_text()=='ready=true\n') is ready


def test_duplicate_resume_skips_before_install(tmp_path,monkeypatch):
    monkeypatch.setenv('RUNNER_TEMP',str(tmp_path))
    monkeypatch.setenv('GITHUB_OUTPUT',str(tmp_path/'out'))
    monkeypatch.setattr(worker.retry_resume,'callback',lambda _: {'conclusion':'success'})
    monkeypatch.setattr(worker.retry_resume,'load',lambda _: dict(base='base',owner='a'*40,name='us-2026-12-30'))
    monkeypatch.setattr(worker,'git',lambda *a: b'b'*40+b' refs/heads/locks/us-2026-12-30')
    monkeypatch.setattr(worker,'main',lambda *a: pytest.fail('must not adopt a replaced lease'))
    worker.preflight('resume','','',False)
    assert not (tmp_path/'out').exists()


def test_callback_waits_without_auth_lock_and_uses_only_receipt(tmp_path):
    import subprocess
    import yaml
    workflow=Path(__file__).resolve().parents[1]/'.github/workflows/astra-retry.yml'
    flow=yaml.safe_load(workflow.read_text())
    jobs=flow['jobs']
    assert jobs['retry'].get('permissions',flow['permissions'])['actions']=='write'
    wait=jobs['wait_child']
    assert wait['permissions']=={'actions':'read'} and 'concurrency' not in wait
    assert jobs['retry']['needs']=='wait_child' and 'skipped' in jobs['retry']['if']
    step=jobs['retry']['steps'][-1]
    assert 'success()' in step['if'] and step['env']['GH_TOKEN']=='${{ github.token }}'
    stub='gh() { echo "$*" >>calls; echo completed; }\n'
    for script in (wait['steps'][0]['run'],step['run']):
        subprocess.run(['bash','-ec',stub+script],env=dict(CHILD='42',GITHUB_REPOSITORY='example/test'),
                       cwd=tmp_path,check=True)
    calls=(tmp_path/'calls').read_text().splitlines()
    assert len(calls)==2 and 'actions/runs/42' in calls[0]
    assert 'astra-retry.yml' in calls[1] and 'completed_run=42' in calls[1] and 'probe=false' in calls[1]


def test_resume_only_compatible_us_brief(monkeypatch):
    from scripts.ci import us_daily_delivery
    monkeypatch.setattr(us_daily_delivery,'compatible',lambda req,remote: req==dict(key='2026-12-30',pin='a'*40) and remote=='b'*40)
    inputs=dict(kind='us',key='2026-12-30',commit='a'*40)
    state=dict(name='us-2026-12-30',base='a'*40,dispatched={'id':{'inputs':inputs}})
    assert worker.same_inputs(state,'b'*40)
    assert not worker.same_inputs(state,'c'*40)
    for change in [dict(kind='us-news'),dict(key='2026-12-29'),dict(commit='c'*40)]:
        assert not worker.same_inputs(dict(state,dispatched={'id':{'inputs':inputs|change}}),'b'*40)
    assert not worker.same_inputs(dict(state,name='kr-2026-12-30'),'b'*40)


def test_resume_after_two_independent_updates(monkeypatch):
    from scripts.ci import us_daily_delivery
    day = '2026-12-30'
    pin, saved, latest = ('a'*40, 'b'*40, 'c'*40)
    state = dict(name='us-'+day, base=saved, dispatched={
        'id': {'inputs': dict(kind='us',key=day,commit=pin)}})
    links = {(pin, saved), (saved, latest), (pin, latest)}
    monkeypatch.setattr(us_daily_delivery, 'compatible',
                        lambda req, remote: (req['pin'], remote) in links or req['pin']==remote)
    assert worker.same_inputs(state, latest)
    for link in list(links):
        links.remove(link)
        assert not worker.same_inputs(state, latest)
        links.add(link)


def test_us_continuation_uses_only_active_requests():
    import json
    bridge = Mock(kind='us')
    bridge.dispatched = {'original': {'inputs': dict(kind='us', commit='a'*40)},
                         'old_review': {'inputs': dict(draft_sha='b'*40)},
                         'correction': {'inputs': dict(kind='us', commit='a'*40)},
                         'review': {'inputs': dict(draft_sha='c'*40)}}
    bridge.saved = json.loads(json.dumps(dict.fromkeys(list(bridge.dispatched)[:3], {})))
    prompt = worker.resume_steps(bridge)
    assert '../resume/correction/' in prompt and '--data-commit '+'a'*40 in prompt
    assert '../resume/original/' not in prompt and '../resume/old_review/' not in prompt
    assert 'prepub_review.py wait' not in prompt
    bridge.saved['review'] = {}
    prompt = worker.resume_steps(bridge)
    assert 'prepub_review.py wait' in prompt and '../resume/review/' in prompt
    assert '../resume/old_review/' not in prompt
    bridge.kind = 'kr'
    assert 'For every completed author request' in worker.resume_steps(bridge)


def test_preparation_changes_refresh_once_before_initial_worker(tmp_path):
    import subprocess
    import yaml
    flow=Path(__file__).resolve().parents[1]/'.github/workflows/astra-retry.yml'
    steps=yaml.safe_load(flow.read_text())['jobs']['retry']['steps']
    pos=next(i for i,s in enumerate(steps) if s.get('id')=='worker')
    step=steps[pos-1]
    assert step['working-directory']=='site' and 'secrets.' not in str(step)
    for cond in ("steps.preflight.outputs.ready == 'true'", "!inputs.probe", "github.event_name == 'workflow_dispatch'", "inputs.completed_run == ''"):
        assert cond in step['if']
    def git(cwd,*args):
        return subprocess.check_output(['git','-c','user.name=test','-c','user.email=test@example.org',*args],cwd=cwd,text=True).strip()
    git(tmp_path,'init','-q','-b','main')
    git(tmp_path,'commit','--allow-empty','-qm','original')
    site=tmp_path/'site'
    git(tmp_path,'clone','-q','.',str(site))
    git(tmp_path,'commit','--allow-empty','-qm','new')
    cmd=['bash','-e','-c',step['run']]
    subprocess.run(cmd,cwd=site,check=True)
    assert git(site,'rev-parse','HEAD')==git(tmp_path,'rev-parse','HEAD')
    git(site,'commit','--allow-empty','-qm','local')
    git(tmp_path,'commit','--allow-empty','-qm','other')
    assert subprocess.run(cmd,cwd=site).returncode!=0


def test_japan_weekly_requires_unique_author_and_compatible_history(monkeypatch):
    from scripts.ci import weekly_delivery
    pin,saved,base = 'a'*40,'b'*40,'c'*40
    inputs = dict(kind='jp-weekly',key='2026-W52',commit=pin)
    state = dict(name='japan-2026-W52',base=saved,dispatched={'one':{'inputs':inputs}})
    links={(pin,saved),(saved,base),(pin,base)}
    monkeypatch.setattr(weekly_delivery,'japan_compatible',lambda a,b:(a,b) in links,raising=False)
    assert worker.same_inputs(state,base)
    assert not worker.same_inputs(dict(state,dispatched={}),base)
    assert not worker.same_inputs(dict(state,dispatched={'x':{'inputs':inputs},'y':{'inputs':inputs}}),base)
    for edge in list(links):
        links.remove(edge)
        assert not worker.same_inputs(state,base)
        links.add(edge)
