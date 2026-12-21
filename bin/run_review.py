#!/usr/bin/env python3
"""발행 전 codex 검토 한 건 — fdo2a/fdo2a.github.io 의 `review-drafts` 초안 묶음을 읽기 전용으로 검토한다.

이 스크립트는 **공개 레포의 코드를 실행하지 않는다.** 묶음 안의 파일은 데이터(codex 가 읽을 글·근거·
프롬프트)일 뿐이다. 순서: 입력 검증 → 묶음 해시 대조 → 로그인 복원 → codex → 출력에서 로그인 토큰
문자열 제거 → 갱신된 로그인 파일을 따로 떼어 둔다(다음 단계가 비밀값에 저장) → 결과 JSON.

  run_review.py --request-id ID --draft-sha SHA --bundle DIR --workdir TREE --out result.json
                [--codex codex] [--timeout 1500]

`--bundle` 은 초안 묶음(manifest.json·post.html·prompt.txt), `--workdir` 은 assemble.py 가 지은 검토 폴더다.

환경: CODEX_AUTH_JSON_B64(필수), RUNNER_TEMP. 종료 코드는 늘 0 — 상태는 결과 JSON 의 `status` 가 말한다
(workflow 는 결과를 반드시 커밋해야 루틴이 기다림을 끝낸다).
"""
import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

REQUEST_ID = re.compile(r'^(us|kr|jp|us-news|kr-news|us-weekly|kr-weekly|jp-weekly)-\d{4}-\d{2}-\d{2}-[0-9a-f]{12}$')   # us-news = US 뉴스·산업 브리프, kr-news = KR 뉴스, *-weekly = 주간 3종(날짜 = 그 주 금요일, 2026-12-03)
SHA = re.compile(r'^[0-9a-f]{40}$')
LIMIT_LINE = re.compile(r'^\s*(?:ERROR:\s*)?(?:You\W?ve|You have)\s+hit\s+your\s+usage\s+limit', re.I)
MODEL_PINS = ('-c', 'model="gpt-6.3-astra"', '-c', 'model_reasoning_effort="high"')
REVIEW_CAP = 60_000
# 검토 답에 긴 base64·hex 덩어리가 나올 일은 없다 — 있으면 인증 정보를 인코딩해 빼내려는 출력일 수 있다
# (공개 초안·뉴스에 숨은 지시, codex 구현 검토 #1). 리터럴 치환만으로는 인코딩을 못 잡는다.
BLOB = re.compile(r'[A-Za-z0-9+/_=-]{80,}|(?:[0-9a-fA-F]{2}[\s:]?){48,}')
_B64_TOKEN = re.compile(r'^[A-Za-z0-9+/_=-]{8,}$')


def input_text(*dirs, cap=64 << 20):
    """검토 입력(초안 묶음·검토 폴더)의 글자 — 여기 그대로 있는 덩어리는 codex 가 인용한 것이다.

    2026-12-02 US 뉴스 초안의 기사 주소(`com/politics/supreme-court/…-rcna610289`, 97자)를 codex 가 인용하자
    두 번 다 suspicious_output 으로 버려져 글이 섰다. 입력은 공개 자료뿐이라 로그인 정보가 들어 있지 않다.
    """
    parts, total = [], 0
    for d in dirs:
        for root, _, files in os.walk(d):
            for name in files:
                path = os.path.join(root, name)
                try:
                    size = os.path.getsize(path)
                    if os.path.islink(path) or total + size > cap:
                        continue
                    with open(path, 'rb') as fh:
                        parts.append(fh.read().decode('utf-8', 'ignore'))
                    total += size
                except OSError:
                    continue
    return '\n'.join(parts)


def has_blob(text, inputs=''):
    """긴 인코딩 덩어리 — 그대로든, 공백·줄바꿈으로 잘게 나눴든(codex 구현 재검토 #1).

    대소문자·숫자가 섞인 base64 알파벳 조각이 공백으로만 이어져 80자를 넘으면 덩어리로 본다. 경로·파일 이름은
    `.`·`:` 가 끼어 끊긴다. 검토 입력(`inputs`)에 글자 그대로 있는 덩어리는 인용이라 덩어리로 치지 않는다.
    """
    if inputs:
        text = BLOB.sub(lambda m: ' ' if m.group(0) in inputs else m.group(0), text)
    if BLOB.search(text):
        return True
    run = 0
    for tok in text.split():
        mixed = (_B64_TOKEN.match(tok) and any(c.isdigit() for c in tok) and any(c.isupper() for c in tok)
                 and any(c.islower() for c in tok))
        run = run + len(tok) if mixed else 0
        if run >= 80:
            return True
    return False
