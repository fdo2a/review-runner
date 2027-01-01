import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bin"))
import ja_cloud as cloud


def test_cache_is_closed(tmp_path):
    for path in ("budget.json", "attempts.json", "review_calls.json", "tm/posts/2026-12-14.html.json",
                 "chart/ja/assets/yield_curve_2026-12-14.png", "auth.json", "ko_missing.json"):
        assert cloud.CACHE.fullmatch(path)
    for path in ("logs/x.json", "report-auth/auth.json", "tm/.git/config", "tm/posts/secret.json", ".env"):
        assert not cloud.CACHE.fullmatch(path)
    with pytest.raises(RuntimeError):
        cloud.check_state(tmp_path)


def test_patch_scope():
    for path in ("ja/_tm/news/2026-12-14.html.json", "ja/posts/2026-12-14.html", "ja/posts.json",
                 "ja/assets/yield_curve_2026-12-14.png", "ja/japan/daily.json"):
        assert cloud.PUBLIC.fullmatch(path)
    for path in ("posts/2026-12-14.html", "ja/config.json", "ja/.git/config", "ja/logs/x.json",
                 "ja/../index.html", "ja/posts/index.html", "ja/state.json.sh"):
        assert not cloud.PUBLIC.fullmatch(path)


def test_unchanged_base_and_no_symlinks(tmp_path):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=tmp_path, text=True).strip()
    git("init", "-q", "-b", "main")
    git("-c", "user.name=test", "-c", "user.email=test@example.org", "commit", "--allow-empty", "-qm", "start")
    base = git("rev-parse", "HEAD")
    (tmp_path / "ja").mkdir()
    p = tmp_path / "ja/state.json"
    p.write_text("{}")
    git("add", "ja")
    cloud.check_index(tmp_path, base)
    with pytest.raises(RuntimeError):
        cloud.check_index(tmp_path, "0" * 40)
    p.unlink()
    p.symlink_to("../foo")
    git("add", "ja")
    with pytest.raises(RuntimeError):
        cloud.check_index(tmp_path, base)


def test_no_model_mode_keeps_authentication_out_of_step():
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/ja-cloud.yml").read_text()
    cached, rest = workflow.split("- name: Reassemble without subscription access")[1].split("- name: Translate and check meaning")
    assert "secrets." not in cached
    assert "needs.quota.outputs.cached == 'false'" in rest.split("env:")[0]
    assert "JA_SITE_DEPLOY_KEY" not in workflow.split("  publish:")[0]


def test_saturated_day_does_not_wait_for_subscription():
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/ja-cloud.yml").read_text()
    assert "needs: quota" in workflow and "needs.quota.outputs.cached == 'true' && 'ja-no-model'" in workflow
    assert "if: needs.quota.outputs.cached == 'true'" in workflow
    assert "if: needs.quota.outputs.cached == 'false'" in workflow
    assert "always() && needs.quota.outputs.cached == 'false'" in workflow
    assert "Asia/Seoul" in workflow and ".max_review_calls_per_day" in workflow


def test_translation_code_pin_includes_the_shared_model_argument():
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/ja-cloud.yml").read_text()
    assert "ref: 1ae8f12c3eb00614b6cb82b57ba18f7e0f147004\n          path: code" in workflow
    assert 'cmp "$path" "site/${path#code/}"' in workflow


def test_refresh_only_after_live_save_and_before_upload():
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/ja-cloud.yml").read_text()
    step = workflow.split("bash runner/bin/ja_state.sh finish")[1].split("- id: bundle")[0]
    refresh = step.split("- name: Refresh changed site once")[1]
    assert "if: inputs.trial != true" in refresh
    assert 'PYTHONPATH="$PWD/code" python3 runner/bin/ja_cloud.py refresh' in refresh
    assert "secrets." not in refresh and "GH_TOKEN" not in refresh


