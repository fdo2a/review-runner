import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import pytest


@pytest.mark.parametrize("problem", ["missing", "extra", "symlink", "oversize", "unapproved", "ok"])
def test_package_only_complete_private_news(tmp_path, problem):
    folder = tmp_path / "input"
    attempt = folder / "attempt-1"
    attempt.mkdir(parents=True)
    for file in ("draft.html", "checks.log", "author.txt", "review.json"):
        (attempt / file).write_text("private")
    (folder / "replay.json").write_text(json.dumps(dict(
        attempt=1, kind="kr-news", input_commit="a"*40, key="2026-12-14",
        mode="private_news_preflight", published=False,
        review="approved" if problem != "unapproved" else "changes_required")))
    if problem == "missing":
        (attempt / "checks.log").unlink()
    if problem == "extra":
        (folder / "private").touch()
    if problem == "symlink":
        (attempt / "draft.html").unlink()
        (attempt / "draft.html").symlink_to(attempt / "author.txt")
    if problem == "oversize":
        (attempt / "review.json").write_bytes(b"1"*5000001)
    script = Path(__file__).resolve().parents[1] / "bin/news_delivery.py"
    out = tmp_path / "result.zip"
    result = subprocess.run([sys.executable, script, folder, out, "d"*32, "2026-12-14", "a"*40])
    if problem == "ok":
        assert result.returncode == 0
        with ZipFile(out) as z:
            assert "attempt-1/author.txt" not in z.namelist()
            assert z.read("delivery.txt") == b"d"*32
    else:
        assert result.returncode != 0 and not out.exists()
