"""Post to X with the official API (OAuth 1.0a user context).

Secrets (GitHub Actions secrets):
    X_API_KEY, X_API_SECRET            app "consumer" keys
    X_ACCESS_TOKEN, X_ACCESS_SECRET    your account's tokens (app must have Read and Write)

Pricing note: X's API is pay-per-use. Every tweet in a thread is one post.
"""
import mimetypes
import os
import time

import requests
from requests_oauthlib import OAuth1

from . import load_config


class XError(RuntimeError):
    pass


class XClient:
    def __init__(self, dry_run=False):
        self.cfg = load_config()
        self.base = self.cfg["x_api_base"].rstrip("/")
        self.dry_run = dry_run
        if not dry_run:
            missing = [k for k in ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_SECRET") if not os.environ.get(k)]
            if missing:
                raise XError(f"missing secrets: {', '.join(missing)}")
            self.auth = OAuth1(os.environ["X_API_KEY"], os.environ["X_API_SECRET"],
                               os.environ["X_ACCESS_TOKEN"], os.environ["X_ACCESS_SECRET"])

    def _check(self, r, what):
        if r.status_code >= 300:
            raise XError(f"{what} failed: HTTP {r.status_code} {r.text[:500]}")
        return r.json() if r.content else {}

    def upload_media(self, path):
        """Simple upload for images (PNG/JPG/GIF under 5 MB)."""
        if self.dry_run:
            return f"dry-media:{os.path.basename(path)}"
        mime = mimetypes.guess_type(path)[0] or "image/png"
        with open(path, "rb") as f:
            r = requests.post(f"{self.base}/2/media/upload", auth=self.auth,
                              files={"media": (os.path.basename(path), f, mime)},
                              data={"media_category": "tweet_image", "media_type": mime}, timeout=60)
        data = self._check(r, "media upload")
        media_id = (data.get("data") or {}).get("id") or data.get("media_id_string")
        if not media_id:
            raise XError(f"media upload returned no id: {data}")
        return media_id

    def upload_video(self, path, chunk=4 * 1024 * 1024, wait=600):
        """Chunked upload for MP4 (initialize, append, finalize, then wait for processing). Returns the media id."""
        size = os.path.getsize(path)
        if self.dry_run:
            print(f"[dry-run] X video: {path} ({size / 1e6:.1f} MB, {-(-size // chunk)} parts)")
            return f"dry-video:{os.path.basename(path)}"
        base = f"{self.base}/2/media/upload"
        d = self._check(requests.post(f"{base}/initialize", auth=self.auth, timeout=60, json={
            "media_type": "video/mp4", "total_bytes": size, "media_category": "tweet_video"}), "video initialize")["data"]
        mid = d["id"]
        with open(path, "rb") as f:
            for n, part in enumerate(iter(lambda: f.read(chunk), b"")):
                for attempt in range(3):
                    r = requests.post(f"{base}/{mid}/append", auth=self.auth, timeout=180,
                                      data={"segment_index": str(n)}, files={"media": ("part", part, "application/octet-stream")})
                    if r.status_code < 500 and r.status_code != 429:
                        break
                    time.sleep(10 * (attempt + 1))
                self._check(r, f"video part {n}")
        info = (self._check(requests.post(f"{base}/{mid}/finalize", auth=self.auth, timeout=120), "video finalize")
                .get("data") or {}).get("processing_info")
        end = time.time() + wait
        while info and info.get("state") != "succeeded":
            if info.get("state") == "failed":
                raise XError(f"X could not process the video: {info}")
            if time.time() > end:
                raise XError("X was still processing the video after 10 minutes")
            time.sleep(min(int(info.get("check_after_secs") or 5), 30))
            info = (self._check(requests.get(base, auth=self.auth, timeout=30, params={"command": "STATUS", "media_id": mid}),
                                "video status").get("data") or {}).get("processing_info")
        return mid

    def me(self):
        if not getattr(self, "_me", None):
            self._me = self._check(requests.get(f"{self.base}/2/users/me", auth=self.auth, timeout=30,
                                                params={"user.fields": "public_metrics"}), "who am I")["data"]
        return self._me

    def _pages(self, path, what, limit, **params):
        out, token = [], None
        while len(out) < limit:
            q = {"max_results": min(100, max(5, limit - len(out))), **params}
            if token:
                q["pagination_token"] = token
            data = self._check(requests.get(f"{self.base}{path}", auth=self.auth, timeout=30, params=q), what)
            out += data.get("data") or []
            token = (data.get("meta") or {}).get("next_token")
            if not token:
                break
        return out[:limit]

    def my_posts(self, limit=100):
        """My own posts, newest first (about $0.001 each)."""
        return self._pages(f"/2/users/{self.me()['id']}/tweets", "my posts", limit,
                           **{"tweet.fields": "created_at,public_metrics,referenced_tweets,in_reply_to_user_id"})

    def mentions(self, limit=50, since_id=None):
        """People who replied to or tagged me. Those are the only posts X lets an app reply to (rule of 23 Feb 2026)."""
        extra = {"since_id": since_id} if since_id else {}
        return self._pages(f"/2/users/{self.me()['id']}/mentions", "mentions", limit,
                           **{"tweet.fields": "created_at,author_id,conversation_id", **extra})

    def delete_post(self, tweet_id):
        """Permanent. Callers must hold a list Roland approved (scripts/x_admin.py enforces it)."""
        if self.dry_run:
            print("[dry-run] X delete:", tweet_id)
            return True
        for attempt in range(3):
            r = requests.delete(f"{self.base}/2/tweets/{tweet_id}", auth=self.auth, timeout=30)
            if r.status_code == 429 and attempt < 2:  # 50 deletes per 15 minutes
                time.sleep(max(30, int(r.headers.get("x-rate-limit-reset", 0)) - int(time.time()) + 5))
                continue
            return bool((self._check(r, "delete").get("data") or {}).get("deleted"))

    def create_post(self, text, reply_to=None, media_ids=None):
        body = {"text": text}
        if reply_to:
            body["reply"] = {"in_reply_to_tweet_id": reply_to}
        if media_ids:
            body["media"] = {"media_ids": list(media_ids)}
        if self.dry_run:
            print("[dry-run] X post:", body)
            return f"dry-{abs(hash(text)) % 10**8}"
        for attempt in range(3):
            r = requests.post(f"{self.base}/2/tweets", auth=self.auth, json=body, timeout=30)
            if r.status_code == 429 and attempt < 2:
                time.sleep(30 * (attempt + 1))
                continue
            return self._check(r, "create post")["data"]["id"]

    def post_thread(self, posts, media_root):
        """posts: [{"text":..., "media":[relpath,...]}]. Returns list of tweet ids."""
        ids, prev = [], None
        for p in posts:
            media_ids = [(self.upload_video if str(m).lower().endswith(".mp4") else self.upload_media)(str(media_root / m))
                         for m in (p.get("media") or [])]
            prev = self.create_post(p["text"], reply_to=prev, media_ids=media_ids or None)
            ids.append(prev)
        return ids

    def metrics(self, tweet_ids):
        """Public metrics for up to 100 tweets (each read is billed)."""
        if self.dry_run or not tweet_ids:
            return {}
        r = requests.get(f"{self.base}/2/tweets", auth=self.auth, timeout=30,
                         params={"ids": ",".join(tweet_ids[:100]), "tweet.fields": "public_metrics,created_at"})
        data = self._check(r, "metrics")
        return {t["id"]: t.get("public_metrics", {}) for t in data.get("data", [])}

    def url(self, tweet_id):
        return f"https://x.com/{self.cfg['handles']['x']}/status/{tweet_id}"
