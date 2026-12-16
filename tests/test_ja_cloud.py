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
    assert "ref: 4c2e03f0fe947a68a15ba5b2c0cc6b3e294e6beb\n          path: code" in workflow
    assert 'cmp "$path" "site/${path#code/}"' in workflow
