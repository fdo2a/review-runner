"""Bind a non-publishing trial to its frozen Japan evidence."""
import json
import re
from pathlib import Path
import sys
import run_review as existing


def shadow_identity(bundle, session, data_commit):
    path = bundle / 'manifest.json'
    try:
        manifest = json.loads(path.read_bytes())
        rid = manifest.get('request_id')
        if not (re.fullmatch(r'\d{4}-\d{2}-\d{2}', session)
                and existing.SHA.fullmatch(data_commit)
                and isinstance(rid, str) and existing.REQUEST_ID.fullmatch(rid)
                and rid.startswith(f'jp-{session}-')
                and manifest.get('section') == 'jp' and manifest.get('date') == session
                and manifest.get('post_path') == f'japan/daily/{session}.html'
                and manifest.get('data_commit') == data_commit):
            raise ValueError
    except (AttributeError, OSError, TypeError, ValueError) as exc:
        raise ValueError('Japan daily trial bundle does not match the requested session and input commit') from exc
    return rid, existing.sha256_file(path)[:40]


if __name__ == "__main__":
    bundle, session, commit, tree, result, refreshed = sys.argv[1:]
    rid, sha = shadow_identity(Path(bundle), session, commit)
    sys.exit(existing.main(["--request-id", rid, "--draft-sha", sha, "--bundle", bundle,
                            "--workdir", tree, "--out", result, "--auth-out", refreshed]))
