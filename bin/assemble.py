#!/usr/bin/env python3
"""검토 작업 폴더를 짓는다 — 묶음의 글 + 공개 레포 `data_commit` 의 근거 데이터·문체 표본.

  assemble.py --bundle DIR --pub PUBREPO --out WORKDIR

`PUBREPO` 는 `data_commit` 을 이미 fetch 한 공개 레포 git 폴더다. 근거는 **그 커밋에서만** 꺼낸다
(작성자가 읽은 판과 같은 판). 매니페스트의 값은 전부 형식을 검증한다 — 경로를 그대로 믿지 않는다.
주간 글(2026-12-03)은 예외다 — 근거는 묶음의 `ev01`… 이고 커밋에서는 문체 표본만 꺼낸다(`WEEKLY_POST`).
종료 코드 0 성공, 2 거부(이유는 stderr 한 줄).
"""
import argparse
import datetime as dt
import io
import json
import os
import re
import subprocess
import sys
import tarfile

POST = re.compile(r'^(posts|kr/posts|japan/daily|news|kr/news)/\d{4}-\d{2}-\d{2}\.html$')
# 주간 3종(2026-12-03, 공개 레포 설계 weekly_prepub v1.4 §2.6) — US weekly/·KR kr/weekly/·일본 japan/posts/<KEY>.html.
# 근거는 커밋에서 꺼내지 않는다: 작성자가 읽은 파일의 절반이 제출 때 어느 커밋에도 없다(이 런이 만든다). 묶음의
# `ev01`… 를 manifest 의 `evidence` 경로에 놓되, 경로는 아래 닫힌 표에 맞는 것만 받는다(그 밖이면 거부).
# 커밋에서는 문체 표본만 꺼낸다(`DATA_DIRS` 26 MB 를 꺼내지 않는다).
WEEKLY_POST = re.compile(r'^(weekly|kr/weekly|japan/posts)/\d{4}-W\d{2}\.html$')
EVIDENCE_NAME = re.compile(r'^ev\d{2}$')
EVIDENCE_MAX = 24
EVIDENCE_PATHS = tuple(re.compile(p) for p in (
    r'^recap_(us|kr)\.json$',
    r'^data/weekly/\d{4}-W\d{2}\.json$', r'^kr/data/weekly/\d{4}-W\d{2}\.json$',
    r'^data/weekly_ext/\d{4}-W\d{2}\.insight\.json$',
    r'^data/period_scorecard\.json$',
    r'^data/history/(period_scorecard|market|macro|releases|close_check)\.jsonl$',
    r'^kr/data/history/kr_market\.jsonl$', r'^kr/data/kr_flows\.json$',
    r'^(posts|kr/posts)/\d{4}-\d{2}-\d{2}\.html$',
    r'^japan/data/\d{4}-W\d{2}(\.news)?\.json$', r'^japan/posts/\d{4}-W\d{2}\.html$',
))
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
    weekly = isinstance(post, str) and bool(WEEKLY_POST.match(post))
    if not (weekly or isinstance(post, str) and POST.match(post)) or not isinstance(commit, str) or not SHA.match(commit):
        return fail('post_path 나 data_commit 형식이 아니다')
    if weekly:
        evidence = man.get('evidence')
        if not isinstance(evidence, list) or not evidence or len(evidence) > EVIDENCE_MAX:
            return fail('주간 글인데 evidence 가 없거나 너무 많다')
        supplements = set()
        if post.startswith('weekly/'):
            key = post[7:-5]
            try:
                monday = dt.date.fromisocalendar(int(key[:4]), int(key[-2:]), 1)
            except ValueError:
                return fail('미국 주간 발행 주차가 잘못됐다')
            year, week, _ = (monday - dt.timedelta(days=7)).isocalendar()
            supplements = {f'data/weekly_ext/{key}.json', f'weekly/{year:04d}-W{week:02d}.html'}
        names, places = set(), set()
        for row in evidence:
            if not (isinstance(row, list) and len(row) == 2 and all(isinstance(x, str) for x in row)
                    and EVIDENCE_NAME.match(row[0]) and (row[1] in supplements or any(p.match(row[1]) for p in EVIDENCE_PATHS))):
                return fail(f'모르는 근거 줄: {str(row)[:120]}')
            if row[0] in names or row[1] in places or row[1] == post:
                return fail(f'근거 이름·경로가 겹친다: {row[1]}')
            if not os.path.isfile(os.path.join(a.bundle, row[0])):
                return fail(f'묶음에 없는 근거: {row[0]}')
            names.add(row[0])
            places.add(row[1])
        data_dir = None
    else:
        data_dir = DATA_DIRS.get(post.rsplit('/', 1)[0])
        if not data_dir:
            return fail(f'근거 폴더를 모르는 글: {post}')
    out = subprocess.run(['git', '-C', a.pub, 'archive', '--format=tar', commit, '--',
                          *([data_dir] if data_dir else []), *STYLE_REFS],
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
    placed = 0
    if weekly:
        for name, rel in evidence:
            dest = os.path.join(a.out, rel)
            os.makedirs(os.path.dirname(dest) or a.out, exist_ok=True)
            with open(os.path.join(a.bundle, name), 'rb') as src, open(dest, 'wb') as dst:
                dst.write(src.read())
            placed += 1
    dest = os.path.join(a.out, post)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(os.path.join(a.bundle, 'post.html'), 'rb') as src, open(dest, 'wb') as dst:
        dst.write(src.read())
    if weekly:
        print(f'assemble: {post} + 근거 {placed}개(묶음) + 문체 표본@{commit[:7]}')
    else:
        print(f'assemble: {post} + {data_dir}@{commit[:7]} ({len(keep)} files)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
