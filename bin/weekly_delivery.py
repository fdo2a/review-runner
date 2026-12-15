"""Package an immutable private candidate in the isolated delivery job."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from zipfile import ZIP_DEFLATED, ZipFile


def package(root, target, delivery, day, pin, kind):
    files = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError("Unexpected link")
        if path.is_dir():
            continue
        if not path.is_file() or not 0 < path.stat().st_size <= 5_000_000 or len(files) >= 9:
            raise ValueError("Invalid private delivery file")
        files[path.relative_to(root).as_posix()] = path
    proof = json.loads(files["replay.json"].read_bytes())
    n = proof["attempt"]
    if (type(n) is not int or n not in (1, 2) or not re.fullmatch("[0-9a-f]{32}", delivery)
            or kind not in ("us-weekly", "kr-weekly") or proof["kind"] != kind
            or not re.fullmatch(r"[0-9]{4}-W[0-9]{2}", day) or proof["key"] != day or proof["input_commit"] != pin
            or proof["mode"] != "private_weekly_preflight" or proof["published"] is not False
            or proof["review"] != "approved"):
        raise ValueError("Unexpected candidate")
    expected = {"replay.json"} | {f"attempt-{i}/{name}" for i in range(1, n+1)
                                 for name in ("draft.html", "review.json", "checks.log", "author.txt")}
    if set(files) != expected:
        raise ValueError("Unexpected private delivery contents")
    buf = BytesIO()
    with ZipFile(buf, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr("delivery.txt", delivery)
        for name in sorted(files):
            if not name.endswith("/author.txt"):
                archive.write(files[name], name)
    data = buf.getvalue()
    if len(data) > 1_000_000:
        raise ValueError("Result exceeds GitHub Contents limit")
    with target.open("xb") as f:
        f.write(data)
    print("sha256=" + sha256(data).hexdigest())


if __name__ == "__main__":
    package(Path(sys.argv[1]), Path(sys.argv[2]), *sys.argv[3:])
