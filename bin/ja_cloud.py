"""One Japanese edition run. Only the delivery job can push to the site."""
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

DAY = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
PAGE = rf"(?:posts|news|japan/daily)/{DAY}\.html"
CHART = rf"assets/yield_curve_{DAY}\.png"
PUBLIC = re.compile(rf"ja/(?:{PAGE}|_tm/{PAGE}\.json|{CHART}|(?:posts|news|state|japan/daily)\.json|(?:japan/)?index\.html)")
CACHE = re.compile(rf"(?:(?:attempts|budget|review_calls|ko_limit|ko_missing|limit|auth|last|chart/stamps)\.json|"
                   rf"tm/{PAGE}\.json|chart/ja/{CHART})")
STATE = Path("state/cache")
SITE = Path("site").resolve()
OUT = Path("delivery")
PUBLIC_SITE = "https://github.com/fdo2a/fdo2a.github.io.git"


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


def check_state(root):
    for name in ("budget.json", "review_calls.json", "attempts.json"):
        if not (root / name).is_file():
            raise RuntimeError("Missing counter or attempt history")
    for p in root.rglob("*"):
        if p.is_symlink() or (p.is_file() and not CACHE.fullmatch(p.relative_to(root).as_posix())):
            raise RuntimeError("Unexpected state file")


def copy_state(src, dst):
    for p in src.rglob("*"):
        rel = p.relative_to(src)
        if p.is_file() and not p.is_symlink() and CACHE.fullmatch(rel.as_posix()):
            (dst / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, dst / rel)
    check_state(dst)


def check_index(root, base):
    if git(root, "rev-parse", "HEAD") != base:
        raise RuntimeError("Site advanced. Rebuild against the next snapshot.")
    files = git(root, "diff", "--cached", "--no-renames", "--name-only", "-z")
    for name in filter(None, files.split("\0")):
        if not PUBLIC.fullmatch(name):
            raise RuntimeError("Change outside the publication paths")
        entry = git(root, "ls-files", "--stage", "--", name)
        if entry and not entry.startswith("100644 "):
            raise RuntimeError("Only regular files may be published")


def delay_notice(pages, brakes, reset):
    count = sum(status in ("deferred", "pending") for status in pages.values())
    if not count:
        return
    message = f"일본어판 {count}편 발행 대기"
    if any(b.startswith("주간 토큰 예산") for b in brakes):
        message += f" · 주간 토큰 예산 소진 · {reset} KST 초기화"
    elif any(b.startswith("하루 검토 상한") for b in brakes):
        message += " · 하루 검토 상한 도달 · 다음 날 00:00 KST 초기화"
    else:
        message += " · 작업별 대기 사유는 번역 실행 기록에서 확인하세요."
    print("::warning title=Japanese publication deferred::" + message)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as stream:
            print(message, file=stream)


def prepare(trial, cached=False):
    from scripts.ja import pipeline, review, runner

    cfg = runner.load_config(SITE)
    if not cfg.enabled or cfg.executor != "cloud":
        raise RuntimeError("Cloud publication is disabled")
    check_state(STATE)
    work = Path("work")
    copy_state(STATE, work)
    for p in (work / "tm").rglob("*.json"):
        published = SITE / "ja/_tm" / p.relative_to(work / "tm")
        if published.is_file() and p.read_bytes() == published.read_bytes():
            p.unlink()
    now = datetime.now(runner.KST)
    loc = runner.Local(work)
    for name in runner.CHECKS:
        loc.get(name)
    if loc.bad:
        raise RuntimeError("Corrupt state")
    print("KST", now.date(), "weekly tokens", runner.budget_used(loc, now, cfg),
          "daily reviews", runner.review_calls(loc, now), flush=True)
    if trial or cached:
        cfg.max_pages_per_tick = 0
    if trial:
        sample = "posts/2026-12-28.html"
        path = SITE / "ja" / sample
        approved = path.read_bytes()
        path.unlink()

    def verify(units, scope):
        return review.review(units, scope, meaning_only=True)

    verify.adjudicate = lambda items: review.adjudicate(items)
    rep = runner.tick(SITE, SITE, now=now, cfg=cfg, cache_dir=work, push=False,
                      translate=pipeline.real_translate(), review=verify)
    print("model pages", rep.model_pages, "tokens", rep.tokens, "pages", rep.pages,
          "brakes", rep.brakes, "signals", rep.signals, "errors", len(rep.errors))
    if not trial:
        delay_notice(rep.pages, rep.brakes, runner.next_reset(now, cfg.week_reset).strftime("%Y-%m-%d %H:%M"))
    if cached and (rep.model_pages or any(rep.tokens.values())):
        raise RuntimeError("Unexpected model usage during reassembly")
    if rep.corrupt or rep.skipped or rep.publish.startswith("보류"):
        raise RuntimeError("Incomplete run")
    if trial:
        if rep.model_pages or rep.errors or not path.is_file() or path.read_bytes() != approved:
            raise RuntimeError("Replay differs from approved page")
        print("Approved daily reproduced byte for byte with zero calls")
    if rep.errors or rep.auth:
        print("::warning::Check private state for page errors or subscription expiry")
    base = git(SITE, "rev-parse", "HEAD")
    git(SITE, "add", "-Af", "--", "ja")
    check_index(SITE, base)
    OUT.mkdir()
    (OUT / "base").write_text(base)
    with (OUT / "changes.patch").open("wb") as f:
        subprocess.run(["git", "diff", "--cached", "--binary", "--no-renames", "--", "ja"],
                       cwd=SITE, stdout=f, check=True)