# 지적 목록 끝 표식(공개 레포 review_gate.STYLE_FINDINGS_HEAD) — 없으면 프롬프트대로 답하지 않은 것이다.
FINDINGS_HEAD = '=== 문체 지적 ==='
# 자료를 못 읽고 「검토하지 못했다」고 답한 경우(codex 구현 검토 #9).
# 「파일이 없」「확인할 수 없」은 넣지 않는다 — 근거 자료가 없다는 정상 지적에도 나온다(codex 구현 재검토 #3).
NOT_REVIEWED_MAX = 600
# 지적 한 줄 — 프롬프트가 「지적마다 «위치 / 무엇이 틀렸나 / 무엇이 맞나»」 목록을 요구한다. 실패한 답에는 없다.
FINDING_LINE = re.compile(r'^\s*(?:[-*•]|\d+[.)]|\*\*)\s*\S', re.M)
NOT_REVIEWED = re.compile(r'검토하지 못|검토할 수 없|읽지 못|읽을 수 없|열 수 없|열지 못|접근할 수 없')
SANDBOX_BROKEN = re.compile(r'bwrap: [^\n]{0,200}|sandbox (?:denied|error)[^\n]{0,200}', re.I)
REDACTED = '[REDACTED]'


def now():
    return dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def secrets_in(obj, out=None):
    """auth.json 안의 긴 문자열(토큰) 전부 — 출력에서 지울 것."""
    out = set() if out is None else out
    if isinstance(obj, dict):
        for v in obj.values():
            secrets_in(v, out)
    elif isinstance(obj, list):
        for v in obj:
            secrets_in(v, out)
    elif isinstance(obj, str) and len(obj) >= 20:
        out.add(obj)
    return out


def redact(text, secrets):
    for s in sorted(secrets, key=len, reverse=True):
        text = text.replace(s, REDACTED)
    return text


