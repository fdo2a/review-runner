#!/usr/bin/env python3
"""초안 바이트에서 숫자 이름표(`<span data-ref>`)를 읽는다 — Jev 숫자 대상 대조(설계 v5 §2-4).

**표준 라이브러리 `html.parser` 만 쓴다.** 공개 레포의 추출기를 돌리지 않는다(v5 §2 머리 — 루틴이 고칠 수 있는
코드가 초안을 밖으로 보내거나 다른 문장을 끼워 넣을 수 있다). 이 파일은 러너 main 에만 있다.

- 이름표 = `data-ref` 속성이 있는 `<span>` 전부, 문서 순서. 센 수가 곧 N, 항목 번호 n 은 그 순서다.
  (`data-src`·`data-nx` 표식은 대상이 아니다 — 다만 겹침 판정에는 든다. numsrc 의 표식 정의
  `span[data-ref|data-src|data-nx]` 와 같다.)
- 문맥 = 가장 가까운 블록(`p`·`li`·`td`·`th`·`h1`-`h6`·`figcaption`, 없으면 가장 가까운 `div`, 그것도 없으면
  문서 전체)의 글자. 표 칸이면 같은 `tr` 의 글자 전체. 표식 앞뒤 300자씩, 표식 자리는 「【 】」로 감싼다.
- 못 쓰는 표식(ref 꼴이 아님 · shown 이 비었거나 40자 초과 · 표식 겹침)은 `bad` 로 표시한다 — 빼지 않는다.
- 400개를 넘으면 호출자가 `bad_input` 으로 끝낸다.

깨진 HTML 에서도 예외를 내지 않는다(닫히지 않은 태그는 문서 끝에서 닫힌 것으로 본다).
"""
import hashlib
import json
import re
from html.parser import HTMLParser

REF = re.compile(r'^[a-z0-9_]+:\S{1,120}$')
# 꼬리표는 numsrc 의 `[|abs][|lvl]` 만(codex 구현 5회 #9) — 그 밖·빈 꼬리표(`|bogus`, `x|`)는 못 쓰는 표식
SUFFIXES = ((), ('abs',), ('lvl',), ('abs', 'lvl'))


def ref_ok(ref):
    if not isinstance(ref, str) or not REF.fullmatch(ref):
        return False
    return tuple(ref.split('|')[1:]) in SUFFIXES
SHOWN_MAX = 40
CONTEXT_SIDE = 300
MAX_MARKS = 400
MARK_ATTRS = ('data-ref', 'data-src', 'data-nx')
BLOCKS = frozenset({'p', 'li', 'td', 'th', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'figcaption'})
# 블록 경계(글자 사이에 빈칸을 넣는 요소) — 인라인은 붙여 읽는다
BREAKS = BLOCKS | frozenset({'div', 'tr', 'table', 'thead', 'tbody', 'tfoot', 'ul', 'ol', 'section', 'article',
                             'header', 'footer', 'main', 'nav', 'aside', 'figure', 'blockquote', 'details',
                             'summary', 'dl', 'dt', 'dd', 'br', 'hr', 'caption', 'body', 'html', 'pre'})
VOID = frozenset({'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source',
                  'track', 'wbr'})
# 이 요소가 열리면 열려 있던 <p> 가 닫힌다(HTML 의 암묵 닫힘 — 흔한 것만)
CLOSES_P = BLOCKS - {'td', 'th', 'figcaption'} | frozenset({'div', 'table', 'ul', 'ol', 'section', 'article',
                                                             'header', 'footer', 'blockquote', 'pre', 'hr',
                                                             'figure', 'details', 'dl'})
SKIP_TEXT = frozenset({'script', 'style', 'template', 'noscript', 'title'})
# 문맥 안에서 표식 자리를 잡는 내부 표지(사용자 영역 글자) — 원문에 있으면 지운다
_L, _R = '', ''
_WS = re.compile(r'\s+')
MARKS_VERSION = 'marks-2'      # marks-2: 꼬리표를 정해진 목록만(codex 구현 5회 #9)