def save():
    # Never copy model logs, the CLI's home, or arbitrary untracked files.
    if Path("work/budget.json").exists():
        copy_state(Path("work"), Path("next-cache"))
        shutil.rmtree(STATE)
        Path("next-cache").rename(STATE)


def refresh():
    """Reassemble once from saved approvals if another publisher moved main."""
    if not (OUT / "changes.patch").stat().st_size:
        return
    current = git(".", "ls-remote", "--exit-code", PUBLIC_SITE, "refs/heads/main").split()[0]
    if current == (OUT / "base").read_text():
        return
    print("Site advanced. Reassembling approved translations on the latest snapshot.")
    fresh = Path("refresh")
    fresh.mkdir()
    git(fresh, "clone", "--quiet", "--depth", "100", "--single-branch", "--branch", "main",
        PUBLIC_SITE, "site")
    for path in Path("code/scripts/ja").glob("*.py"):
        live = fresh / "site" / path.relative_to("code")
        if live.is_symlink() or live.read_bytes() != path.read_bytes():
            raise RuntimeError("Translation code changed during the run")
    check_state(STATE)
    copy_state(STATE, fresh / STATE)
    subprocess.run([sys.executable, str(Path(__file__).resolve()), "prepare", "cached"],
                   cwd=fresh, check=True)
    for name in ("budget.json", "review_calls.json"):
        if (fresh / "work" / name).read_bytes() != (STATE / name).read_bytes():
            raise RuntimeError("Usage changed during reassembly")
    OUT.rename("previous-delivery")
    (fresh / OUT).rename(OUT)


def deliver(trial):
    base = (OUT / "base").read_text()
    check_index(SITE, base)
    patch = (OUT / "changes.patch").resolve()
    if patch.stat().st_size:
        git(SITE, "apply", "--index", "--binary", str(patch))
        check_index(SITE, base)
        git(SITE, "commit", "-qm", f"ja: 번역판 갱신 (원본 {base[:7]})")
    if trial:
        git(SITE, "push", "--dry-run", "origin", "HEAD:main")
        print("Site dry run completed")
    elif patch.stat().st_size:
        git(SITE, "push", "origin", "HEAD:main")
        print("Published", git(SITE, "rev-parse", "HEAD"))


if __name__ == "__main__":
    action = sys.argv[1]
    if action == "save":
        save()
    elif action == "refresh":
        refresh()
    elif action == "seed":
        copy_state(Path(sys.argv[2]), STATE)
    elif action == "prepare" and sys.argv[2] == "cached":
        prepare(False, cached=True)
    elif action in ("prepare", "deliver"):
        if sys.argv[2] not in ("trial", "live"):
            raise SystemExit("Unknown mode")
        (prepare if action == "prepare" else deliver)(sys.argv[2] == "trial")
    else:
        raise SystemExit("Unknown action")
