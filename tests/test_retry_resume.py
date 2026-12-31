import json
from pathlib import Path
import sys
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'bin'))
import retry_resume as flow

def event():
    return dict(id=42, display_title='Weekly jp-weekly 2026-W51 '+'a'*32,
                event='workflow_dispatch',head_branch='main',run_attempt=1,
                path='.github/workflows/codex-report-replay.yml',
                head_repository=dict(full_name=flow.REPO),repository=dict(full_name=flow.REPO),
                actor=dict(login='github-actions[bot]'),status='completed',conclusion='success')


@pytest.mark.parametrize('bad',[dict(id=41),dict(event='push'),dict(run_attempt=2),
    dict(path='.github/workflows/review.yml'),dict(head_branch='dev'),
    dict(head_repository=dict(full_name='attacker/repo')),dict(display_title='Other tag')])
def test_only_original_worker_can_continue(bad):
    state=dict(pending=['codex-report-replay.yml','a'*32,42])
    flow.check_event(event(),state)
    with pytest.raises(ValueError):
        flow.check_event(event()|bad,state)


@pytest.mark.parametrize('age,tip,subject,ok',[
    (123,'a','lock japan-2026-W51 t',True),(91*60,'a','lock japan-2026-W51 t',True),(105*60,'a','lock japan-2026-W51 t',False),
    (123,'b','lock japan-2026-W51 t',False),(123,'a','held japan-2026-W51 t',False),
    (123,'a','lock japan-2026-W51 t state=judging',False)])
def test_adopt_only_fresh_unmarked_owner(tmp_path,age,tip,subject,ok):
    calls=[]
    def git(action,*args):
        return {'fetch':b'','rev-parse':tip.encode(),'log':('100 '+subject).encode()}[action]
    lease=tmp_path/'lease'
    def run():
        flow.adopt('japan-2026-W51','a',git,lease,lambda *args:calls.append(args),100+age)
    if ok:
        run()
        assert calls==[('renew','japan-2026-W51')] and lease.read_text()=='a'
    else:
        with pytest.raises(ValueError):
            run()
        assert not calls and not lease.exists()


def test_load_private_checkpoint_from_original_parent(tmp_path,monkeypatch):
    from zipfile import ZipFile
    from types import SimpleNamespace
    env = dict(RUNNER_TEMP=str(tmp_path), GITHUB_OUTPUT=str(tmp_path/'out'), GITHUB_RUN_ID='9')
    for k,v in env.items():
        monkeypatch.setenv(k,v)
    row=event()
    tag=row['display_title'].split()[-1]
    b=SimpleNamespace(base='b'*40,pending=('codex-report-replay.yml',tag,42),saved={tag:{'request.json':'e30='}},
                      dispatched={tag:{}},drafts={},jobs={})
    sent=[]
    def dispatch():
        sent.append(1)
        b.pending=('codex-report-replay.yml',tag,42)
    b.dispatch_pending=dispatch
    b.pending=('codex-report-replay.yml',tag,None)
    with monkeypatch.context() as mp:
        mp.setattr(flow,'LIMIT',1200)
        with pytest.raises(ValueError):
            flow.save(b,'japan-2026-W51','a'*40,False)
    assert not sent
    flow.save(b,'japan-2026-W51','a'*40,False)
    assert len(sent)==1
    with ZipFile(tmp_path/'a.zip','w') as z:
        z.write(tmp_path/'retry.json','retry.json')
    parent=row|dict(id=9,path='.github/workflows/astra-retry.yml')
    art=dict(id=1,name=flow.artifact(tag),workflow_run=dict(id=9),expired=False,size_in_bytes=500)
    def api(path):
        if path=='artifacts/1/zip':
            return (tmp_path/'a.zip').read_bytes()
        return json.dumps({'runs/9':parent,'artifacts?name='+art['name']:dict(artifacts=[art])}[path])
    monkeypatch.setattr(flow,'api',api)
    assert flow.load(row)['saved']==b.saved
    assert (tmp_path/'out').read_text().splitlines()==['handoff='+art['name'],'child=42']
    parent['path']='.github/workflows/unrelated.yml'
    with pytest.raises(ValueError):
        flow.load(row)


def test_explicit_callback_loads_id_from_github_only(monkeypatch):
    monkeypatch.setenv('GITHUB_EVENT_NAME', 'workflow_dispatch')
    monkeypatch.setenv('COMPLETED_RUN', '42')
    def api(path):
        assert path == 'runs/42'
        return json.dumps(event())
    monkeypatch.setattr(flow,'api',api)
    assert flow.callback(False) == event()
    with pytest.raises(ValueError):
        flow.callback(True)
    monkeypatch.setenv('COMPLETED_RUN', '../42')
    with pytest.raises(ValueError):
        flow.callback(False)


def test_only_recent_auth_failure_in_our_retry_workflow_pauses_new_work(monkeypatch):
    marker = dict(id=42,name='astra-login-required',expired=False,workflow_run=dict(id=9),
                  created_at='2026-12-30T10:00:00Z')
    run = event() | dict(id=9,path='.github/workflows/astra-retry.yml',conclusion='failure')
    def api(path):
        return json.dumps({'artifacts?name=astra-login-required':dict(artifacts=[marker]),
                           'runs/9':run}[path])
    monkeypatch.setattr(flow,'api',api)
    from datetime import datetime, timezone
    now = datetime(2026,12,31,9,tzinfo=timezone.utc)
    assert flow.login_blocks(now)==[42]
    for key,value in [('path','.github/workflows/review.yml'),('head_branch','other'),
                      ('conclusion','success'),('head_repository',dict(full_name='fork/repo'))]:
        with monkeypatch.context() as mp:
            mp.setitem(run,key,value)
            assert not flow.login_blocks(now)
    assert not flow.login_blocks(now.replace(hour=10))
    marker['expired']=True
    assert not flow.login_blocks(now)
    monkeypatch.setattr(flow,'api',lambda path: b'invalid')
    assert not flow.login_blocks(now)
