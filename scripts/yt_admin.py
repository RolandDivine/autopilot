"""Manage the YouTube channel (Actions -> youtube-admin). OPS is a JSON list of operations, run in order:

  {"op": "list_videos"}                                   -> every upload: id, title, privacy, views (into the job summary)
  {"op": "set_privacy", "ids": ["..."], "privacy": "private"}   (public / unlisted / private; never deletes)
  {"op": "update_video", "id": "...", "title": "...", "description": "...", "tags": [...]}
  {"op": "update_channel", "description": "...", "keywords": "...", "trailer": "<video id>", "country": "NG"}
  {"op": "create_playlist", "title": "...", "description": "...", "privacy": "public", "video_ids": [...]}
  {"op": "add_to_playlist", "playlist_id": "...", "video_ids": [...]}
  {"op": "list_sections"} / {"op": "set_sections", "sections": [<channelSection resources>]}
  {"op": "banner", "path": "assets/youtube/banner.jpg"}
  {"op": "watermark", "path": "assets/youtube/watermark.png"}
  {"op": "caption", "id": "<video id>", "path": "<.srt or .vtt>", "language": "en"}
  {"op": "analytics", "days": 28}                         -> views, watch time, subs per video
  {"op": "list_comments", "max": 50} / {"op": "reply", "comment_id": "...", "text": "..."}
  {"op": "thumbnail", "id": "<video id>", "path": "<.jpg>"}   (channel must be phone-verified)
  {"op": "comment", "id": "<our video id>", "text": "..."}  (top-level comment on our own video; pin it in Studio)
  {"op": "hide_comment", "comment_id": "..."}             (sets moderation status to heldForReview)
Results go to the job summary and to log/youtube/<date>-<op>.json is NOT written (repo is public): summary only.
"""
import datetime as dt
import json
import os
import sys

import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from autopilot.yt_client import YouTubeClient  # noqa: E402

c = YouTubeClient()
ch = c.api("GET", "channels", {"part": "id,snippet,brandingSettings,contentDetails", "mine": "true"})["items"][0]
CID, UPLOADS = ch["id"], ch["contentDetails"]["relatedPlaylists"]["uploads"]
out = []


