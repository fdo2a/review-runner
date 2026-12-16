import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import pytest


@pytest.mark.parametrize("problem", ["missing", "extra", "symlink", "oversize", "unapproved", "ok"])
@pytest.mark.parametrize("kind", ["kr-weekly", "jp-weekly"])
def test_package_only_complete_private_weekly(tmp_path, problem, kind):
    folder = tmp_path / "input"
    attempt = folder / "attempt-1"
    attempt.mkdir(parents=True)
    for file in ("draft.html", "checks.log", "author.txt", "review.json"):
        (attempt / file).write_text("private")
    (folder / "replay.json").write_text(json.dumps(dict(
        attempt=1, kind=kind, input_commit="a"*40, key="2026-W50",
        mode="private_weekly_preflight", published=False,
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
    script = Path(__file__).resolve().parents[1] / "bin/weekly_delivery.py"
    out = tmp_path / "result.zip"
    result = subprocess.run([sys.executable, script, folder, out, "d"*32, "2026-W50", "a"*40, kind])
    if problem == "ok":
        assert result.returncode == 0
        with ZipFile(out) as z:
            assert "attempt-1/author.txt" not in z.namelist()
            assert z.read("delivery.txt") == b"d"*32
    else:
        assert result.returncode != 0 and not out.exists()


@pytest.mark.parametrize("problem", ["wrong_mode", "no_book", "stale", "wrong_digest", "ok"])
def test_us_daily_approved_and_bound_to_research(tmp_path, problem):
    folder = tmp_path / "input"
    attempt = folder / "attempt-1"
    attempt.mkdir(parents=True)
    for file in ("draft.html", "checks.log", "review.json", "author.txt"):
        (attempt/file).write_text("private")
    day = "2026-12-14"
    info = dict(research_sha256="c"*64)
    book = json.dumps({"report_date": day if problem != "stale" else "2026-12-11"})
    proof = dict(attempt=1, kind="us", key=day, input_commit="a"*40, published=False,
                 mode="private_us_daily_preflight", review="approved", inputs=info,
                 writer={"macro_next.json": book})
    if problem == "wrong_mode":
        proof.pop("mode")
    if problem == "no_book":
        proof.pop("writer")
    if problem == "wrong_digest":
        info["research_sha256"] = "e"*64
    (folder/"replay.json").write_text(json.dumps(proof))
    script = Path(__file__).resolve().parents[1] / "bin/weekly_delivery.py"
    target = tmp_path/"result.zip"
    result = subprocess.run([sys.executable, script, folder, target, "d"*32, day, "a"*40, "us", "c"*64])
    assert (result.returncode == 0) == (problem == "ok") == target.exists()


@pytest.mark.parametrize("kind", ["kr", "us-news", "kr-news"])
@pytest.mark.parametrize("case", ["mode", "wrong_market", "research", "ok"])
def test_other_regular_delivery(tmp_path, kind, case):
    folder = tmp_path/"input"
    attempt = folder/"attempt-1"
    attempt.mkdir(parents=True)
    for file in ("draft.html","checks.log","review.json","author.txt"):
        (attempt/file).write_text("private")
    day="2026-12-14"
    proof=dict(attempt=1, kind=kind, key=day, input_commit="a"*40, published=False,
               review="approved", mode="private_news_preflight", inputs={})
    if kind=="kr":
        proof.update(mode="private_kr_daily_preflight", inputs=dict(research_sha256="c"*64),
                     writer={"kr_stance_next.json":json.dumps({"date":day})})
    if case=="mode":
        proof["mode"]="private_weekly_preflight"
    if case=="wrong_market":
        proof["kind"]="us"
    (folder/"replay.json").write_text(json.dumps(proof))
    script = Path(__file__).resolve().parents[1]/"bin/weekly_delivery.py"
    target=tmp_path/"result.zip"
    digest="d"*64 if case=="research" else ("c"*64 if kind=="kr" else "")
    result=subprocess.run([sys.executable,script,folder,target,"d"*32,day,"a"*40,kind,digest])
    assert (result.returncode==0)==target.exists()==(case=="ok")


def test_us_daily_author_pin_is_preserved():
    flow=(Path(__file__).resolve().parents[1]/".github/workflows/codex-report-replay.yml").read_text()
    assert flow.count("inputs.kind == 'us' && '50a9a8d429e9d8a0df142bd51fcd5b69a922acae'")==2


def test_korean_news_author_pin():
    flow = (Path(__file__).resolve().parents[1]/".github/workflows/codex-report-replay.yml").read_text()
    assert flow.count("inputs.delivery_id && inputs.kind == 'kr-news' && 'f3cb8f4443bb5219d815aa99ef7cead98c8b5f69'") == 2
    assert flow.count("inputs.delivery_id && '84bff30eefbc99b0c06b2076ad271344a6a8eca2'") == 2


def test_us_weekly_relay_check_pin():
    flow = (Path(__file__).resolve().parents[1]/".github/workflows/codex-report-replay.yml").read_text()
    assert flow.count("inputs.delivery_id && inputs.kind == 'us-weekly' && 'ea43b972cc8d6062887f2d4bf36c9cf0fd1aff6c'") == 2

def test_japan_uses_only_the_reviewed_author_for_delivery():
    flow = (Path(__file__).resolve().parents[1] / ".github/workflows/codex-report-replay.yml").read_text()
    assert flow.count("inputs.delivery_id && inputs.kind == 'jp-weekly' && '6a172b8e62f489a053e1a8a80a6f8f3be3785789'") == 2
    assert '"$KIND" =~ ^(kr|us|jp)-weekly$' in flow
