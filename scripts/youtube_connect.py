"""Runs inside GitHub Actions (workflow: youtube-connect).

REDIRECT_URL is the full address-bar URL Google sends you to after you approve,
e.g. https://github.com/RolandDivine/autopilot?state=autopilot-youtube&code=4/0A...
"""
import datetime as dt
import os
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from autopilot import yt_client  # noqa: E402


def main():
    raw = os.environ.get("REDIRECT_URL", "").strip()
    q = urllib.parse.parse_qs(urllib.parse.urlparse(raw).query)
    if q.get("error"):
        sys.exit(f"Google said: {q['error'][0]}")
    code = (q.get("code") or [""])[0]
    if not code:
        sys.exit("No code found. Paste the whole address-bar URL that starts with https://github.com/RolandDivine/autopilot?")
    tok = yt_client.exchange_code(code)
    if not tok.get("refresh_token"):
        sys.exit("Google didn't return a long-term sign-in. Open the sign-in link again (it asks for consent each time).")
    data = {"refresh_token": tok["refresh_token"], "connected": dt.date.today().isoformat()}
    ch = yt_client.YouTubeClient(tok=data).channel()  # checked before saving, so a wrong pick changes nothing
    name = ch["snippet"]["title"] if ch else "(no channel on this Google account)"
    if yt_client.CHANNEL_ID and (not ch or ch["id"] != yt_client.CHANNEL_ID):
        sys.exit(f"You picked the channel '{name}', not the expected one. Nothing was saved. Open the link again and pick the right channel.")
    data["channel"] = name
    if yt_client.ACCOUNT != "main":  # key pair for private jobs (scripts/yt_private.py)
        from autopilot import private_jobs
        old = yt_client.load() or {}
        data["job_key"] = old.get("job_key") or private_jobs.new_key()
        (yt_client.FILE.parent / f"jobs-{yt_client.ACCOUNT}.pub").write_text(private_jobs.public_of(data["job_key"]))
    yt_client.save(data)
    print(f"::notice title=YouTube connected::{name}")


if __name__ == "__main__":
    try:
        if not os.environ.get("YOUTUBE_CLIENT_SECRET"):
            raise SystemExit("The YOUTUBE_CLIENT_SECRET Actions secret is missing or empty (Settings -> Secrets and variables -> Actions).")
        main()
    except SystemExit as e:
        if e.code not in (0, None):
            print(f"::error title=youtube connect failed::{e.code}")
        raise
    except Exception as e:  # never print the code or tokens, only the reason
        print(f"::error title=youtube connect failed::{type(e).__name__}: {str(e)[:400]}".replace("\n", " "))
        sys.exit(1)
