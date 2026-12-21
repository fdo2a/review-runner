"""Narrow transport for an offline Codex run. Never execute a command from the mailbox."""
from base64 import b64decode
from datetime import date
from hashlib import sha256
from pathlib import Path
import json
import os
import re
import stat
import subprocess
import tempfile

REPO = "fdo2a/review-runner"
SOURCES = {
    "us": ("us", "us-news"), "kr": ("kr", "kr-news"), "jp_daily": ("jp",),
    "weekly": ("us-weekly", "kr-weekly"), "japan": ("jp-weekly",)
}


def read_file(path, limit):
    # The sandbox may write untrusted files but cannot make the broker follow links.
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), 'rb') as src:
        info = os.fstat(src.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > limit:
            raise ValueError("Invalid exchange file")
        data = src.read(limit+1)
        if len(data)>limit:
            raise ValueError("Oversized exchange file")
        return data


class Bridge:
    def __init__(self, folder, kind, key, base):
        self.folder, self.kind, self.key, self.base = folder, kind, key, base
        self.day = date.fromisocalendar(int(key[:4]),int(key[-2:]),5).isoformat() if '-W' in key else key
        self.sections = SOURCES[kind]
        self.uploads, self.sent, self.approved = {}, set(), {}
        self.drafts, self.dispatched, self.jobs, self.artifacts = {}, {}, {}, set()

    def upload(self, branch, files):
        from scripts.prepub import submit
        if not files or len(files)>32:
            raise ValueError("Invalid upload")
        with tempfile.TemporaryDirectory() as td:
            staged, drafts = {}, {}
            for i,(path,encoded) in enumerate(files.items()):
                data=b64decode(encoded,validate=True)
                if branch=='drafts':
                    m=re.fullmatch(r'drafts/([a-z-]+)-(\d{4}-\d\d-\d\d)-([a-f0-9]{12})/(?:manifest.json|post.html|prompt.txt|research_notes.md|ev\d\d)',path)
                    if m and path.endswith('/manifest.json'):
                        row=json.loads(data)
                        tag=path.split('/')[1]
                        if (row['request_id']!=tag or row['section']!=m[1] or row['date']!=self.day
                                or not re.fullmatch('[a-f0-9]{64}',row['source_html_sha256'])):
                            raise ValueError("Invalid manifest")
                        drafts[tag]=row['source_html_sha256']
                    if not (m and m[1] in self.sections and m[2]==self.day):
                        if not (self.kind=='jp_daily' and re.fullmatch(r'jp-native/[a-zA-Z0-9_-]+/request\.json',path)):
                            raise ValueError("Wrong draft")
                        obj=json.loads(data)
                        if obj['script_commit']!=self.base or obj['input_commit']!=self.base:
                            raise ValueError("Wrong Japan source")
                elif self.kind not in ('us','kr') or not re.fullmatch(self.kind+r'-input-[0-9a-f]{32}',branch) or path!='input.json':
                    raise ValueError("Wrong input branch")
                dest=Path(td)/str(i)
                dest.write_bytes(data)
                staged[path]=str(dest)
            oid=submit.upload(staged,branch,"Retry evidence",clone=os.environ['RETRY_PRIVATE_CLONE'])
            self.uploads[oid]=set(files)
            self.drafts[oid]=drafts
            return 0,oid,''

    def post(self, path, body):
        from scripts.prepub import submit
        if body['ref']!='main':
            raise ValueError("Wrong ref")
        inputs=body['inputs']
        if path=='actions/workflows/jp-native.yml/dispatches':
            if (self.kind!='jp_daily' or set(inputs)!={'site_sha','data_sha','request_sha','run_id'}
                    or inputs['site_sha']!=self.base or inputs['data_sha']!=self.base
                    or f"jp-native/{inputs['run_id']}/request.json" not in self.uploads[inputs['request_sha']]):
                raise ValueError("Wrong native worker")
            tag=inputs['run_id']
        elif path=='actions/workflows/codex-report-replay.yml/dispatches':
            pin=self.base
            if inputs['kind'] in self.sections and inputs['kind'].endswith('-news'):
                from scripts.ci import regular_delivery as regular
                pin=regular.wire.git('log','-1','--diff-filter=A','--format=%H',self.base,'--',
                                     regular.report_path(inputs['kind'][:2], self.day))
                if not pin or (pin!=self.base and not regular.compatible(inputs['kind'],pin,self.base)):
                    raise ValueError("Original news snapshot unavailable")
            if (inputs['kind'] not in self.sections or inputs['key']!=self.key or inputs['commit']!=pin
                    or not re.fullmatch('[a-f0-9]{32}',inputs['delivery_id'])
                    or set(inputs)-{'kind','key','commit','delivery_id','research_sha256'}):
                raise ValueError("Wrong author inputs")
            tag=inputs['delivery_id']
        elif path=='actions/workflows/review.yml/dispatches':
            tag=inputs['request_id']
            if (not re.fullmatch(r'[a-z-]+-\d{4}-\d\d-\d\d-[a-f0-9]{12}',tag)
                    or f'drafts/{tag}/manifest.json' not in self.uploads[inputs['draft_sha']]):
                raise ValueError("Wrong reviewer inputs")
            body={'ref':'main','inputs':dict(request_id=tag,draft_sha=inputs['draft_sha'],retry=True)}
        else:
            raise ValueError("Unexpected workflow")
        if tag in self.sent and self.dispatched.get(tag)==body:
            return 0,'',''
        if tag in self.sent or len(self.sent)>=12:
            raise ValueError("Duplicate or excessive dispatch")
        res,err=submit._api('POST',path,subprocess.run,body=body)
        if res is None:
            return 1,'','HTTP 503' if re.search('50[0234]',err) else 'Dispatch failed'
        self.sent.add(tag)
        self.dispatched[tag]=body
        return 0,'',''

    def handle(self, req):
        if 'files' in req:
            return self.upload(req['branch'],req['files'])
        if 'artifact' in req:
            from base64 import b64encode
            aid=req['artifact']
            if aid not in self.artifacts:
                raise ValueError("Unknown recovery artifact")
            data=subprocess.check_output(['gh','api',f'repos/{REPO}/actions/artifacts/{aid}/zip'],
                                         timeout=25,stderr=subprocess.PIPE)
            if len(data)>12_000_000:
                raise ValueError("Oversize recovery artifact")
            return 0,b64encode(data).decode(),''
        args=req['api']
        if not isinstance(args,list) or not all(isinstance(v,str) for v in args):
            raise ValueError("Invalid request")
        raw=args[:2]==['-H','Accept: application/vnd.github.raw']
        if len(args)<3 or not args[2].startswith('repos/'+REPO+'/'):
            raise ValueError("Wrong repository")
        path=args[2][len('repos/'+REPO+'/'):]
        if args[:2]==['-X','POST']:
            if args[3:]==['--input','-']:
                return self.post(path,json.loads(req['body']))
            if (args[3:7]!=['--include','-f','ref=main','-f'] or len(args)!=10 or args[8]!='-f'
                    or path!='actions/workflows/review.yml/dispatches'):
                raise ValueError("Unexpected arguments")
            return self.post(path,dict(ref='main',inputs=dict(request_id=args[7].split('=',1)[1],
                                                             draft_sha=args[9].split('=',1)[1])))
        if len(args)!=3 or (not raw and args[:2]!=['-X','GET']):
            raise ValueError("Only read requests allowed")
        ok=re.fullmatch(r'(?:commits/(?:main|[0-9a-f]{40})|git/trees/[a-f0-9]{40}\?recursive=1|contents/\.github/workflows/jp-native.yml\?ref=(?:main|[a-f0-9]{40})|actions/runs/\d+(?:/attempts/\d+/jobs|/artifacts)?|actions/workflows/(?:codex-report-replay|jp-native|review)\.yml/runs\?[a-zA-Z0-9%&_=.+:-]+|contents/result\.zip\?ref=(?:daily|report|weekly|jp-native)-result-\d+-1)',path)
        if raw:
            match=re.fullmatch(r'contents/results/([\w-]+)\.json',path)
            if not match or match[1] not in self.sent:
                raise ValueError("Wrong result")
        elif not ok:
            raise ValueError("Unexpected API path")
        run=re.search(r'(?:^actions/runs/|-result-)([0-9]+)',path)
        if run and run[1] not in self.jobs:
            raise ValueError("Unknown run")
        p=subprocess.run(['gh','api',*args],text=True,capture_output=True,timeout=45)
        if p.returncode:
            return 1,'','HTTP 404' if '404' in p.stderr else 'Query failed'
        if path.startswith('actions/workflows/'):
            data=json.loads(p.stdout)
            jobs=[job for job in data['workflow_runs'] if job.get('head_branch')=='main'
                  and job.get('display_title','').split(' ')[-1] in self.sent]
            self.jobs.update({str(job['id']):job for job in jobs})
            return 0,json.dumps(dict(workflow_runs=jobs,total_count=len(jobs))),''
        if path.endswith('/artifacts'):
            self.artifacts.update(a['id'] for a in json.loads(p.stdout)['artifacts'] if a['name']=='private-replay')
        if raw:
            row=json.loads(p.stdout)
            tag=match[1]
            oid=self.dispatched[tag]['inputs']['draft_sha']
            if row.get('request_id')!=tag or row.get('draft_sha')!=oid:
                raise ValueError("Mismatched review")
            if row.get('status')=='reviewed' and row.get('model')=='gpt-6.3-astra' and row.get('reviewer')=='codex':
                self.approved[tag]=(oid,self.drafts[oid][tag])
        return 0,p.stdout,''

    def poll(self):
        for ask in self.folder.glob('*.ask'):
            if not re.fullmatch('[0-9a-f]{32}',ask.stem):
                continue
            try:
                response=self.handle(json.loads(read_file(ask,96_000_000)))
            except Exception as e:
                print('Denied retry operation',type(e).__name__,flush=True)
                response=1,'','Denied retry operation'
            ask.unlink(missing_ok=True)
            with tempfile.NamedTemporaryFile(dir=self.folder,delete=False) as f:
                f.write(json.dumps(response).encode())
            os.replace(f.name,ask.with_suffix('.reply'))