def say(title, data):
    out.append(f"### {title}\n```json\n{json.dumps(data, indent=1, ensure_ascii=False)[:60000]}\n```")
    txt = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    parts = [txt[i:i + 3000] for i in range(0, len(txt), 3000)][:30]
    for n, part in enumerate(parts):  # annotations are how results are read back (max 10 per level)
        lvl = ("notice", "warning", "error")[n // 10]
        print(f"::{lvl} title={title} {n + 1}/{len(parts)}::{part}")


def uploads():
    ids, tok = [], None
    while True:
        r = c.api("GET", "playlistItems", {"part": "contentDetails", "playlistId": UPLOADS, "maxResults": 50, **({"pageToken": tok} if tok else {})})
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        tok = r.get("nextPageToken")
        if not tok:
            return ids


def videos(ids):
    res = []
    for i in range(0, len(ids), 50):
        res += c.api("GET", "videos", {"part": "snippet,status,statistics,contentDetails", "id": ",".join(ids[i:i + 50])}).get("items", [])
    return res


def add_item(pid, vid):
    import time
    for a in range(6):
        try:
            return c.api("POST", "playlistItems", {"part": "snippet"},
                         {"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}})
        except Exception as e:
            if "409" not in str(e) and "50" not in str(e)[:40] or a == 5:
                raise
            time.sleep(4 + 4 * a)


def playlists():
    return c.api("GET", "playlists", {"part": "snippet,status,contentDetails", "mine": "true", "maxResults": 50}).get("items", [])


def upload_media(url, path, mime, params):
    with open(path, "rb") as f:
        r = requests.post(url, headers={**c.h, "Content-Type": mime}, params=params, data=f, timeout=300)
    if not r.ok:
        raise RuntimeError(f"{url}: HTTP {r.status_code} {r.text[:300]}")
    return r.json() if r.text else {}


def run(o):
    op = o["op"]
    if op == "list_videos":
        say("videos", [{"id": v["id"], "title": v["snippet"]["title"], "privacy": v["status"]["privacyStatus"],
                        "published": v["snippet"]["publishedAt"][:10], "views": v.get("statistics", {}).get("viewCount")}
                       for v in videos(uploads())])
    elif op == "set_privacy":
        assert o["privacy"] in ("public", "unlisted", "private")
        for v in videos(o["ids"]):
            c.api("PUT", "videos", {"part": "status"}, {"id": v["id"], "status": {**v["status"], "privacyStatus": o["privacy"]}})
        say("privacy set", {"ids": o["ids"], "privacy": o["privacy"]})
    elif op == "update_video":
        v = videos([o["id"]])[0]
        sn = {k: v["snippet"][k] for k in ("title", "description", "tags", "categoryId") if k in v["snippet"]}
        sn.update({k: o[k] for k in ("title", "description", "tags") if k in o})
        c.api("PUT", "videos", {"part": "snippet"}, {"id": o["id"], "snippet": sn})
        say("video updated", {"id": o["id"], "title": sn["title"]})
    elif op == "update_channel":
        b = ch["brandingSettings"]
        bc = b.setdefault("channel", {})
        for k, key in (("description", "description"), ("keywords", "keywords"), ("trailer", "unsubscribedTrailer"), ("country", "country")):
            if k in o:
                bc[key] = o[k]
        c.api("PUT", "channels", {"part": "brandingSettings"}, {"id": CID, "brandingSettings": {"channel": bc}})
        say("channel updated", {k: o[k] for k in o if k != "op"})
    elif op == "create_playlist":
        same = [p for p in playlists() if p["snippet"]["title"] == o["title"]]
        p = same[0] if same else c.api("POST", "playlists", {"part": "snippet,status"}, {"snippet": {"title": o["title"], "description": o.get("description", "")},
                                                                    "status": {"privacyStatus": o.get("privacy", "public")}})
        try:
            have = {i["contentDetails"]["videoId"] for i in c.api("GET", "playlistItems", {"part": "contentDetails", "playlistId": p["id"], "maxResults": 50}).get("items", [])}
        except Exception:
            have = set()
        for vid in o.get("video_ids", []):
            if vid not in have:
                add_item(p["id"], vid)
        say("playlist created", {"id": p["id"], "title": o["title"], "videos": len(o.get("video_ids", []))})
    elif op == "add_to_playlist":
        pid = o.get("playlist_id") or [p["id"] for p in playlists() if p["snippet"]["title"] == o["playlist"]][0]
        for vid in o["video_ids"]:
            add_item(pid, vid)
        say("added to playlist", o)
    elif op == "update_playlist":
        p = [x for x in playlists() if x["id"] == o["id"]][0]
        sn = {"title": o.get("title", p["snippet"]["title"]), "description": o.get("description", p["snippet"].get("description", ""))}
        c.api("PUT", "playlists", {"part": "snippet,status"}, {"id": o["id"], "snippet": sn,
              "status": {"privacyStatus": o.get("privacy", p["status"]["privacyStatus"])}})
        say("playlist updated", o)
    elif op == "dedupe_playlist":  # removes repeated entries of the same video (the video itself is untouched)
        seen, removed = set(), 0
        for it in c.api("GET", "playlistItems", {"part": "contentDetails", "playlistId": o["id"], "maxResults": 50}).get("items", []):
            v = it["contentDetails"]["videoId"]
            if v in seen:
                c.api("DELETE", "playlistItems", {"id": it["id"]})
                removed += 1
            seen.add(v)
        say("playlist deduped", {"id": o["id"], "removed": removed})
    elif op == "list_playlists":
        say("playlists", [{"id": p["id"], "title": p["snippet"]["title"], "privacy": p["status"]["privacyStatus"],
                           "items": p["contentDetails"]["itemCount"]} for p in playlists()])
    elif op == "list_sections":
        say("sections", c.api("GET", "channelSections", {"part": "snippet,contentDetails", "mine": "true"}).get("items", []))
    elif op == "set_sections":
        for s in c.api("GET", "channelSections", {"part": "id", "mine": "true"}).get("items", []):
            c.api("DELETE", "channelSections", {"id": s["id"]})
        for i, s in enumerate(o["sections"]):
            s.setdefault("snippet", {})["position"] = i
            c.api("POST", "channelSections", {"part": "snippet,contentDetails"}, s)
        say("sections set", len(o["sections"]))
    elif op == "banner":
        url = upload_media("https://www.googleapis.com/upload/youtube/v3/channelBanners/insert", o["path"], "image/jpeg", {})["url"]
        c.api("PUT", "channels", {"part": "brandingSettings"}, {"id": CID, "brandingSettings": {**{"channel": ch["brandingSettings"]["channel"]}, "image": {"bannerExternalUrl": url}}})
        say("banner set", {"path": o["path"]})
    elif op == "watermark":
        meta = {"timing": {"type": "offsetFromEnd", "offsetMs": 15000, "durationMs": 15000}, "position": {"type": "corner", "cornerPosition": "topRight"}}
        r = requests.post("https://www.googleapis.com/upload/youtube/v3/watermarks/set", headers=c.h, timeout=120,
                          params={"channelId": CID, "uploadType": "multipart"},
                          files={"meta": (None, json.dumps(meta), "application/json"), "media": (os.path.basename(o["path"]), open(o["path"], "rb"), "image/png")})
        if not r.ok:
            raise RuntimeError(f"watermark: HTTP {r.status_code} {r.text[:300]}")
        say("watermark set", {"path": o["path"]})
    elif op == "thumbnail":  # needs a phone-verified channel
        r = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set", headers={**c.h, "Content-Type": "image/jpeg"}, timeout=120,
                          params={"videoId": o["id"], "uploadType": "media"}, data=open(o["path"], "rb").read())
        if not r.ok:
            raise RuntimeError(f"thumbnail: HTTP {r.status_code} {r.text[:300]}")
        say("thumbnail set", {"id": o["id"]})
    elif op == "comment":  # a top-level comment on OUR OWN video (pinning is manual in Studio)
        r = c.api("POST", "commentThreads", {"part": "snippet"}, {"snippet": {"channelId": CID, "videoId": o["id"],
                  "topLevelComment": {"snippet": {"textOriginal": o["text"]}}}})
        say("comment posted", {"id": r.get("id")})
    elif op == "caption":
        r = requests.post("https://www.googleapis.com/upload/youtube/v3/captions", headers=c.h, timeout=120,
                          params={"part": "snippet", "uploadType": "multipart"},
                          files={"meta": (None, json.dumps({"snippet": {"videoId": o["id"], "language": o.get("language", "en"), "name": "English"}}), "application/json"),
                                 "media": (os.path.basename(o["path"]), open(o["path"], "rb"), "application/octet-stream")})
        if not r.ok:
            raise RuntimeError(f"caption: HTTP {r.status_code} {r.text[:300]}")
        say("caption added", {"id": o["id"]})
    elif op == "analytics":
        end = dt.date.today()
        start = end - dt.timedelta(days=int(o.get("days", 28)))
        r = c.api("GET", "reports", {"ids": "channel==MINE", "startDate": start.isoformat(), "endDate": end.isoformat(),
                                     "metrics": "views,estimatedMinutesWatched,averageViewDuration,subscribersGained,likes,shares",
                                     "dimensions": "video", "sort": "-views", "maxResults": 50},
                  base="https://youtubeanalytics.googleapis.com/v2")
        say("analytics", {"columns": [h["name"] for h in r.get("columnHeaders", [])], "rows": r.get("rows", [])})
    elif op == "channel_stats":  # read-only: lifetime totals + last N days for the channel, countries, age/gender
        st = c.api("GET", "channels", {"part": "snippet,statistics", "mine": "true"})["items"][0]
        end = dt.date.today(); start = end - dt.timedelta(days=int(o.get("days", 30)))
        A = lambda **kw: c.api("GET", "reports", {"ids": "channel==MINE", "startDate": start.isoformat(), "endDate": end.isoformat(), **kw},
                               base="https://youtubeanalytics.googleapis.com/v2").get("rows", [])
        res = {"title": st["snippet"]["title"], "handle": st["snippet"].get("customUrl"), "id": CID, "stats": st["statistics"],
               "period": [start.isoformat(), end.isoformat()]}
        for k, kw in {"totals": {"metrics": "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,subscribersLost,likes"},
                      "countries": {"metrics": "views", "dimensions": "country", "sort": "-views", "maxResults": 10},
                      "age_gender": {"metrics": "viewerPercentage", "dimensions": "ageGroup,gender"}}.items():
            try:
                res[k] = A(**kw)
            except Exception as e:
                res[k] = f"unavailable: {str(e)[:150]}"
        say("channel_stats", res)
    elif op == "scores":  # read-only: the two numbers that matter per video: who stayed past the first seconds, and % watched
        end = dt.date.today(); start = end - dt.timedelta(days=int(o.get("days", 90)))
        rep = lambda **kw: c.api("GET", "reports", {"ids": "channel==MINE", "startDate": start.isoformat(), "endDate": end.isoformat(), **kw},
                                 base="https://youtubeanalytics.googleapis.com/v2").get("rows", [])
        rows = rep(metrics="views,engagedViews,averageViewDuration,averageViewPercentage,subscribersGained,shares",
                   dimensions="video", sort="-views", maxResults=100)
        info = {v["id"]: v for v in videos([r[0] for r in rows])}
        res = []
        for r in rows:
            v = info.get(r[0])
            res.append([r[0], (v["snippet"]["title"][:60] if v else "?"), (v["snippet"]["publishedAt"][:10] if v else ""),
                        (v["contentDetails"]["duration"] if v else "")] + r[1:])
        say("scores", res)
        src = rep(metrics="views", dimensions="insightTrafficSourceType", sort="-views")
        day = rep(metrics="views,engagedViews,estimatedMinutesWatched,subscribersGained", dimensions="day", sort="day")
        say("sources and days", {"sources": src, "days": day})
        for vid in o.get("retention", []):  # share still watching at each 1% of the video
            try:
                say("keep " + vid, [round(x[1], 2) for x in rep(metrics="audienceWatchRatio", dimensions="elapsedVideoTimeRatio", filters=f"video=={vid}")][::4])
            except Exception as e:  # noqa: BLE001
                say("keep " + vid, str(e)[:120])
    elif op == "list_comments":
        r = c.api("GET", "commentThreads", {"part": "snippet,replies", "allThreadsRelatedToChannelId": CID, "maxResults": o.get("max", 50)})
        say("comments", [{"id": t["snippet"]["topLevelComment"]["id"], "video": t["snippet"]["videoId"],
                          "author": t["snippet"]["topLevelComment"]["snippet"]["authorDisplayName"],
                          "text": t["snippet"]["topLevelComment"]["snippet"]["textOriginal"][:300],
                          "replies": [f"{x['snippet']['authorDisplayName']}: {x['snippet']['textOriginal'][:120]}" for x in (t.get("replies") or {}).get("comments", [])]} for t in r.get("items", [])])
    elif op == "reply":
        c.api("POST", "comments", {"part": "snippet"}, {"snippet": {"parentId": o["comment_id"], "textOriginal": o["text"]}})
        say("replied", {"comment_id": o["comment_id"]})
    elif op == "hide_comment":
        c.api("POST", "comments/setModerationStatus", {"id": o["comment_id"], "moderationStatus": "heldForReview"})
        say("comment held", {"comment_id": o["comment_id"]})
    else:
        raise SystemExit(f"unknown op {op}")

failed = False
for o in json.loads(os.environ.get("OPS") or "[]"):
    try:
        run(o)
    except Exception as e:
        failed = True
        print(f"::error title={o.get('op')} failed::{type(e).__name__}: {str(e)[:900]}".replace("\n", " "))
        break

with open(os.environ.get("GITHUB_STEP_SUMMARY", "/dev/null"), "a") as f:
    f.write("\n\n".join(out))
sys.exit(1 if failed else 0)