def verify_bundle(bundle, request_id, files=None):
    """manifest.json 의 해시와 묶음이 같은가 → (manifest, 오류 또는 None)."""
    try:
        with open(os.path.join(bundle, 'manifest.json'), encoding='utf-8') as fh:
            manifest = json.load(fh)
    except (OSError, ValueError) as exc:
        return None, f'manifest 를 못 읽었다: {exc}'
    if manifest.get('request_id') != request_id:
        return manifest, 'manifest 의 request_id 가 요청과 다르다'
    want = manifest.get('files')
    if not isinstance(want, dict) or not want:
        return manifest, 'manifest 에 files 가 없다'
    for rel, digest in want.items():
        if rel.startswith('/') or '..' in rel.split('/'):
            return manifest, f'묶음 밖 경로: {rel}'
        path = os.path.join(bundle, rel)
        if not os.path.isfile(path) or os.path.islink(path):
            return manifest, f'묶음에 없는 파일: {rel}'
        if sha256_file(path) != digest:
            return manifest, f'해시가 다르다: {rel}'
    have = set()
    for root, _dirs, names in os.walk(bundle):
        for n in names:
            have.add(os.path.relpath(os.path.join(root, n), bundle))
    extra = sorted(have - set(want) - {'manifest.json'})
    if extra:
        return manifest, f'manifest 밖 파일: {", ".join(extra[:5])}'
    if not {'prompt.txt', 'post.html'} <= set(want):
        return manifest, 'prompt.txt 나 post.html 이 없다'
    return manifest, None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--request-id', required=True)
    ap.add_argument('--draft-sha', required=True)
    ap.add_argument('--bundle', required=True)
    ap.add_argument('--workdir', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--codex', default='codex')
    ap.add_argument('--timeout', type=int, default=1500)
    ap.add_argument('--auth-out', default=None, help='갱신된 auth.json(base64)을 쓸 자리')
    a = ap.parse_args(argv)
    result = {'reviewer': 'codex', 'model': 'gpt-6.3-astra', 'request_id': a.request_id, 'draft_sha': a.draft_sha, 'started_at': now(),
              'status': 'failed', 'auth_refreshed': False, 'auth_saved': None}

    def finish(**kw):
        result.update(kw, finished_at=now())
        with open(a.out, 'w', encoding='utf-8') as fh:
            json.dump(result, fh, ensure_ascii=False, indent=1)
        print(f"review: {result['status']}")
        return 0

    if not REQUEST_ID.match(a.request_id) or not SHA.match(a.draft_sha):
        return finish(status='bad_input', error='request_id 나 draft_sha 형식이 아니다')
    manifest, why = verify_bundle(a.bundle, a.request_id)
    if why:
        print(f'manifest: {why}')          # 자세한 이유는 실행 로그에만(비공개 레포 Actions)
        return finish(status='manifest_mismatch', error='묶음 검증 실패')
    result['manifest_sha256'] = sha256_file(os.path.join(a.bundle, 'manifest.json'))

    raw = os.environ.get('CODEX_AUTH_JSON_B64', '')
    try:
        auth_bytes = base64.b64decode(raw, validate=False)
        auth = json.loads(auth_bytes)
        if auth.get('OPENAI_API_KEY') or not auth.get('tokens'):
            raise ValueError('Subscription required')
    except Exception:  # noqa: BLE001 — 값은 찍지 않는다
        return finish(status='auth_missing', error='CODEX_AUTH_JSON_B64 를 못 풀었다')
    secrets = secrets_in(auth)
    for s in secrets:
        print(f'::add-mask::{s}')
    home = tempfile.mkdtemp(prefix='codex-home-', dir=os.environ.get('RUNNER_TEMP'))
    try:
        os.chmod(home, 0o700)
        auth_path = os.path.join(home, 'auth.json')
        with open(auth_path, 'wb') as fh:
            fh.write(auth_bytes)
        os.chmod(auth_path, 0o600)
        before = sha256_file(auth_path)
        with open(os.path.join(a.bundle, 'prompt.txt'), encoding='utf-8') as fh:
            prompt = fh.read()
        work = a.workdir
        env = dict(os.environ, CODEX_HOME=home)
        for key in ('CODEX_AUTH_JSON_B64','OPENAI_API_KEY','CODEX_API_KEY','OPENAI_BASE_URL','ANTHROPIC_API_KEY','CLAUDE_CODE_OAUTH_TOKEN'):
            env.pop(key, None)
        env.pop('GH_TOKEN', None)
        env.pop('GITHUB_TOKEN', None)
        try:
            out = subprocess.run([a.codex, *MODEL_PINS, 'exec', '--sandbox', 'read-only', '--ephemeral',
                                  '--ignore-user-config','--ignore-rules','--disable','hooks','--disable','plugins',
                                  '-c','forced_login_method="chatgpt"','-c','web_search="disabled"',
                                  '--skip-git-repo-check', '-C', work, '-'],
                                 input=prompt, capture_output=True, text=True,
                                 timeout=a.timeout, env=env)
            code, stdout, stderr = out.returncode, out.stdout or '', out.stderr or ''
        except subprocess.TimeoutExpired:
            code, stdout, stderr = None, '', f'timeout after {a.timeout}s'
        except FileNotFoundError:
            code, stdout, stderr = None, '', f'codex not found: {a.codex}'
        # 갱신된 로그인은 결과와 상관없이 먼저 떼어 둔다 — 실패한 호출도 갱신했을 수 있다.
        if os.path.isfile(auth_path) and sha256_file(auth_path) != before:
            with open(auth_path, 'rb') as fh:
                fresh = fh.read()
            try:
                secrets |= secrets_in(json.loads(fresh))
            except ValueError:
                pass
            for s in secrets:
                print(f'::add-mask::{s}')
            if a.auth_out:
                with open(a.auth_out, 'w') as fh:
                    fh.write(base64.b64encode(fresh).decode())
                os.chmod(a.auth_out, 0o600)
            result['auth_refreshed'] = True
        stdout, stderr = redact(stdout, secrets), redact(stderr, secrets)
        where = stderr if stderr.strip() else stdout
        if SANDBOX_BROKEN.search(stdout + '\n' + stderr):
            # codex 가 파일을 못 읽고도 0 으로 끝나며 「검토하지 못했다」고 답한다 — 검토가 아니다.
            return finish(status='sandbox_failed', codex_exit=code, error='codex 샌드박스가 파일을 못 읽었다')
        if code == 0 and stdout.strip():
            if has_blob(stdout, input_text(a.bundle, work)):
                return finish(status='suspicious_output', codex_exit=0,
                              error='검토 답에 긴 인코딩 덩어리가 있다 — 답을 버린다')
            # 이유 칸에 codex 답을 옮기지 않는다 — 공개 기록까지 갈 수 있는 자리다(codex 구현 재검토 #1).
            if FINDINGS_HEAD not in stdout:
                return finish(status='not_reviewed', codex_exit=0, error='검토 표식이 없다')
            # 실패한 답은 짧다(2026-11-07 실측 약 200자) — 긴 검토 안의 「읽을 수 없어 확인하지 못했다」 같은 정상
            # 근거 지적으로 검토 전체를 버리지 않는다(codex 구현 재검토 4차 #3). 놓치면 반영 0 으로 끝나고 발행 뒤
            # 검토가 다시 본다 — 잘못 버리는 쪽이 더 비싸다.
            head = stdout.split(FINDINGS_HEAD)[0]
            if (NOT_REVIEWED.search(head) and len(head.strip()) < NOT_REVIEWED_MAX
                    and not FINDING_LINE.search(head)):
                return finish(status='not_reviewed', codex_exit=0, error='자료를 못 읽었다고 답했다')
            return finish(status='reviewed', codex_exit=0, review=stdout[-REVIEW_CAP:])
        if code not in (None, 0) and any(LIMIT_LINE.match(l) for l in where.splitlines()):
            return finish(status='limit', codex_exit=code, error='codex 사용 한도')
        # 실패 이유에 codex 출력을 싣지 않는다 — 필터로는 모든 인코딩을 못 잡는다(codex 구현 재검토 3차 #1).
        return finish(status='failed', codex_exit=code, error=f'codex 종료 코드 {code}')
    finally:
        shutil.rmtree(home, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main())
