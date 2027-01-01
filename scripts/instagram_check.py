import datetime as dt
"""Check the Instagram connection without posting: prints the account, profile fields and 28-day account insights (read-only)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from autopilot.ig_client import InstagramClient  # noqa: E402

try:
    c = InstagramClient()
    print(f"::notice title=instagram connected::@{c.username} (id {c.user_id})")
except Exception as e:
    print(f"::error title=instagram check failed::{str(e)[:500]}".replace("\n", " "))
    sys.exit(1)

def show(title, fn):
    try:
        print(f"::notice title={title}::" + json.dumps(fn(), ensure_ascii=False)[:3500])
    except Exception as e:
        print(f"::warning title={title} unavailable::{str(e)[:300]}")

show("recent media", lambda: c._req("get", f"{c.user_id}/media", params={"fields": "id,timestamp,media_type,permalink,caption", "limit": 6}).get("data"))
show("profile", lambda: c._req("get", "me", params={"fields": "username,name,account_type,biography,website,followers_count,follows_count,media_count,profile_picture_url"}))
for m, extra in [("reach,views,accounts_engaged,total_interactions,profile_links_taps,follows_and_unfollows", {"metric_type": "total_value"}),
                 ("reach", {"breakdown": "media_product_type", "metric_type": "total_value"}),
                 ("reach", {"breakdown": "follow_type", "metric_type": "total_value"})]:
    show(f"insights {m} {extra.get('breakdown','')}".strip(), lambda m=m, extra=extra: c._req("get", f"{c.user_id}/insights", params={"metric": m, "period": "day", "since": os.environ.get("SINCE") or (dt.date.today() - dt.timedelta(days=7)).isoformat(), "until": os.environ.get("UNTIL") or dt.date.today().isoformat(), **extra}).get("data"))
show("audience age gender", lambda: c._req("get", f"{c.user_id}/insights", params={"metric": "follower_demographics", "period": "lifetime", "metric_type": "total_value", "breakdown": "age,gender"}).get("data"))
show("audience country", lambda: c._req("get", f"{c.user_id}/insights", params={"metric": "follower_demographics", "period": "lifetime", "metric_type": "total_value", "breakdown": "country"}).get("data"))

def top_reels():
    """Roland, 7 Nov 2026: rank recent Reels by views (to pick what to repost on TikTok)."""
    media, after = [], None
    for _ in range(4):  # every post on the account, 100 a page
        d = c._req("get", f"{c.user_id}/media", params={"fields": "id,timestamp,media_product_type,permalink,caption", "limit": 100, **({"after": after} if after else {})})
        media += d.get("data", [])
        after = ((d.get("paging") or {}).get("cursors") or {}).get("after")
        if not after or not d.get("data"):
            break
    rows = []
    for m in media:
        reel = m.get("media_product_type") == "REELS"
        try:
            ins = c._req("get", f"{m['id']}/insights", params={"metric": "views,reach,saved,shares,likes,comments" + (",ig_reels_avg_watch_time" if reel else "")}).get("data", [])
            v = {i["name"]: i["values"][0]["value"] for i in ins}
            if reel:  # share who swiped away in the first 3 seconds (Meta added it in Dec 2025); not on every reel
                try:
                    sk = c._req("get", f"{m['id']}/insights", params={"metric": "reels_skip_rate"}).get("data", [])
                    v["skip"] = (sk[0].get("values") or [{}])[0].get("value", (sk[0].get("total_value") or {}).get("value")) if sk else None
                except Exception as e:  # noqa: BLE001
                    v["skip_err"] = str(e)[:120]
        except Exception as e:  # noqa: BLE001
            v = {"err": str(e)[:80]}
        rows.append((v.get("views", 0), m["timestamp"], (m.get("caption") or "")[:160].replace("\n", " "), v, m["permalink"], m["id"], "reel" if reel else "post"))
    for r in sorted(rows, key=lambda r: -(r[0] or 0)):
        print("REEL", json.dumps(r, ensure_ascii=False))

if os.environ.get("TOP"):
    top_reels()
