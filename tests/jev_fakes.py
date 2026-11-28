"""Jev 시험용 가짜 — `gh api` 와 Jev 전송. 실제 API 는 부르지 않는다."""
import base64
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'bin'))

REPO = 'fdo2a/review-runner'
BRANCH = 'jev-results'


class FakeGH:
    """러너 레포 하나를 흉내 낸다: drafts 커밋의 파일, jev-results 가지의 파일·커밋."""

    def __init__(self, branch=True):
        self.drafts = {}            # (sha, 'drafts/<rid>/<file>') -> bytes
        self.files = {}             # jev-results 경로 -> bytes
        self.commits = []           # 메시지들(이번 달)
        self.branch = branch
        self.calls = []
        self.fail = {}              # 경로 접두 -> (code, stderr) 강제 실패
        self.truncated = False
        self.runs = []              # 이번 달 jev.yml 실행 id(만든 순서와 무관)
        self.run_queries = []
        self.disabled = False
        self.graphql_calls = 0

    def _resp(self, code=0, out=b'', err=''):
        return subprocess.CompletedProcess([], code, out, err.encode())

    def _json(self, obj):
        return self._resp(0, json.dumps(obj).encode())

    def _404(self):
        return self._resp(1, b'', 'gh: Not Found (HTTP 404)')

    def __call__(self, cmd, capture_output=True, input=None, timeout=None, **kw):
        assert cmd[:2] == ['gh', 'api']
        args = cmd[2:]
        method, raw, path, i, fields = 'GET', False, None, 0, {}
        while i < len(args):
            a = args[i]
            if a == '-f':
                k, _, v = args[i + 1].partition('=')
                fields[k] = v
                i += 2
            elif a == '-X':
                method = args[i + 1]
                i += 2
            elif a == '-H':
                raw = raw or 'raw' in args[i + 1]
                i += 2
            elif a == '--input':
                i += 2
            else:
                path = a
                i += 1
        self.calls.append((method, path))
        for pre, (code, err) in self.fail.items():
            if path.startswith(pre):
                return self._resp(code, b'', err)
        body = json.loads(input.decode()) if input else None
        if path == 'graphql':
            import re
            self.graphql_calls += 1
            q = fields['query']
            assert f'repository(owner:"{REPO.split("/")[0]}",name:"{REPO.split("/")[1]}")' in q
            out = {}
            for alias, expr in re.findall(r'(f\d+):object\(expression:"([^"]+)"\)', q):
                ref, _, fp = expr.partition(':')
                assert ref == BRANCH
                out[alias] = {'text': self.files[fp].decode()} if fp in self.files else None
            return self._json({'data': {'repository': out}})
        base = f'repos/{REPO}/'
        assert path.startswith(base), path
        p = path[len(base):]
        route, _, query = p.partition('?')
        q = dict(kv.split('=', 1) for kv in query.split('&')) if query else {}
        if route == f'branches/{BRANCH}':
            return self._json({'name': BRANCH}) if self.branch else self._404()
        if route == f'git/trees/{BRANCH}':
            if not self.branch:
                return self._404()
            return self._json({'truncated': self.truncated,
                               'tree': [{'path': f, 'type': 'blob'} for f in self.files]})
        if route == 'actions/workflows/jev.yml/disable' and method == 'PUT':
            self.disabled = True
            return self._resp(0, b'')
        if route == 'actions/workflows/jev.yml/runs':
            self.run_queries.append(q)
            per, page = int(q.get('per_page', 30)), int(q.get('page', 1))
            rows = self.runs[(page - 1) * per:page * per]
            return self._json({'total_count': len(self.runs), 'workflow_runs': [{'id': r} if isinstance(r, int) else {'id': r[0], 'display_title': r[1]} for r in rows]})
        if route == 'commits':
            if not self.branch:
                return self._404()
            return self._json([{'commit': {'message': m}} for m in self.commits[:int(q.get('per_page', 30))]])
        if route.startswith('contents/') and method == 'GET':
            fp = route[len('contents/'):]
            ref = q.get('ref')
            if ref == BRANCH:
                if not self.branch or fp not in self.files:
                    return self._404()
                return self._resp(0, self.files[fp]) if raw else self._json({'path': fp})
            data = self.drafts.get((ref, fp))
            return self._resp(0, data) if data is not None else self._404()
        if route.startswith('contents/') and method == 'PUT':
            fp = route[len('contents/'):]
            if not self.branch:
                return self._resp(1, b'', 'gh: Branch not found (HTTP 404)')
            if fp in self.files and 'sha' not in body:
                return self._resp(1, b'', 'gh: Invalid request. "sha" wasn\'t supplied. (HTTP 422)')
            self.files[fp] = base64.b64decode(body['content'])
            self.commits.insert(0, body['message'])
            return self._json({'content': {'path': fp}})
        if route == 'git/blobs' and method == 'POST':
            self._blob = base64.b64decode(body['content'])
            return self._json({'sha': 'b' * 40})
        if route == 'git/trees' and method == 'POST':
            assert 'base_tree' not in body
            self._tree = body['tree']
            return self._json({'sha': 't' * 40})
        if route == 'git/commits' and method == 'POST':
            assert body['parents'] == []
            self._msg = body['message']
            return self._json({'sha': 'c' * 40})
        if route == 'git/refs' and method == 'POST':
            if self.branch:
                return self._resp(1, b'', 'gh: Reference already exists (HTTP 422)')
            self.branch = True
            self.files[self._tree[0]['path']] = self._blob
            self.commits.insert(0, self._msg)
            return self._json({'ref': body['ref']})
        raise AssertionError(f'unexpected gh call {method} {path}')


def answer(choice, probs=None, model='jev-1.14.0'):
    probs = probs or {o: (0.9 if o == choice else 0.05) for o in ('same', 'different', 'unclear')}
    return {'type': 'choice', 'choice': choice, 'probabilities': probs, 'confidence': 0.9}


class FakeJev:
    """요청마다 질문 이름 → 답. `script(n_of_question, round)` 가 답을 정한다."""

    def __init__(self, decide=None, model='jev-1.14.0', raise_kind=None):
        self.decide = decide or (lambda body, q: answer('same'))
        self.model = model
        self.raise_kind = raise_kind
        self.requests = []

    def __call__(self, body, key, timeout):
        import jev_bind
        self.requests.append((body, key))
        if self.raise_kind:
            raise jev_bind.JevError(self.raise_kind)
        answers = {}
        for q in body['questions']:
            a = self.decide(body, q)
            if a is not None:
                answers[q] = a
        model = self.model(len(self.requests)) if callable(self.model) else self.model
        return {'model': model, 'answers': answers}
