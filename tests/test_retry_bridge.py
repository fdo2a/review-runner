from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
import json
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