@pytest.mark.parametrize("case", ["same", "advanced", "code", "failed", "empty", "counter"])
def test_refresh_uses_fresh_snapshot_and_saved_cache(tmp_path, monkeypatch, case):
    monkeypatch.chdir(tmp_path)
    source = tmp_path / "source"
    source.mkdir()
    def git(*args):
        return cloud.git(source, *args)
    git("init", "-q", "-b", "main")
    git("config", "user.name", "test")
    git("config", "user.email", "test@example.org")
    code = Path("code/scripts/ja/translate.py")
    for path in (code, source/"scripts/ja/translate.py"):
        path.parent.mkdir(parents=True)
        path.write_text("approved")
    git("add", ".")
    git("commit", "-qm", "original")
    base = git("rev-parse", "HEAD")
    for path in (cloud.OUT, cloud.STATE, Path("runner/bin")):
        path.mkdir(parents=True)
    for name in ("budget.json", "review_calls.json", "attempts.json"):
        (cloud.STATE/name).write_text("{}")
    (cloud.OUT/"changes.patch").write_text("old")
    (cloud.OUT/"base").write_text(base)
    monkeypatch.setattr(cloud, "PUBLIC_SITE", source.as_uri())
    if case != "same":
        (source/"unrelated").write_text("updated")
        if case == "code":
            (source/"scripts/ja/translate.py").write_text("changed")
        git("add", ".")
        git("commit", "-qm", "other collection")
    # Exercise a real subprocess without loading the subscription clients.
    worker = Path("runner/bin/ja_cloud.py").resolve()
    monkeypatch.setattr(cloud, "__file__", str(worker))
    worker.write_text(f"""
import subprocess, sys
from pathlib import Path
assert sys.argv[1:] == ["prepare", "cached"]
assert Path("site/unrelated").read_text() == "updated"
assert Path("state/cache/budget.json").read_text() == "{{}}"
if {case!r} == "failed": raise SystemExit(1)
Path("work").mkdir()
Path("work/budget.json").write_text("bad" if {case!r} == "counter" else "{{}}")
Path("work/review_calls.json").write_text("{{}}")
Path("delivery").mkdir()
Path("delivery/base").write_text(subprocess.check_output(["git","-C","site","rev-parse","HEAD"], text=True).strip())
Path("delivery/changes.patch").write_text("" if {case!r} == "empty" else "new")
""")
    if case in ("failed", "code", "counter"):
        with pytest.raises((RuntimeError, subprocess.CalledProcessError)):
            cloud.refresh()
    else:
        cloud.refresh()
    assert (cloud.STATE/"budget.json").read_text() == "{}"
    assert (cloud.OUT/"changes.patch").read_text() == {"advanced":"new","empty":""}.get(case, "old")
    assert (cloud.OUT/"base").read_text() == (git("rev-parse","HEAD") if case in ("empty","advanced") else base)


def test_translation_only_runs_on_the_original_repository_main():
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/ja-cloud.yml").read_text()
    guard = workflow.split("  quota:\n    if: ")[1].splitlines()[0]
    assert "github.ref == 'refs/heads/main'" in guard
    assert "github.repository == 'fdo2a/review-runner'" in guard
    assert "github.event.repository.private" not in guard
    assert "(inputs.trial || vars.JA_LIVE == 'true')" in guard


def test_delayed_pages_are_visible_without_reporting_a_completed_translation(tmp_path, monkeypatch, capsys):
    summary = tmp_path / "summary"
    monkeypatch.setenv('GITHUB_STEP_SUMMARY',str(summary))
    cloud.delay_notice({'x':'published'}, ['주간 토큰 예산'], '2027-01-02 09:00')
    assert not summary.exists()
    cloud.delay_notice({'x':'deferred','y':'deferred','z':'published'}, ['주간 토큰 예산'], '2027-01-02 09:00')
    assert '::warning' in capsys.readouterr().out
    assert '2' in summary.read_text() and '2027-01-02 09:00' in summary.read_text()
    assert '주간 토큰 예산' in summary.read_text()
    cloud.delay_notice({'x':'pending'}, ['하루 검토 상한(16/16)'], '2027-01-02 09:00')
    assert '다음 날 00:00' in summary.read_text()
