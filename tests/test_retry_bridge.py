from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
import json
from base64 import b64encode
import time
import sys
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'bin'))
import retry_bridge as mod

RID='kr-2026-12-21-abcdef123456'
OID='a'*40


@pytest.fixture
def bridge(tmp_path,monkeypatch):
    api=Mock(side_effect=[(None,'HTTP 503'),({},'')])
    monkeypatch.setitem(sys.modules,'scripts.prepub',SimpleNamespace(submit=SimpleNamespace(_api=api)))
    b=mod.Bridge(tmp_path,'kr','2026-12-21','b'*40)
    b.uploads[OID]={f'drafts/{RID}/manifest.json'}
    b.drafts[OID]={RID:'c'*64}
    return b,api


def test_retry_resends_only_unconfirmed_dispatch(bridge):
    b,api=bridge
    args={'api':['-X','POST',f'repos/{mod.REPO}/actions/workflows/review.yml/dispatches','--include',
                 '-f','ref=main','-f',f'inputs[request_id]={RID}','-f',f'inputs[draft_sha]={OID}']}
    assert b.handle(args)[0]==1 and not b.sent
    assert b.handle(args)[0]==b.handle(args)[0]==0
    assert api.call_count==2 and api.call_args.kwargs['body']['inputs']['retry'] is True


@pytest.mark.parametrize('mismatch',['request_id','draft_sha','model','reviewer',None])
def test_approval_is_bound_to_exact_dispatch(bridge,mismatch,monkeypatch):
    b,_=bridge
    b.sent.add(RID)
    b.dispatched[RID]={'inputs':{'draft_sha':OID}}
    row=dict(request_id=RID,draft_sha=OID,reviewer='codex',model='gpt-6.3-astra',status='reviewed')
    if mismatch:
        row[mismatch]='old'
    monkeypatch.setattr(mod.subprocess,'run',lambda *a,**kw:SimpleNamespace(returncode=0,stdout=json.dumps(row)))
    args=dict(api=['-H','Accept: application/vnd.github.raw',f'repos/{mod.REPO}/contents/results/{RID}.json'])
    if mismatch in ('request_id','draft_sha'):
        with pytest.raises(ValueError):
            b.handle(args)
    else:
        b.handle(args)
    assert b.approved==({} if mismatch else {RID:(OID,'c'*64)})


def test_unrelated_run_and_links_are_not_read(bridge,tmp_path):
    b,_=bridge
    with pytest.raises(ValueError):
        b.handle(dict(api=['-X','GET',f'repos/{mod.REPO}/actions/runs/1000']))
    link=tmp_path/'link'
    link.symlink_to(__file__)
    with pytest.raises(OSError):
        mod.read_file(link,4096)


def test_resume_only_after_matching_accepted_request(bridge):
    b,api=bridge
    with pytest.raises(ValueError):
        b.handle(dict(suspend={}))
    args=dict(ref='main',inputs=dict(request_id=RID,draft_sha=OID))
    api.side_effect=[({'workflow_run_id':41},'')]
    b.detached=True
    b.drafts[OID][RID]=mod.sha256(b'original').hexdigest()
    b.post('actions/workflows/review.yml/dispatches',args)
    assert not api.called
    row=dict(request_id=RID,draft_sha=OID,state='submitted',deadline=time.time()+200,
             source_html_sha256=b.drafts[OID][RID])
    files={'status.json':b64encode(json.dumps(row).encode()).decode(),
           'original.html':b64encode(b'original').decode()}
    with pytest.raises(mod.Suspend):
        b.handle(dict(suspend=files))
    b.dispatch_pending()
    assert api.call_args.kwargs['body'] == {**b.dispatched[RID],'return_run_details':True}
    assert 'return_run_details' not in b.dispatched[RID]
    assert b.pending == ('review.yml',RID,41)
    assert b.saved[RID]==files and api.call_count==1


def test_checkpoint_cannot_replace_checkout(bridge,tmp_path):
    b,_=bridge
    b.saved={RID:{'../../site/.git/config':'e30='}}
    with pytest.raises(ValueError):
        b.restore_files(tmp_path)
    b.saved={RID:{'status.json':'e30='}}
    b.restore_files(tmp_path)
    assert (tmp_path/'resume'/RID/'status.json').read_bytes()==b'{}'


