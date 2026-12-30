"""X (@RolandDivine2) jobs, run by .github/workflows/x-admin.yml. Everything goes through X's official API.

ops (JSON list):
  {"op":"video","path":"studio/.../x.mp4","text":"...","key":"liclip-..."}   post a video with its statement
  {"op":"post","text":"...","media":["path"]}                                one post
  {"op":"list","limit":2000}       save my posts to state/x_posts.json (public posts only)
  {"op":"mentions","limit":50}     save new replies and tags to state/x_mentions.json
  {"op":"reply","to":"<id>","text":"...","approved":true}    only to people who replied to or tagged me
  {"op":"delete","file":"state/x_delete_<name>.json"}        file: {"approved_by_roland":"<date and his words>","ids":[...]}
Not here on purpose: messages (this repo is public, so messages would be too), and following, liking or
commenting on strangers' posts (X removed those from the API in 2026).
Empty credits are reported, never treated as a failure, so the other platforms still post.
"""
import json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from autopilot.lint import lint_slot
from autopilot.x_client import XClient, XError

DRY = os.environ.get("DRY_RUN") == "true"


def say(title, msg, kind="notice"):
    print(f"::{kind} title={title}::{str(msg)[:800]}".replace("\n", " "))


def lint(text):
    bad = [f"{r} {d}" for lvl, _, r, d in lint_slot({"x": {"enabled": True, "posts": [{"text": text}]}}) if lvl == "FAIL"]
    if bad:
        raise SystemExit("not posted, check failed: " + "; ".join(bad))


def save(name, data):
    p = ROOT / "state" / name
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(data, indent=1, ensure_ascii=False))


def do(x, o):
    op = o["op"]
    if op in ("video", "post"):
        lint(o["text"])
        media = [o["path"]] if op == "video" else o.get("media") or []
        ids = x.post_thread([{"text": o["text"], "media": media}], ROOT)
        say("X posted", x.url(ids[0]))
        if not DRY:
            with open(ROOT / "log" / "x.jsonl", "a") as f:
                f.write(json.dumps({"key": o.get("key"), "id": ids[0], "url": x.url(ids[0])}) + "\n")
    elif op == "list":
        posts = x.my_posts(int(o.get("limit", 200)))
        save("x_posts.json", posts)
        say("X list", f"{len(posts)} posts saved")
    elif op == "mentions":
        old = ROOT / "state" / "x_mentions.json"
        seen = json.loads(old.read_text()) if old.exists() else []
        new = x.mentions(int(o.get("limit", 50)), max((m["id"] for m in seen), key=int) if seen else None)
        save("x_mentions.json", (new + seen)[:500])
        say("X mentions", f"{len(new)} new")
    elif op == "reply":
        if o.get("approved") is not True:
            raise SystemExit("reply not sent: Roland has not approved it")
        lint(o["text"])
        say("X reply", x.url(x.create_post(o["text"], reply_to=str(o["to"]))))
    elif op == "delete":
        d = json.loads((ROOT / o["file"]).read_text())
        if not d.get("approved_by_roland"):
            raise SystemExit("nothing deleted: the list has no approval from Roland")
        done = set(d.get("deleted", []))
        try:
            for i in map(str, d["ids"]):
                if i not in done and x.delete_post(i):
                    done.add(i)
        finally:
            d["deleted"] = sorted(done)
            if not DRY:
                (ROOT / o["file"]).write_text(json.dumps(d, indent=1))
            say("X delete", f"{len(done)} of {len(d['ids'])} deleted")
    else:
        raise SystemExit(f"unknown op {op}")


def main():
    x = XClient(DRY)
    for o in json.loads(os.environ["OPS"]):
        try:
            do(x, o)
        except XError as e:
            if "credits-depleted" in str(e) or "HTTP 402" in str(e):
                say("X skipped", "API credits are empty. Top up at console.x.com", "warning")
                return
            raise


if __name__ == "__main__":
    main()
