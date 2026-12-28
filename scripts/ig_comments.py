"""Instagram comments: list recent comments on the latest posts, or reply to one.
  list:  python scripts/ig_comments.py
  reply: python scripts/ig_comments.py <comment_id> "<text>"
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from autopilot.ig_client import InstagramClient  # noqa: E402

c = InstagramClient()
if len(sys.argv) >= 3 and sys.argv[1] and sys.argv[2]:
    r = c._req("post", f"{sys.argv[1]}/replies", data={"message": sys.argv[2]})
    print("::notice title=replied::", r)
    sys.exit(0)
if len(sys.argv) >= 2 and sys.argv[1] == "media":
    for m in c._req("get", f"{c.user_id}/media", params={"fields": "caption,permalink,timestamp", "limit": 12}).get("data", []):
        print("MEDIA", m["timestamp"], m["permalink"], (m.get("caption") or "").split("\n")[0][:60], "|", "Part 14 of 15" in (m.get("caption") or ""))
    sys.exit(0)
media, url, pr = [], f"{c.user_id}/media", {"fields": "id,caption,permalink,timestamp,comments_count", "limit": 50}
while True:  # every post, not only the newest
    r = c._req("get", url, params=pr)
    media += r.get("data", [])
    cur = ((r.get("paging") or {}).get("cursors") or {}).get("after")
    if not (r.get("paging") or {}).get("next") or not cur or len(media) >= 600:
        break
    pr = {**pr, "after": cur}
print(f"POSTS {len(media)} WITH COMMENTS {sum(1 for m in media if m.get('comments_count'))} TOTAL {sum(m.get('comments_count') or 0 for m in media)}")
for m in media:
    if not m.get("comments_count"):
        continue
    cap = (m.get("caption") or "").split("\n")[0][:80]
    print(f"=== {m['timestamp'][:10]} {m['permalink']} | {cap} | count {m['comments_count']}")
    pr = {"fields": "id,text,username,timestamp,hidden,replies{id,text,username,timestamp}", "limit": 50}
    while True:
        r = c._req("get", f"{m['id']}/comments", params=pr)
        for x in r.get("data", []):
            print(f"  [{x['id']}] {x['timestamp'][:10]} @{x.get('username')}: {x.get('text')!r}")
            for y in (x.get("replies") or {}).get("data", []):
                print(f"      > @{y.get('username')}: {y.get('text')!r}")
        cur = ((r.get("paging") or {}).get("cursors") or {}).get("after")
        if not (r.get("paging") or {}).get("next") or not cur:
            break
        pr = {**pr, "after": cur}
