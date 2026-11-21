#!/usr/bin/env python3
"""Jev 작업의 GitHub 읽기·쓰기 — `gh api` 만(이 러너 레포 안에서만). 열쇠가 있는 단계에서는 부르지 않는다.

  jev_gh.py absent --repo R --rid RID --sha SHA --attempt K           # 결과 파일이 아직 없으면 0
  jev_gh.py fetch  --repo R --rid RID --sha SHA --out DIR             # 초안 manifest.json·post.html 을 그 커밋에서
  jev_gh.py put    --repo R --rid RID --sha SHA --attempt K --file F  # jev-results 가지에, 덮지 않고

- 초안은 `contents/drafts/<rid>/<file>?ref=<draft_sha>` 로만 읽는다(가지 이름으로 읽지 않는다). 404 면 `absent`
  표지를 남긴다 — 다음 단계가 `bad_input` 결과를 쓴다(그 커밋에 묶음이 없으면 다시 받아도 없다). 그 밖의 실패는
  아무것도 남기지 않고 실패로 끝난다(다음 실행이 다시 잡는다).
- 결과는 **`jev-results` 가지에만** 쓴다. main 에는 쓰지 않는다(`review.yml` 의 결과 push 와 부딪치지 않게).
  쓰기는 contents API 의 PUT 을 `sha` 없이 — 같은 경로가 이미 있으면 GitHub 가 거절한다(덮지 않음이 원자적이다).
  가지가 없으면 그 파일 하나로 부모 없는 첫 커밋을 지어 가지를 만든다.
- 한 시도 = 한 커밋, 커밋 메시지 `jev result <경로>`.
- 월 상한은 결과 커밋이 아니라 jev.yml 실행 수로 센다(`month_runs` — codex 구현 1회 #6).
"""
import argparse
import base64
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jev_bind  # noqa: E402

BRANCH = 'jev-results'
CALL_TIMEOUT = 60


class GhError(Exception):
    pass


def gh(args, run=subprocess.run, data=None):
    """→ (종료 코드, stdout 바이트, stderr 글). 404 는 stderr 에 「HTTP 404」."""
    try:
        out = run(['gh', 'api', *args], capture_output=True, input=data, timeout=CALL_TIMEOUT)
    except subprocess.TimeoutExpired:
        return 124, b'', 'timeout'
    err = out.stderr.decode('utf-8', 'replace') if isinstance(out.stderr, bytes) else (out.stderr or '')
    return out.returncode, out.stdout or b'', err


def is404(code, err):
    return code != 0 and 'HTTP 404' in err


def get_json(path, run=subprocess.run):
    """→ 사전·목록 | None(404). 그 밖의 실패는 GhError."""
    code, out, err = gh([path], run)
    if is404(code, err):
        return None
    if code:
        raise GhError(f'{path}: {err.strip()[-200:] or code}')
    try:
        return json.loads(out.decode('utf-8'))
    except ValueError:
        raise GhError(f'{path}: not JSON') from None


def get_raw(repo, path, ref, run=subprocess.run):
    """→ 바이트 | None(404)."""
    code, out, err = gh(['-H', 'Accept: application/vnd.github.raw', f'repos/{repo}/contents/{path}?ref={ref}'], run)
    if is404(code, err):
        return None
    if code:
        raise GhError(f'{path}@{ref}: {err.strip()[-200:] or code}')
    return out


def post_json(path, body, run=subprocess.run, method='POST'):
    code, out, err = gh(['-X', method, path, '--input', '-'], run, data=json.dumps(body).encode('utf-8'))
    if code:
        raise GhError(f'{method} {path}: {err.strip()[-200:] or code}')
    try:
        return json.loads(out.decode('utf-8') or '{}')
    except ValueError:
        raise GhError(f'{method} {path}: not JSON') from None


# ── P 가 쓰는 읽기 ─────────────────────────────────────────────────────────

def branch_exists(repo, run=subprocess.run):
    return get_json(f'repos/{repo}/branches/{BRANCH}', run) is not None


def result_paths(repo, run=subprocess.run):
    """jev-results 가지의 파일 경로 집합. 가지가 없으면 빈 집합. 잘린 목록은 GhError(닫힌 쪽으로)."""
    tree = get_json(f'repos/{repo}/git/trees/{BRANCH}?recursive=1', run)
    if tree is None:
        return set()
    if not isinstance(tree, dict) or tree.get('truncated') or not isinstance(tree.get('tree'), list):
        raise GhError('jev-results tree truncated or unreadable')
    return {e.get('path') for e in tree['tree'] if isinstance(e, dict) and e.get('type') == 'blob'}


RUNS_PER_PAGE = 100
MAX_RUN_PAGES = 20         # 2,000 실행 — 그보다 많으면 닫힌 쪽(셀 수 없다)