class Node:
    __slots__ = ('tag', 'attrs', 'children', 'parent')

    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.children, self.parent = tag, attrs, [], parent


class _Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node('#root', {}, None)
        self.cur = self.root
        self.spans = []                 # data-ref 가 있는 span, 문서 순서

    def _open(self, tag, attrs):
        if tag in CLOSES_P:
            n = self.cur
            while n is not self.root and n.tag not in ('td', 'th', 'li', 'div', 'body'):
                if n.tag == 'p':
                    self.cur = n.parent
                    break
                n = n.parent
        node = Node(tag, attrs, self.cur)
        self.cur.children.append(node)
        return node

    def handle_starttag(self, tag, attrs):
        d = {}
        for k, v in attrs:
            d.setdefault(k, '' if v is None else v)
        node = self._open(tag, d)
        if tag == 'span' and 'data-ref' in d:
            self.spans.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        d = {}
        for k, v in attrs:
            d.setdefault(k, '' if v is None else v)
        node = self._open(tag, d)
        if tag == 'span' and 'data-ref' in d:
            self.spans.append(node)

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root:
            if n.tag == tag:
                self.cur = n.parent
                return
            n = n.parent
        # 맞는 여는 태그가 없다 — 무시

    def handle_data(self, data):
        n = self.cur
        while n is not self.root:
            if n.tag in SKIP_TEXT:
                return
            n = n.parent
        self.cur.children.append(data.replace(_L, '').replace(_R, ''))


def _text(node, target=None):
    out = []

    def walk(n):
        for c in n.children:
            if isinstance(c, str):
                out.append(c)
                continue
            if c.tag in SKIP_TEXT:
                continue
            brk = c.tag in BREAKS
            if brk:
                out.append(' ')
            if c is target:
                out.append(_L)
            walk(c)
            if c is target:
                out.append(_R)
            if brk:
                out.append(' ')

    walk(node)
    return _WS.sub(' ', ''.join(out)).strip()


def _ancestors(node):
    n = node.parent
    while n is not None:
        yield n
        n = n.parent


def _is_marker(n):
    return n.tag == 'span' and any(a in n.attrs for a in MARK_ATTRS)


def _has_marker_below(n):
    for c in n.children:
        if isinstance(c, Node) and (_is_marker(c) or _has_marker_below(c)):
            return True
    return False


def _block_of(span):
    anc = list(_ancestors(span))
    for a in anc:
        if a.tag in BLOCKS:
            if a.tag in ('td', 'th'):
                for b in _ancestors(a):
                    if b.tag == 'tr':
                        return b
            return a
    for a in anc:
        if a.tag == 'div':
            return a
    return anc[-1] if anc else span


def context(span):
    """블록 글자에서 표식 앞뒤 300자씩, 표식 자리는 「【 】」."""
    txt = _text(_block_of(span), target=span)
    i, j = txt.find(_L), txt.find(_R)
    if i < 0 or j < 0:
        return '【' + _text(span) + '】'
    before = txt[max(0, i - CONTEXT_SIDE):i]
    inner = txt[i + 1:j]
    after = txt[j + 1:j + 1 + CONTEXT_SIDE]
    return (before + '【' + inner.strip() + '】' + after).replace(_L, '').replace(_R, '')


def read_marks(html_bytes):
    """→ [{'n', 'ref', 'shown', 'context', 'bad'}] 문서 순서. `bad` 는 못 쓰는 표식의 이유(없으면 '')."""
    text = html_bytes.decode('utf-8', errors='replace') if isinstance(html_bytes, bytes) else html_bytes
    p = _Tree()
    try:
        p.feed(text)
        p.close()
    except Exception:  # noqa: BLE001 — html.parser 는 거의 안 던지지만, 던져도 지금까지 읽은 것으로 간다
        pass
    out = []
    for n, span in enumerate(p.spans):
        ref = span.attrs.get('data-ref', '')
        shown = _text(span)
        bad = ''
        if not ref_ok(ref):
            bad = 'ref'
        elif not shown or len(shown) > SHOWN_MAX:
            bad = 'shown'
        elif any(_is_marker(a) for a in _ancestors(span)) or _has_marker_below(span):
            bad = 'nested'
        out.append({'n': n, 'ref': ref, 'shown': shown, 'context': '' if bad else context(span), 'bad': bad})
    return out


