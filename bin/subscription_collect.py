"""Run only fixed collectors from the reviewed code tree. The snapshot supplies data only."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def command(task, day, prev, refresh):
    if task in ("us", "kr", "us-tg", "kr-tg"):
        market = task.split("-")[0]
        folder = "kr/data" if market == "kr" else "data"
        if task.endswith("-tg"):
            cmd = ["scripts/fetch_telegram.py", "--market", market]
        else:
            cmd = ["scripts/fetch_kr_news.py" if market == "kr" else "scripts/fetch_news.py"]
        return cmd + ["--datadir", folder, "--bodydir", "_workspace/articles", "--date", day]
    if task in ("jp", "weekly"):
        args = ["scripts/fetch_japan_news.py", "--datadir", "japan/data", "--bodydir", "_workspace/articles"]
        if task == "jp":
            return args + ["--daily-session", day]
        return args + (["--date", day] if day else []) + (["--refresh"] if refresh else [])
    if task == "brokers":
        return ["scripts/fetch_japan_research.py"]
    if task in ("stocks", "jp-tg"):
        script = "fetch_japan_stock_news" if task == "stocks" else "fetch_telegram_jp"
        return [f"scripts/{script}.py", "--datadir", "japan/data", "--bodydir", "_workspace/articles",
                "--session", day, "--prev", prev]
    if task.startswith("shadow"):
        return ["scripts/japan_region_shadow.py", "classify", "--datadir",
                "japan/data/eval" if task == "shadow-eval" else "japan/data", "--providers", "codex"]
    raise ValueError("Unknown task")


def stage(snapshot, r):
    # Copy no code or configuration from a dispatch-selected commit.
    task, day = r["task"], r["day"]
    market = task.split("-")[0]
    prefix = {"us": "data", "kr": "kr/data"}.get(market, "japan/data")
    roots = [prefix+"/news", prefix+"/telegram"]
    if prefix == "japan/data":
        roots.append("japan/data/daily")
    if task == "shadow-eval":
        roots = ["japan/data/eval/news/region_shadow"]
    if task in ("us-tg", "kr-tg"):
        roots.append("versions/"+market)
    for root in roots:
        candidates = (snapshot/root).rglob("*.json")
        for src in candidates:
            name = src.relative_to(snapshot)
            if root.startswith("versions/") and "/telegram/" not in str(name):
                continue
            if not re.fullmatch(r"[0-9A-Za-z_./-]+", str(name)) or src.resolve() != src:
                raise ValueError("Invalid source path")
            name.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, name)
    if task == "stocks":
        p = Path(f"japan/data/daily/candidate/{day}.json")
        p.parent.mkdir(parents=True, exist_ok=True)
        groups = [dict(id=g, members=[dict(code=c, name=n)]) for g,c,n in r["extra"]]
        p.write_text(json.dumps(dict(movers=dict(basis="contrib", groups=groups))))
    if task == "jp-tg":
        p = Path(f"japan/data/news/daily/{day}.json")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(dict(items=r["extra"])))


def probe():
    from us import news_summary as ns
    from scripts.ja import translate
    source = ("가상 기업의 결산 자료다. 매출은 전년 대비 8% 늘어난 540억원으로 집계됐다. "
              "영업이익은 36억원으로 10% 줄었다. 회사는 신규 생산라인 감가상각비와 운송비 증가를 "
              "이익 감소의 원인으로 꼽았다. 주요 거래처가 계약 물량을 앞당겨 인도해 달라고 요청해 "
              "해외 매출이 늘었다. 회사는 하반기 판매단가를 고객사와 논의 중이며, 연간 전망을 제시하지 않았다. "
              "재고자산은 전년보다 3억원 적은 12억원이다. 연구개발 인력을 확충하되 증설은 수요를 본 뒤 "
              "결정하기로 했다. 일회성 비용은 이번 실적에 포함되지 않았다. 영업활동 현금흐름은 28억원이다. "
              "배당 여부는 주주총회에서 결정한다. 국내 매출은 전년과 비슷했다. "
              "경영진은 매출에서 해외 고객이 차지하는 비중이 60%로 전년보다 5%포인트 늘었다고 밝혔다. "
              "연간 공급계약에 따른 인도 시점만 앞당겨졌으며 계약 물량은 달라지지 않았다. "
              "회사는 다음 분기 기존 설비의 정기 보수를 위해 2주간 생산을 중단할 예정이다. "
              "이 기간 주문에는 미리 생산해 둔 재고로 대응하고 외주 생산을 늘릴 계획은 없다고 설명했다. "
              "제품 배송에는 지장이 없을 것으로 예상했지만 보수 비용이 이익에 미칠 영향은 공개하지 않았다.")
    text, why = ns.summarize_one(ns.make_client(), ns.CODEX_MODEL, {}, source, system=ns.SYSTEM_KO_SOURCE)
    if not text or why or "540" not in text:
        raise ValueError(f"Subscription summary rejected ({why or 'key revenue missing'})")
    verdict, _ = translate.call("Check whether the draft matches the evidence, using only this data.",
        {"source":source, "draft":"가상 기업의 영업이익은 36억원으로 10% 증가했다."},
        {"type":"object","properties":{"approved":{"type":"boolean"}},"required":["approved"],
         "additionalProperties":False}, "high", model=ns.CODEX_MODEL, timeout=100)
    if verdict.get("approved") is not False:
        raise ValueError("Independent numeric check failed")
    print("Astra subscription summary accepted and reversed direction rejected")


def main():
    from scripts.ci import subscription_collection as handoff
    request = json.loads(os.environ.pop("REQUEST"))
    handoff.check(request)
    if request["nonce"] != os.environ.pop("NONCE") or request["base"] != os.environ.pop("BASE"):
        raise ValueError("Request identity mismatch")
    root = Path.cwd()
    snapshot = root/"snapshot"
    if subprocess.check_output(["git","rev-parse","HEAD"], cwd=snapshot, text=True).strip() != request["base"]:
        raise ValueError("Snapshot mismatch")
    with TemporaryDirectory() as scratch:
        os.chdir(scratch)
        for folder in ("config",):
            shutil.copytree(root/"code"/folder, folder, symlinks=True)
        stage(snapshot, request)
        match = re.compile(handoff.pattern(request))
        def files():
            return {str(p): p.read_bytes() for p in Path().rglob("*.json")
                    if match.fullmatch(str(p)) and p.resolve() == Path.cwd()/p}
        before = files()
        if request["task"] == "probe":
            probe()
            rc = 0
        else:
            args = command(*(request[k] for k in ("task","day","prev","refresh")))
            args[0] = str(root/"code"/args[0])
            env = dict(os.environ, PYTHONPATH=str(root/"code"))
            rc = subprocess.run([sys.executable, *args], env=env, timeout=1400 if request["task"] == "weekly" else 690).returncode
        changes = {p: (before.get(p, b""), b) for p,b in files().items() if before.get(p) != b}
        response = handoff.bundle(request, int(rc != 0), changes)
        out = root/"delivery"/"reply.json"
        out.parent.mkdir()
        out.write_text(json.dumps(response))
        if out.stat().st_size > handoff.REPLY_LIMIT:
            raise ValueError("Reply too large")
        os.chdir(root)


if __name__ == "__main__":
    main()
