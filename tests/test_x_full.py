"""X features against a fake X server (no network, no credits)."""
import http.server, json, os, sys, threading
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import x_admin
from autopilot.x_client import XClient

CALLS = []; MODE = {"credits": True}; POLLS = {"n": 0}

class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _go(self):
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        CALLS.append((self.command, self.path.split("?")[0], body)); p = self.path
        code, out = 200, {}
        if not MODE["credits"]: code, out = 402, {"title": "Payment Required", "type": "https://api.x.com/2/problems/credits-depleted"}
        elif p.endswith("/initialize"): out = {"data": {"id": "77"}}
        elif p.endswith("/append"): out = {"data": {}}
        elif p.endswith("/finalize"): out = {"data": {"id": "77", "processing_info": {"state": "pending", "check_after_secs": 0}}}
        elif "command=STATUS" in p:
            POLLS["n"] += 1; out = {"data": {"processing_info": {"state": "succeeded" if POLLS["n"] > 1 else "in_progress", "check_after_secs": 0}}}
        elif p.startswith("/2/users/me"): out = {"data": {"id": "9", "username": "RolandDivine2"}}
        elif "/users/9/tweets" in p or "/users/9/mentions" in p:
            out = {"data": [{"id": "1", "text": "a"}], "meta": {} if "pagination_token" in p else {"next_token": "t"}}
        elif self.command == "DELETE": out = {"data": {"deleted": True}}
        elif p.startswith("/2/tweets"): code, out = 201, {"data": {"id": "555"}}
        b = json.dumps(out).encode(); self.send_response(code); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    do_GET = do_POST = do_DELETE = _go

@pytest.fixture
def x(monkeypatch, tmp_path):
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    for k in ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_SECRET"): monkeypatch.setenv(k, "k")
    for k in ("NO_PROXY", "no_proxy"): monkeypatch.setenv(k, "127.0.0.1")
    CALLS.clear(); MODE["credits"] = True; POLLS["n"] = 0
    (tmp_path / "log").mkdir(); monkeypatch.setattr(x_admin, "ROOT", tmp_path)
    c = XClient(); c.base = f"http://127.0.0.1:{srv.server_port}"; monkeypatch.setattr(x_admin, "XClient", lambda dry: c)
    yield c, tmp_path; srv.shutdown()

def go(monkeypatch, *ops): monkeypatch.setenv("OPS", json.dumps(ops)); x_admin.main()

def test_video_is_sent_in_parts_and_posted(x, monkeypatch):
    c, d = x; (d / "v.mp4").write_bytes(b"0" * (9 * 1024 * 1024))
    go(monkeypatch, {"op": "video", "path": "v.mp4", "text": "A statement", "key": "k"})
    paths = [p for _, p, _ in CALLS]
    assert sum(p.endswith("/append") for p in paths) == 3
    assert json.loads(CALLS[-1][2]) == {"text": "A statement", "media": {"media_ids": ["77"]}}
    assert "555" in (d / "log" / "x.jsonl").read_text()

def test_delete_needs_approval_and_resumes(x, monkeypatch):
    c, d = x; f = d / "l.json"; f.write_text(json.dumps({"ids": ["1", "2"]}))
    with pytest.raises(SystemExit): go(monkeypatch, {"op": "delete", "file": "l.json"})
    assert not [1 for m, _, _ in CALLS if m == "DELETE"]
    f.write_text(json.dumps({"approved_by_roland": "yes", "ids": ["1", "2"], "deleted": ["1"]}))
    go(monkeypatch, {"op": "delete", "file": "l.json"})
    assert [p for m, p, _ in CALLS if m == "DELETE"] == ["/2/tweets/2"]

def test_reply_needs_approval(x, monkeypatch):
    with pytest.raises(SystemExit): go(monkeypatch, {"op": "reply", "to": "1", "text": "hi"})
    go(monkeypatch, {"op": "reply", "to": "1", "text": "hi", "approved": True})
    assert json.loads(CALLS[-1][2])["reply"] == {"in_reply_to_tweet_id": "1"}

def test_lists_page_and_empty_credits_do_not_fail(x, monkeypatch):
    c, d = x; go(monkeypatch, {"op": "list", "limit": 50}, {"op": "mentions"})
    assert len(json.loads((d / "state" / "x_posts.json").read_text())) == 2
    MODE["credits"] = False; go(monkeypatch, {"op": "post", "text": "hello"})