def marks_sha(items):
    """(n, ref, shown) 목록의 sha256 — 결과 파일에 적힌 items 로 다시 셀 수 있게, 적힌 값으로 잰다."""
    rows = [[it['n'], it['ref'], it['shown']] for it in items]
    blob = json.dumps(rows, ensure_ascii=False, separators=(',', ':'))
    return hashlib.sha256(blob.encode('utf-8')).hexdigest()


# ── 다름 알림의 문장(jev-data — 알림 설계 v2 D·v3 §O) ───────────────────────
# Jev 에 보낸 문맥(앞뒤 300자)과 따로, 사람이 읽을 **한 문장**을 뽑는다. 같은 블록 글자에서 표식이 든 문장 하나
# (문장 끝 = `.`·`?`·`!`·`。` 뒤에 빈칸이나 블록 끝 — 소수점 「1.49」는 뒤에 빈칸이 없어 끝이 아니다). 표 칸은 그 행 전체.
# HTML 은 없다(글자만). read_marks 의 n 과 같은 순서(같은 파서·같은 span 목록)다.
SENTENCE_MAX = 300
_END = re.compile(r'[.?!。](?=\s|$)')


def _parse(text):
    p = _Tree()
    try:
        p.feed(text)
        p.close()
    except Exception:  # noqa: BLE001 — read_marks 와 같다
        pass
    return p


def sentence_parts(html_bytes, ns):
    """→ {n: (앞, 숫자, 뒤)} — 표식 n 이 든 문장을 셋으로. 없는 n 은 빠진다."""
    text = html_bytes.decode('utf-8', errors='replace') if isinstance(html_bytes, bytes) else html_bytes
    p = _parse(text)
    out = {}
    for n in ns:
        if type(n) is not int or not 0 <= n < len(p.spans):
            continue
        span = p.spans[n]
        txt = _text(_block_of(span), target=span)
        i, j = txt.find(_L), txt.find(_R)
        if i < 0 or j < 0:
            out[n] = ('', _text(span), '')
            continue
        start = 0
        for m in _END.finditer(txt, 0, i):
            start = m.end()
        m = _END.search(txt, j + 1)
        end = m.end() if m else len(txt)
        clean = (lambda s: _WS.sub(' ', s.replace(_L, '').replace(_R, '')))
        out[n] = (clean(txt[start:i]).lstrip(), clean(txt[i + 1:j]).strip(), clean(txt[j + 1:end]).rstrip())
    return out


def clip(parts, max_len=SENTENCE_MAX):
    """(앞, 숫자, 뒤) → 문장 글자 ≤ max_len(+ 잘린 쪽의 「…」). 숫자는 늘 남긴다(숫자가 max_len 보다 길면 숫자만).
    앞은 숫자 쪽으로 붙은 끝을, 뒤는 숫자 쪽으로 붙은 머리를 남긴다 — 앞에 절반까지, 남은 자리는 뒤에."""
    before, inner, after = parts
    if max_len <= 0:
        return ''
    if len(before) + len(inner) + len(after) <= max_len:
        return (before + inner + after).strip()
    room = max(0, max_len - len(inner))
    keep_b = min(len(before), room // 2)
    keep_a = min(len(after), room - keep_b)
    keep_b = min(len(before), room - keep_a)
    b = before[len(before) - keep_b:] if keep_b else ''
    a = after[:keep_a]
    return (('…' if keep_b < len(before) else '') + b + inner + a + ('…' if keep_a < len(after) else '')).strip()