def month_runs(repo, month_start_date, exclude_id=None, run=subprocess.run):
    """이번 달(UTC) 만들어진 jev.yml 실행 수 — 이벤트·결과와 상관없이 전부(plan 만 돈 실행, 결과 쓰기에 실패한
    실행, 시간 초과로 끝난 실행 포함). `exclude_id` 는 지금 실행(목록에 이미 있을 수 있다). 쪽을 끝까지 넘긴다.
    목록을 못 읽거나(404 포함) 꼴이 어긋나면 GhError — 호출자는 아무것도 잡지 않는다."""
    ids = set()
    total = None
    for page in range(1, MAX_RUN_PAGES + 1):
        path = (f'repos/{repo}/actions/workflows/jev.yml/runs?created=%3E%3D{month_start_date}'
                f'&per_page={RUNS_PER_PAGE}&page={page}')
        got = get_json(path, run)
        if got is None:
            raise GhError('jev.yml runs: 404')
        rows = got.get('workflow_runs') if isinstance(got, dict) else None
        tc = got.get('total_count') if isinstance(got, dict) else None
        if not isinstance(rows, list) or type(tc) is not int:
            raise GhError('jev.yml runs listing unreadable')
        total = tc if total is None else max(total, tc)
        for r in rows:
            rid = r.get('id') if isinstance(r, dict) else None
            if type(rid) is not int:
                raise GhError('jev.yml run without id')
            ids.add(rid)
        if len(rows) < RUNS_PER_PAGE or len(ids) >= total:
            break
    else:
        raise GhError('too many jev.yml runs to count')
    mine = exclude_id is not None and exclude_id in ids
    ids.discard(exclude_id)
    # 목록 수와 total_count 중 큰 쪽 — 쪽을 넘기는 사이에 새 실행이 끼어도 덜 세지 않는다
    return max(len(ids), total - (1 if mine else 0))


def read_attempt(repo, path, run=subprocess.run):
    raw = get_raw(repo, path, BRANCH, run)
    if raw is None:
        raise GhError(f'{path}: listed but 404')
    try:
        return json.loads(raw.decode('utf-8'))
    except ValueError:
        raise GhError(f'{path}: not JSON') from None


# ── B 가 쓰는 읽기·쓰기 ────────────────────────────────────────────────────

def fetch(repo, rid, sha, out, run=subprocess.run):
    os.makedirs(out, exist_ok=True)
    for name in ('manifest.json', 'post.html'):
        data = get_raw(repo, f'drafts/{rid}/{name}', sha, run)
        if data is None:
            with open(os.path.join(out, 'absent'), 'w', encoding='utf-8') as fh:
                fh.write(name + '\n')
            print(f'fetch: {name} is not at {sha[:12]} (404)')
            return 0
        with open(os.path.join(out, name), 'wb') as fh:
            fh.write(data)
    return 0


def absent(repo, path, run=subprocess.run):
    code, _out, err = gh([f'repos/{repo}/contents/{path}?ref={BRANCH}'], run)
    if is404(code, err):
        return True
    if code == 0:
        return False
    raise GhError(f'{path}: {err.strip()[-200:] or code}')


def put(repo, path, data, run=subprocess.run):
    """덮지 않고 쓴다. 이미 있으면 GhError(GitHub 가 sha 없는 PUT 을 거절)."""
    msg = f'jev result {path}'
    b64 = base64.b64encode(data).decode('ascii')
    if not branch_exists(repo, run):
        blob = post_json(f'repos/{repo}/git/blobs', {'content': b64, 'encoding': 'base64'}, run)
        tree = post_json(f'repos/{repo}/git/trees',
                         {'tree': [{'path': path, 'mode': '100644', 'type': 'blob', 'sha': blob['sha']}]}, run)
        commit = post_json(f'repos/{repo}/git/commits', {'message': msg, 'tree': tree['sha'], 'parents': []}, run)
        try:
            post_json(f'repos/{repo}/git/refs', {'ref': f'refs/heads/{BRANCH}', 'sha': commit['sha']}, run)
            return
        except GhError:
            if not branch_exists(repo, run):
                raise
            # 그 사이 가지가 생겼다 — 아래 PUT 으로(있는 경로면 거절된다)
    post_json(f'repos/{repo}/contents/{path}', {'message': msg, 'content': b64, 'branch': BRANCH}, run,
              method='PUT')


def main(argv=None, run=subprocess.run):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('absent', 'fetch', 'put'))
    ap.add_argument('--repo', required=True)
    ap.add_argument('--rid', required=True)
    ap.add_argument('--sha', required=True)
    ap.add_argument('--attempt', default=None)
    ap.add_argument('--out', default=None)
    ap.add_argument('--file', default=None)
    a = ap.parse_args(argv)
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', a.repo) or not jev_bind.RID.fullmatch(a.rid) \
            or not jev_bind.SHA.fullmatch(a.sha):
        print('jev_gh: bad inputs')
        return 2
    try:
        if a.cmd == 'fetch':
            return fetch(a.repo, a.rid, a.sha, a.out, run)
        if not a.attempt or not re.fullmatch(r'[1-4]', a.attempt):
            print('jev_gh: bad attempt')
            return 2
        path = jev_bind.result_path(a.rid, a.sha, int(a.attempt))
        if a.cmd == 'absent':
            if absent(a.repo, path, run):
                return 0
            print(f'jev_gh: {path} already exists on {BRANCH} — not asking again')
            return 1
        with open(a.file, 'rb') as fh:
            data = fh.read()
        obj = json.loads(data.decode('utf-8'))
        why = jev_bind.validate_result(obj)
        if why or obj['rid'] != a.rid or obj['draft_sha'] != a.sha or obj['attempt'] != int(a.attempt):
            print(f'jev_gh: result does not match the request or the format ({", ".join(why) or "pair"})')
            return 1
        put(a.repo, path, data, run)
        print(f'jev_gh: wrote {path} on {BRANCH}')
        return 0
    except (GhError, OSError, ValueError, KeyError) as e:
        print(f'jev_gh: {type(e).__name__}: {e}')
        return 1


if __name__ == '__main__':
    sys.exit(main())
