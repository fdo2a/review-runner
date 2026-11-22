"""Cloudflare 가 파이썬 기본 User-Agent(Python-urllib)를 1010 으로 막는다(2026-11-22 첫 손 실행 403 실측).
제출 요청은 우리 이름의 User-Agent 를 단다."""
import os
import sys
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'bin'))
import jev_notify  # noqa: E402


class _Resp:
    status = 202

    def read(self, n=-1):
        return b''

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def test_submit_request_carries_our_user_agent(monkeypatch):
    seen = {}

    class _Opener:
        def open(self, req, timeout=None):
            seen['ua'] = req.get_header('User-agent')
            seen['auth'] = req.get_header('Authorization')
            return _Resp()

    monkeypatch.setattr(urllib.request, 'build_opener', lambda *a, **k: _Opener())
    assert jev_notify.http_post('https://example.invalid/digest', b'{}', 'k' * 40) == 202
    assert seen['ua'] == jev_notify.USER_AGENT
    assert not seen['ua'].startswith('Python-urllib')
    assert seen['auth'] == 'Bearer ' + 'k' * 40
