"""Facebook Page admin. OPS env = JSON list of ops; each op's result is printed, failures don't stop the rest.

  {"op": "show"}                                       current Page details
  {"op": "video", "path": "...mp4", "description": "...", "title": "..."}  post a video to the Page
  {"op": "info", "about": "...", "description": "...", "website": "..."}
  {"op": "picture", "path": "assets/facebook/profile.jpg"}
  {"op": "cover", "path": "assets/facebook/cover.jpg"}
  {"op": "insights", "days": 30}                       read-only: followers, page metrics, recent posts with reactions
  {"op": "videos"}                                     read-only: Page videos and Reels (id, date, description start)
  {"op": "video_thumb", "id": "<video id>", "path": "assets/covers/x.jpg"}   set a posted video's thumbnail
  {"op": "name", "name": "..."}                        Meta usually only allows this in the app
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from autopilot.fb_client import FacebookClient, FacebookError  # noqa: E402

RAW = "https://raw.githubusercontent.com/{}/main/{}"


def url(path):
    return RAW.format(os.environ.get("GITHUB_REPOSITORY", "RolandDivine/autopilot"), path)


def run(c, o):
    op = o["op"]
    if op == "show":
        return c._req("GET", c.page_id, params={"fields": "name,username,about,description,website,category,link,picture{url},cover"})
    if op == "info":
        data = {k: o[k] for k in ("about", "description", "website") if k in o}
        out = {}
        for k, v in data.items():  # one field at a time, so one refusal doesn't block the others
            try:
                out[k] = c._req("POST", c.page_id, data={k: v})
            except FacebookError as e:
                out[k] = f"FAILED {e}"
        return out
    if op == "video":  # {"op":"video","path":"assets/reels/x.mp4","description":"...","title":"..."}
        r = c.post_video(url(o["path"]), o.get("description", ""), o.get("title"))
        print(f"::notice title=facebook video::{r}")
        return r
    if op == "picture":
        return c._req("POST", f"{c.page_id}/picture", data={"picture": url(o["path"])})
    if op == "cover":
        photo = c._req("POST", f"{c.page_id}/photos", data={"url": url(o["path"]), "published": "false"})
        return c._req("POST", c.page_id, data={"cover": photo["id"], "no_feed_story": "true"})
    if op == "videos":
        out = []
        for edge in ("videos", "video_reels"):
            d = c._req("GET", f"{c.page_id}/{edge}", params={"fields": "id,description,created_time", "limit": 100})
            out += [{"id": v["id"], "date": (v.get("created_time") or "")[:10], "desc": (v.get("description") or "")[:120], "edge": edge} for v in d.get("data", [])]
        for v in out:
            print("FBV " + json.dumps(v, ensure_ascii=False))
        return len(out)
    if op == "video_thumb":
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), o["path"]), "rb") as f:
            return c._req("POST", f"{o['id']}/thumbnails", files={"source": f}, data={"is_preferred": "true"})
    if op == "reels":
        d = c._req("GET", f"{c.page_id}/video_reels", params={"fields": "id,description,created_time,status", "limit": 100})
        return [(v["id"], v.get("created_time"), (v.get("description") or "")[:60], v.get("status", {}).get("video_status")) for v in d.get("data", [])]
    if op == "insights":
        days = int(o.get("days", 30))
        out = {"page": c._req("GET", c.page_id, params={"fields": "name,fan_count,followers_count"})}
        metrics = ["page_media_view", "page_total_media_view_unique", "page_post_engagements", "page_follows",
                   "page_daily_follows_unique", "page_video_views", "page_views_total", "page_impressions", "page_impressions_unique"]
        for m in metrics:  # one at a time: Meta retires metrics often, so a refusal is just reported
            try:
                d = c._req("GET", f"{c.page_id}/insights", params={"metric": m, "period": "day", "since": f"-{days}days"})
                vals = [v.get("value") for item in d.get("data", []) for v in item.get("values", [])]
                nums = [v for v in vals if isinstance(v, (int, float))]
                out[m] = {"days": len(vals), "sum": sum(nums)}
            except Exception as e:  # noqa: BLE001
                out[m] = f"unavailable: {str(e)[:90]}"
        try:
            posts = c._req("GET", f"{c.page_id}/posts", params={
                "fields": "created_time,message,permalink_url,reactions.summary(total_count).limit(0),comments.summary(total_count).limit(0),shares",
                "limit": 40})
            out["posts"] = [(p.get("created_time", "")[:10], (p.get("message") or "")[:50],
                             p.get("reactions", {}).get("summary", {}).get("total_count"),
                             p.get("comments", {}).get("summary", {}).get("total_count"),
                             p.get("shares", {}).get("count")) for p in posts.get("data", [])]
        except Exception as e:  # noqa: BLE001
            out["posts"] = f"unavailable: {str(e)[:120]}"
        try:
            reels = c._req("GET", f"{c.page_id}/video_reels", params={"fields": "id,created_time,description,post_id", "limit": 40})
            rows = []
            for v in reels.get("data", []):
                try:
                    i = c._req("GET", f"{v['id']}/video_insights", params={"metric": "blue_reels_play_count,post_video_avg_time_watched"})
                    m = {x["name"]: (x.get("values") or [{}])[0].get("value") for x in i.get("data", [])}
                except Exception as e:  # noqa: BLE001
                    m = f"n/a {str(e)[:40]}"
                rows.append((v.get("created_time", "")[:10], (v.get("description") or "")[:40], m))
            out["reels"] = rows
        except Exception as e:  # noqa: BLE001
            out["reels"] = f"unavailable: {str(e)[:120]}"
        return out
    if op == "name":
        return c._req("POST", c.page_id, data={"name": o["name"]})
    raise ValueError(f"unknown op {op}")


def main():
    c = FacebookClient()
    bad = 0
    for o in json.loads(os.environ["OPS"]):
        try:
            print(f"[{o['op']}] OK", json.dumps(run(c, o), ensure_ascii=False)[:12000])
        except Exception as e:  # noqa: BLE001
            bad += 1
            print(f"[{o['op']}] FAILED {e}")
    print(f"::notice::{bad} op(s) failed" if bad else "::notice::all ops done")


if __name__ == "__main__":
    main()
