"""Private, short-lived handoffs between isolated retry sessions."""
from datetime import datetime, timedelta
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
from zipfile import ZipFile

from retry_bridge import REPO

LIMIT = 48_000_000


def artifact(tag):
    return 'retry-' + sha256(tag.encode()).hexdigest()


def save(bridge, name, owner, repair):
    state = dict(name=name, owner=owner, repair=repair, base=bridge.base, pending=bridge.pending,
                 saved=bridge.saved, dispatched=bridge.dispatched, drafts=bridge.drafts, jobs=bridge.jobs,
                 parent=int(os.environ['GITHUB_RUN_ID']))
    raw = json.dumps(state,allow_nan=False).encode()
    # Validate the full payload and reserve space for the numeric job id before dispatch.
    if len(raw) > LIMIT - 1024:
        raise ValueError('Handoff too large')
    path = Path(os.environ['RUNNER_TEMP'],'retry.json')
    path.write_bytes(raw)
    bridge.dispatch_pending()
    if bridge.pending[2] is not None:
        state['pending'] = bridge.pending
        path.write_bytes(json.dumps(state).encode())
    with open(os.environ['GITHUB_OUTPUT'],'a') as stream:
        print('handoff='+artifact(bridge.pending[1]),file=stream)
        if bridge.pending[2] is not None:
            print(f'child={bridge.pending[2]}',file=stream)
        else:
            print('::warning::Missing run ID. Scheduled callback check required.')


def check_event(row, state):
    workflow, tag, run = state['pending']
    if (row['event'] != 'workflow_dispatch' or row['status'] != 'completed' or row['run_attempt'] != 1
            or row['head_branch'] != 'main' or row['actor']['login'] != 'github-actions[bot]'
            or row['repository']['full_name'] != REPO or row['head_repository']['full_name'] != REPO
            or row['path'] != '.github/workflows/'+workflow or row['display_title'].split()[-1] != tag
            or (run is not None and row['id'] != run)):
        raise ValueError('Unexpected callback')


def api(path):
    return subprocess.check_output(['gh','api','repos/'+REPO+'/actions/'+path],timeout=40)


def login_blocks(now):
    """Only a failed retry on our own main can defer another retry."""
    label = 'astra-login-required'
    markers = []
    try:
        for item in json.loads(api('artifacts?name='+label))['artifacts']:
            if (item['name'] != label or item['expired']
                    or now-datetime.fromisoformat(item['created_at']) >= timedelta(days=1)):
                continue
            run = json.loads(api('runs/'+str(int(item['workflow_run']['id']))))
            if (run['path']=='.github/workflows/astra-retry.yml' and run['head_branch']=='main'
                    and run['head_repository']['full_name']==REPO and run['conclusion']=='failure'
                    and run['event'] in ('workflow_dispatch','workflow_run') and run['run_attempt']==1):
                markers.append(int(item['id']))
    except (OSError,subprocess.SubprocessError,ValueError,KeyError,TypeError):
        print('::warning::Could not check login status. Keeping scheduled retries enabled.')
    return markers


def callback(probe):
    if os.getenv('GITHUB_EVENT_NAME') == 'workflow_run':
        return json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_bytes())['workflow_run']
    run = os.getenv('COMPLETED_RUN')
    if not run:
        return None
    if (probe or os.getenv('GITHUB_EVENT_NAME') != 'workflow_dispatch'
            or not run.isascii() or not run.isdigit() or run.startswith('0') or len(run) > 20):
        raise ValueError('Invalid callback')
    row = json.loads(api('runs/' + run))
    if row['id'] != int(run):
        raise ValueError('Unexpected callback ID')
    return row


def load(row):
    label = artifact(row['display_title'].split()[-1])
    items = json.loads(api('artifacts?name='+label))['artifacts']
    found = [x for x in items if x['name']==label and not x['expired']]
    if not found:
        return None
    item, = found
    parent = json.loads(api('runs/'+str(int(item['workflow_run']['id']))))
    if (parent['path'] != '.github/workflows/astra-retry.yml' or parent['head_branch'] != 'main'
            or parent['event'] not in ('workflow_dispatch','workflow_run') or parent['run_attempt'] != 1
            or parent['head_repository']['full_name'] != REPO or parent['conclusion'] != 'success'
            or item['size_in_bytes'] > LIMIT):
        raise ValueError('Untrusted retry handoff')
    with ZipFile(BytesIO(api(f"artifacts/{int(item['id'])}/zip"))) as z:
        if z.namelist() != ['retry.json'] or z.getinfo('retry.json').file_size > LIMIT:
            raise ValueError('Invalid retry handoff')
        state = json.loads(z.read('retry.json'))
    if state['parent'] != parent['id']:
        raise ValueError('Wrong retry parent')
    check_event(row,state)
    return state


def adopt(name, owner, git, lease, lock, now):
    # A fresh checkout may adopt only a live, unmarked lease. renew performs the CAS.
    git('fetch','-q','origin','refs/heads/locks/'+name)
    if git('rev-parse','FETCH_HEAD').decode().strip() != owner:
        raise ValueError('Retry lease moved')
    stamp, subject = git('log','-1','--format=%ct %s',owner).decode().strip().split(' ',1)
    if not (0 <= now-int(stamp) < 105*60 and subject.startswith('lock '+name+' ') and ' state=' not in subject):
        raise ValueError('Expired or marked retry lease')
    lease.write_text(owner)
    lock('renew',name)
