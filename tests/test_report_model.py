"""Exercise the actual author launch step, including the frozen authors' CLI arguments."""
import json
import os
from pathlib import Path
import subprocess
from textwrap import dedent

import pytest
import yaml

WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/codex-report-replay.yml"
HIGH = ['-c', 'model_reasoning_effort="high"']
FLAGS = ['exec', '--skip-git-repo-check', '--ignore-user-config', '-c', 'web_search="disabled"']


def launch(tmp_path, kind, args, exit_code=0):
    step = WORKFLOW.read_text().split('          export CODEX_HOME=', 1)[1].split('\n', 1)[1]
    setup = dedent(step.split('          mkdir -p "$CODEX_HOME"', 1)[0])
    cli = tmp_path / "node_modules/@openai/codex/bin/codex.js"
    cli.parent.mkdir(parents=True)
    (tmp_path / "codex").symlink_to(cli)
    cli.write_text("""#!/usr/bin/env python3
import json, os, sys
print(json.dumps([sys.argv[1:], sys.stdin.read()]))
sys.exit(int(os.environ["EXIT_CODE"]))
""")
    cli.chmod(0o700)
    env = dict(PATH=str(tmp_path) + os.pathsep + os.environ["PATH"], KIND=kind,
               RUNNER_TEMP=str(tmp_path), EXIT_CODE=str(exit_code))
    result = subprocess.run(["bash", "-euc", setup + '\nexec "$JA_CODEX_BIN" "$@"', "launch", *args],
                            input="draft or correction", capture_output=True, text=True, env=env)
    if result.stdout:
        # permission_args recognizes @openai/codex only from the resolved executable.
        assert len(list(cli.parent.glob("report-codex.*"))) == 1
    return result


@pytest.mark.parametrize("kind", ["us", "kr", "us-news", "kr-news", "us-weekly", "kr-weekly", "jp-weekly"])
def test_pinned_author(tmp_path, kind):
    args = FLAGS + HIGH + ['-o', 'result file', '-']
    result = launch(tmp_path, kind, args, exit_code=17)
    assert result.returncode == 17, result.stderr
    assert json.loads(result.stdout) == [
        ["exec", "--model", "gpt-6.3-astra", *args[1:]], "draft or correction"]


@pytest.mark.parametrize("args", [
    FLAGS, FLAGS + ['-c', 'model_reasoning_effort="low"'], FLAGS + HIGH * 2,
    ['exec', *HIGH], ['review', '--ignore-user-config', *HIGH],
    *[FLAGS + HIGH + extra for extra in (
        ['-m', 'other'], ['--model=other'], ['-mother'], ['-c', 'model="other"'],
        ['-cmodel="other"'], ['--config', 'model="other"'], ['--profile', 'other'], ['--oss'],
    )],
])
def test_refuse_unpinned_invocation(tmp_path, args):
    result = launch(tmp_path, "us", args)
    assert result.returncode != 0 and not result.stdout


def test_report_jobs_share_browser_setup():
    for name, job in [('codex-report-replay', 'replay'), ('astra-retry', 'retry')]:
        flow = WORKFLOW.with_name(name + '.yml').read_text()
        steps = yaml.safe_load(flow)['jobs'][job]['steps']
        setup, = [s for s in steps if 'install_report_browsers.sh' in s.get('run', '')]
        command, = [line for line in setup['run'].splitlines() if 'install_report_browsers.sh' in line]
        assert Path(setup.get('working-directory', '.'), command.removeprefix('bash ')) == Path(
            'site/scripts/ci/install_report_browsers.sh')
        assert 'playwright install' not in flow
