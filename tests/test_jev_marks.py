import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'bin'))
import jev_marks as M  # noqa: E402


def test_marks_in_document_order_with_block_context():
    html = ('<html><body><h2>채권</h2><p>2년물 금리는 <span data-ref="md:yields.2Y.level">4.21%</span>로 '
            '<span data-ref="md:yields.2Y.bp">5bp</span> 올랐다.</p>'
            '<p>나스닥은 <b><span data-ref="md:indices.Nasdaq.pct">-1.2%</span></b> 내렸다.</p></body></html>')
    ms = M.read_marks(html.encode())
    assert [m['n'] for m in ms] == [0, 1, 2]
    assert [m['ref'] for m in ms] == ['md:yields.2Y.level', 'md:yields.2Y.bp', 'md:indices.Nasdaq.pct']
    assert ms[0]['shown'] == '4.21%' and ms[0]['bad'] == ''
    assert ms[0]['context'] == '2년물 금리는 【4.21%】로 5bp 올랐다.'
    assert ms[1]['context'] == '2년물 금리는 4.21%로 【5bp】 올랐다.'
    assert ms[2]['context'] == '나스닥은 【-1.2%】 내렸다.'


def test_table_cell_context_is_the_whole_row():
    html = ('<table><tr><th>만기</th><th>금리</th></tr>'
            '<tr><td>10년물</td><td><span data-ref="md:yields.10Y.level">4.91</span></td></tr></table>')
    (m,) = M.read_marks(html)
    assert m['context'] == '10년물 【4.91】'


def test_no_block_falls_back_to_div_then_document():
    (m,) = M.read_marks('<div>달러 <span data-ref="md:fx.DXY.last">103.9</span></div>')
    assert m['context'] == '달러 【103.9】'
    (m,) = M.read_marks('맨 글 <span data-ref="md:fx.DXY.last">103.9</span> 끝')
    assert m['context'] == '맨 글 【103.9】 끝'


def test_context_is_cut_300_each_side():
    before, after = '가' * 500, '나' * 500
    (m,) = M.read_marks(f'<p>{before}<span data-ref="md:fx.DXY.last">1</span>{after}</p>')
    assert m['context'] == '가' * 300 + '【1】' + '나' * 300


def test_bad_marks_are_kept_and_flagged():
    html = ('<p><span data-ref="Bad Ref">1</span>'
            '<span data-ref="md:a.b"></span>'
            '<span data-ref="md:a.b">' + '1' * 41 + '</span>'
            '<span data-ref="md:outer">1 <span data-ref="md:inner">2</span></span>'
            '<span data-src="news:1"><span data-ref="md:inside.src">3</span></span>'
            '<span data-ref="md:ok.one">4</span></p>')
    ms = M.read_marks(html)
    assert [m['bad'] for m in ms] == ['ref', 'shown', 'shown', 'nested', 'nested', 'nested', '']
    assert [m['n'] for m in ms] == list(range(7))
    assert ms[-1]['context'].endswith('3【4】')
    assert all(m['context'] == '' for m in ms[:-1])


def test_data_src_and_data_nx_are_not_counted():
    ms = M.read_marks('<p><span data-src="a">1</span><span data-nx="b">2</span><span data-ref="md:x.y">3</span></p>')
    assert len(ms) == 1 and ms[0]['n'] == 0


def test_inner_plain_span_does_not_close_the_mark():
    (m,) = M.read_marks('<p>값 <span data-ref="md:x.y"><span>4</span>.2%</span> 끝</p>')
    assert m['shown'] == '4.2%' and m['context'] == '값 【4.2%】 끝'


def test_malformed_html_does_not_raise():
    ms = M.read_marks(b'<p><span data-ref="md:x.y">1<div></p></td><span data-ref="md:z.w">2')
    assert len(ms) == 2
    assert isinstance(M.read_marks(b'\xff\xfe<<<>>><span data-ref'), list)


def test_unclosed_p_is_closed_by_next_block():
    ms = M.read_marks('<p>첫 <span data-ref="md:a.b">1</span><p>둘째 <span data-ref="md:c.d">2</span>')
    assert ms[0]['context'] == '첫 【1】'
    assert ms[1]['context'] == '둘째 【2】'


def test_marks_sha_is_over_n_ref_shown():
    a = [{'n': 0, 'ref': 'md:x', 'shown': '1', 'choice': 'same'}]
    b = [{'n': 0, 'ref': 'md:x', 'shown': '1', 'choice': 'different'}]
    c = [{'n': 0, 'ref': 'md:x', 'shown': '2', 'choice': 'same'}]
    assert M.marks_sha(a) == M.marks_sha(b) != M.marks_sha(c)
    assert len(M.marks_sha([])) == 64


def test_script_and_style_text_is_ignored_and_sentinels_stripped():
    (m,) = M.read_marks('<p>ab <span data-ref="md:x.y">1</span><script>var x="【";</script></p>')
    assert m['context'] == 'ab 【1】'


# ── 꼬리표는 정해진 목록만(codex 구현 5회 #9, v7 §5-9) ────────────────────

def test_suffixes_only_from_the_list():
    ok = ['md:x.y', 'md:x.y|abs', 'md:x.y|lvl', 'md:x.y|abs|lvl']
    bad = ['md:x.y|bogus', 'md:x.y|', 'md:x.y||abs', 'md:x.y|lvl|abs', 'md:x.y|abs|abs', 'md:x.y|ABS',
           'md:x.y|abs|lvl|abs', 'md:x.y|abs|']
    html = '<p>' + ''.join(f'<span data-ref="{r}">1</span> ' for r in ok + bad) + '</p>'
    ms = M.read_marks(html)
    assert [m['bad'] for m in ms] == [''] * len(ok) + ['ref'] * len(bad)
    assert all(M.ref_ok(r) for r in ok) and not any(M.ref_ok(r) for r in bad)