@pytest.mark.parametrize('issue',['key','pin','delivery','deadline','invalid',None])
def test_validate_before_spending_on_author(bridge,issue):
    b,api=bridge
    api.side_effect=[({'workflow_run_id':43},'')]
    b.detached=True
    tag='f'*32
    args=dict(ref='main',inputs=dict(kind='kr',key=b.key,commit=b.base,delivery_id=tag,
                                     research_sha256=mod.sha256(b'{}').hexdigest()))
    b.post('actions/workflows/codex-report-replay.yml/dispatches',args)
    req=dict(delivery=tag,key=b.key,kind='kr',pin=b.base,deadline=time.time()+100,research=args['inputs']['research_sha256'])
    if issue:
        req[issue]=time.time()+8000 if issue=='deadline' else 'wrong'
    files={'request.json':b64encode(json.dumps(req).encode()).decode(),'input.json':'e30='}
    if issue=='invalid':
        files['../escape']='e30='
    with pytest.raises(mod.Suspend):
        b.handle(dict(suspend=files))
    assert not api.called
    if issue:
        with pytest.raises(ValueError):
            b.dispatch_pending()
        assert not api.called
    else:
        b.dispatch_pending()
        assert api.call_count==1 and b.pending[-1]==43


def test_native_pause_requires_original_request(bridge):
    b,api=bridge
    b.kind='jp_daily'
    b.detached=True
    tag='jpd-'+b.day+'-123-4'
    b.uploads[OID]={f'jp-native/{tag}/request.json'}
    args=dict(ref='main',inputs=dict(run_id=tag,request_sha=OID,site_sha=b.base,data_sha=b.base))
    b.post('actions/workflows/jp-native.yml/dispatches',args)
    files={'native-request.json':'e30=', 'native-dispatch.json':b64encode(json.dumps(
        dict(deadline=time.time()+91*60)).encode()).decode()}
    with pytest.raises(mod.Suspend):
        b.handle(dict(suspend=files))
    b.native_digest='d'*64
    with pytest.raises(ValueError):
        b.dispatch_pending()
    assert not api.called
    b.native_digest=mod.sha256(b'{}').hexdigest()
    api.side_effect=[({},'')]
    b.dispatch_pending()
    assert b.pending==('jp-native.yml',tag,None) and api.call_count==1


def test_us_correction_requires_original_dispatch_and_unchanged_inputs(bridge,monkeypatch):
    _,api=bridge
    daily=pytest.importorskip('scripts.ci.us_daily_delivery')
    b=mod.Bridge(None,'us','2026-12-30','b'*40)
    b.detached=True
    inputs=dict(kind='us',key=b.key,commit='a'*40,delivery_id='c'*32,research_sha256='d'*64)
    body=dict(ref='main',inputs=inputs)
    path='actions/workflows/codex-report-replay.yml/dispatches'
    monkeypatch.setattr(daily,'compatible',lambda req,remote:True)
    with pytest.raises(ValueError):
        b.post(path,body)
    b.dispatched['old']=dict(inputs=inputs|dict(delivery_id='e'*32))
    monkeypatch.setattr(daily,'compatible',lambda req,remote:False)
    with pytest.raises(ValueError):
        b.post(path,body)
    monkeypatch.setattr(daily,'compatible',lambda req,remote:True)
    assert b.post(path,body)[0]==0 and not api.called


@pytest.mark.parametrize("kind,section,queue", [
    ("us","us",False), ("weekly","us-weekly",False), ("us","us-news",True), ("kr","kr",True)])
def test_detached_us_review_does_not_queue_behind_authors(bridge,kind,section,queue):
    b,_=bridge
    b.kind=kind
    b.detached=True
    tag=RID.replace('kr-',section+'-')
    b.drafts[OID]={tag:'c'*64}
    b.uploads[OID]={f'drafts/{tag}/manifest.json'}
    b.post('actions/workflows/review.yml/dispatches',dict(ref='main',inputs=dict(request_id=tag,draft_sha=OID)))
    assert b.dispatched[tag]['inputs']['retry'] is queue
