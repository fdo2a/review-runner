#!/usr/bin/env python3
"""검토 작업 폴더를 짓는다 — 묶음의 글 + 공개 레포 `data_commit` 의 근거 데이터·문체 표본.

  assemble.py --bundle DIR --pub PUBREPO --out WORKDIR

`PUBREPO` 는 `data_commit` 을 이미 fetch 한 공개 레포 git 폴더다. 근거는 **그 커밋에서만** 꺼낸다
(작성자가 읽은 판과 같은 판). 매니페스트의 값은 전부 형식을 검증한다 — 경로를 그대로 믿지 않는다.
종료 코드 0 성공, 2 거부(이유는 stderr 한 줄).
"""
import argparse
import io
import json
import os
import re
import subprocess
import sys
import tarfile

POST = re.compile(r'^(posts|kr/posts|japan/daily|news|kr/news)/\d{4}-\d{2}-\d{2}\.html$')
SHA = re.compile(r'^[0-9a-f]{40}$')
# news = US 뉴스·산업 브리프(2026-11-28) — 근거는 일간과 같은 data/(기사 요약·텔레그램·market_data)
# kr/news = KR 뉴스(2026-11-30) — 근거는 KR 일간과 같은 kr/data/
# japan/daily = 일본 일간 마감브리프(2026-12-03) — 근거는 japan/data/(입력 고정이 읽은 커밋, 통째)
DATA_DIRS = {'posts': 'data', 'kr/posts': 'kr/data', 'news': 'data', 'kr/news': 'kr/data', 'japan/daily': 'japan/data'}
STYLE_REFS = ('.claude/agents/STYLE_EXEMPLARS.md',)
SUFFIXES = ('.html', '.json', '.jsonl', '.txt', '.md')


def fail(msg):
    print(f'assemble: {msg}', file=sys.stderr)
    return 2


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle', required=True)
    ap.add_argument('--pub', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    try:
        man = json.load(open(os.path.join(a.bundle, 'manifest.json'), encoding='utf-8'))
    except (OSError, ValueError) as exc:
        return fail(f'manifest: {exc}')
    post, commit = man.get('post_path', ''), man.get('data_commit', '')
    if not POST.match(post) or not SHA.match(commit):
        return fail('post_path 나 data_commit 형식이 아니다')
    data_dir = DATA_DIRS.get(post.rsplit('/', 1)[0])
    if not data_dir:
        return fail(f'근거 폴더를 모르는 글: {post}')
    out = subprocess.run(['git', '-C', a.pub, 'archive', '--format=tar', commit, '--', data_dir, *STYLE_REFS],
                         capture_output=True)
    if out.returncode:
        return fail(f'git archive 실패: {out.stderr.decode(errors="replace")[-200:]}')
    os.makedirs(a.out, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(out.stdout)) as tf:
        keep = [m for m in tf.getmembers() if m.isfile() and m.name.endswith(SUFFIXES)]
        tf.extractall(a.out, members=keep, filter='data')
    # 작성자가 읽은 리서치 노트(뉴스 원인·컨센서스의 정본)도 같은 자리에 — 없으면 근거 없는 단정으로 오탐한다
    # (codex 구현 검토 #2). 묶음에 있을 때만.
    notes = os.path.join(a.bundle, 'research_notes.md')
    if os.path.isfile(notes):
        with open(notes, 'rb') as src, open(os.path.join(a.out, 'research_notes.md'), 'wb') as dst:
            dst.write(src.read())
    dest = os.path.join(a.out, post)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(os.path.join(a.bundle, 'post.html'), 'rb') as src, open(dest, 'wb') as dst:
        dst.write(src.read())
    print(f'assemble: {post} + {data_dir}@{commit[:7]} ({len(keep)} files)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
