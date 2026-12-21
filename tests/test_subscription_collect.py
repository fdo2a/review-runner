import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('collector', ROOT/'bin/subscription_collect.py')
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)


def test_fixed_commands():
    for task, script in [('us','fetch_news'), ('kr','fetch_kr_news'), ('us-tg','fetch_telegram'),
                         ('kr-tg','fetch_telegram'), ('jp','fetch_japan_news'), ('stocks','fetch_japan_stock_news'),
                         ('jp-tg','fetch_telegram_jp'), ('brokers','fetch_japan_research'), ('weekly','fetch_japan_news')]:
        args = c.command(task,'2026-12-18','2026-12-17',False)
        assert args[0] == 'scripts/'+script+'.py'
    with pytest.raises(ValueError):
        c.command('shell','','',False)


def test_subscription_boundary():
    flow = (ROOT/'.github/workflows/subscription-collect.yml').read_text()
    assert 'group: codex-auth' in flow and 'queue: max' in flow
    assert 'CODEX_AUTH_WRITER_PAT' in flow and 'CODEX_AUTH_JSON_B64' in flow
    assert 'ANTHROPIC' not in flow and 'CLAUDE_' not in flow
    assert 'path: delivery/reply.json' in flow and 'persist-credentials: false' in flow


def test_shadow_eval_uses_staged_data_outside_code_tree(tmp_path, monkeypatch):
    source = tmp_path/"snapshot"
    name = Path("japan/data/eval/news/region_shadow/input/2026-12-18.json")
    (source/name).parent.mkdir(parents=True)
    (source/name).write_text("{}")
    work = tmp_path/"work"
    work.mkdir()
    monkeypatch.chdir(work)
    c.stage(source, {"task":"shadow-eval","day":""})
    assert name.read_text()=="{}"
    assert not (work/"scripts").exists()


def test_news_selection_enabled_inside_private_collection_only():
    workflow = (ROOT / '.github/workflows/subscription-collect.yml').read_text()
    step = workflow.split('- name: Collect and summarize in private')[1].split('      - ')[0]
    assert 'REPORT_ASTRA_SELECTION: "1"' in step
    assert 'TYPESAFE_API_KEY: ${{ secrets.TYPESAFE_API_KEY }}' in step
    assert 'NEWS_SUMMARY_PROVIDER: codex' in step
