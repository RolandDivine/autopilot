"""Private YouTube jobs (Actions -> youtube-admin with "job"). Nothing readable is printed: the repo is public
and these are unreleased episodes. Video and thumbnail bytes never pass through GitHub; the job only opens an
upload address, which goes back encrypted.

Ops: start_upload, start_thumbnail, videos, channel, playlist, update_video, comment, update_channel, analytics (read-only), trending (read-only).
"""
import os
import sys

import requests
from cryptography.fernet import Fernet

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from autopilot import private_jobs, yt_client  # noqa: E402
import json  # noqa: E402

UP = "https://www.googleapis.com/upload/youtube/v3/"


def start(c, path, params, body, mime, size):
    r = requests.post(UP + path, timeout=60, params={"uploadType": "resumable", **params}, json=body,
                      headers={**c.h, "X-Upload-Content-Type": mime, "X-Upload-Content-Length": str(size)})
    if not r.ok:
        raise yt_client.YouTubeError(f"{path}: HTTP {r.status_code} {r.text[:400]}")
    return {"session": r.headers["Location"]}


def run(c, o):
    op = o["op"]
    if op == "start_upload":
        st = {"privacyStatus": o.get("privacy", "private"), "selfDeclaredMadeForKids": False,
              "containsSyntheticMedia": bool(o.get("altered", False))}
        if o.get("publish_at"):
            st.update(privacyStatus="private", publishAt=o["publish_at"])
        sn = {"title": o["title"], "description": o["description"], "tags": o.get("tags", []), "categoryId": o.get("category", "1"),
              "defaultLanguage": "en", "defaultAudioLanguage": "en"}
        return start(c, "videos", {"part": "snippet,status"}, {"snippet": sn, "status": st}, "video/mp4", o["size"])
    if op == "start_thumbnail":
        return start(c, "thumbnails/set", {"videoId": o["id"]}, None, o.get("mime", "image/png"), o["size"])
    if op == "videos":
        ch = c.api("GET", "channels", {"part": "contentDetails", "mine": "true"})["items"][0]
        up, ids, tok = ch["contentDetails"]["relatedPlaylists"]["uploads"], [], None
        for _ in range(20):  # every page, not just the newest 50
            r = c.api("GET", "playlistItems", {"part": "contentDetails", "maxResults": 50, "playlistId": up, **({"pageToken": tok} if tok else {})})
            ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
            tok = r.get("nextPageToken")
            if not tok:
                break
        out = []
        for i in range(0, len(ids), 50):
            out += c.api("GET", "videos", {"part": "snippet,status,statistics,contentDetails,processingDetails", "id": ",".join(ids[i:i + 50])})["items"]
        return out
    if op == "channel":
        return c.api("GET", "channels", {"part": "id,snippet,statistics,brandingSettings,status", "mine": "true"})["items"][0]
    if op == "playlist":  # makes the playlist if it isn't there, then adds the videos in order
        ps = c.api("GET", "playlists", {"part": "snippet", "mine": "true", "maxResults": 50}).get("items", [])
        p = next((x for x in ps if x["snippet"]["title"] == o["title"]), None) or c.api(
            "POST", "playlists", {"part": "snippet,status"},
            {"snippet": {"title": o["title"], "description": o.get("description", "")}, "status": {"privacyStatus": o.get("privacy", "public")}})
        have = [i["contentDetails"]["videoId"] for i in c.api("GET", "playlistItems", {
            "part": "contentDetails", "playlistId": p["id"], "maxResults": 50}).get("items", [])] if ps else []
        for v in o.get("ids", []):
            if v not in have:
                c.api("POST", "playlistItems", {"part": "snippet"}, {"snippet": {
                    "playlistId": p["id"], "resourceId": {"kind": "youtube#video", "videoId": v}}})
        if ps and o.get("privacy"):
            c.api("PUT", "playlists", {"part": "snippet,status"}, {"id": p["id"], "status": {"privacyStatus": o["privacy"]},
                  "snippet": {"title": o["title"], "description": o.get("description", p["snippet"].get("description", ""))}})
        return {"id": p["id"]}
    if op == "update_video":  # title / description / tags, and privacy or publish_at (goes public by itself then)
        v = c.api("GET", "videos", {"part": "snippet,status", "id": o["id"]})["items"][0]
        sn = {k: v["snippet"][k] for k in ("title", "description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage") if k in v["snippet"]}
        sn.update({k: o[k] for k in ("title", "description", "tags") if k in o})
        body, parts = {"id": o["id"], "snippet": sn}, "snippet"
        if o.get("publish_at") or o.get("privacy"):
            st = {k: v["status"][k] for k in ("license", "embeddable", "publicStatsViewable", "selfDeclaredMadeForKids", "containsSyntheticMedia") if k in v["status"]}
            st["privacyStatus"] = "private" if o.get("publish_at") else o["privacy"]
            if o.get("publish_at"):
                st["publishAt"] = o["publish_at"]
            body["status"], parts = st, "snippet,status"
        r = c.api("PUT", "videos", {"part": parts}, body)
        return {"id": r["id"], "status": r.get("status")}
    if op == "comment":
        return c.api("POST", "commentThreads", {"part": "snippet"}, {"snippet": {"channelId": yt_client.CHANNEL_ID, "videoId": o["id"],
                     "topLevelComment": {"snippet": {"textOriginal": o["text"]}}}}).get("id")
    if op == "update_channel":
        ch = c.api("GET", "channels", {"part": "brandingSettings", "mine": "true"})["items"][0]
        bc = {**ch["brandingSettings"].get("channel", {}), **{k: o[k] for k in ("description", "keywords", "country") if k in o}}
        return c.api("PUT", "channels", {"part": "brandingSettings"}, {"id": ch["id"], "brandingSettings": {"channel": bc}})
    if op == "instagram":  # read-only: every post with its insights, plus account totals
        from autopilot.ig_client import InstagramClient
        g, media, after, res = InstagramClient(), [], None, {}
        for _ in range(6):
            d = g._req("get", f"{g.user_id}/media", params={"fields": "id,timestamp,media_type,media_product_type,permalink,caption,like_count,comments_count", "limit": 100, **({"after": after} if after else {})})
            media += d.get("data", [])
            after = ((d.get("paging") or {}).get("cursors") or {}).get("after")
            if not after or not d.get("data"):
                break
        notes = {}
        for m in media[:o.get("max", 150)]:
            reel = m.get("media_product_type") == "REELS"
            m["caption"], m["ins"] = (m.get("caption") or "")[:220], {}
            for grp in ["views,reach,saved,shares,total_interactions"] + (["ig_reels_avg_watch_time,ig_reels_video_view_total_time", "reels_skip_rate"] if reel else ["follows,profile_visits"]):
                try:
                    m["ins"].update({i["name"]: i["values"][0]["value"] for i in g._req("get", f"{m['id']}/insights", params={"metric": grp}).get("data", [])})
                except Exception as e:
                    notes.setdefault(grp, str(e)[:200])
        res["media"], res["notes"] = media, notes
        for name, q in o.get("account", {}).items():
            try:
                res[name] = g._req("get", f"{g.user_id}/insights", params=q).get("data")
            except Exception as e:
                res[name] = str(e)[:200]
        res["profile"] = g._req("get", "me", params={"fields": "username,followers_count,follows_count,media_count"})
        return res
    if op == "analytics":  # read-only watch-time reports for this channel; each query fails on its own
        res = {}
        for name, q in o["queries"].items():
            try:
                r = c.api("GET", "reports", {"ids": "channel==MINE", **q}, base="https://youtubeanalytics.googleapis.com/v2")
                res[name] = {"cols": [h["name"] for h in r.get("columnHeaders", [])], "rows": r.get("rows", [])}
            except Exception as e:
                res[name] = {"error": str(e)[:300]}
        return res
    if op == "trending":  # read-only public lookup: videos published since o["after"], most viewed first
        found, notes = {}, []
        for reg in o.get("regions", []):
            for cat in o.get("categories", [""]):
                tok = ""
                for _ in range(o.get("pages", 4)):
                    try:
                        r = c.api("GET", "videos", {"part": "snippet,statistics,contentDetails", "chart": "mostPopular", "maxResults": 50,
                                                    "regionCode": reg, **({"videoCategoryId": cat} if cat else {}), **({"pageToken": tok} if tok else {})})
                    except Exception as e:
                        notes.append(f"{reg}/{cat}: {str(e)[:120]}")
                        break
                    for v in r.get("items", []):
                        found.setdefault(v["id"], v).setdefault("_via", []).append(f"chart {reg} {cat}".strip())
                    tok = r.get("nextPageToken", "")
                    if not tok:
                        break
        ids = {}
        for q in o.get("queries", []):
            try:
                r = c.api("GET", "search", {"part": "id", "type": "video", "order": "viewCount", "maxResults": 50,
                                            "publishedAfter": o["after"], **q})
                for i in r.get("items", []):
                    ids.setdefault(i["id"]["videoId"], []).append("search " + q.get("q", "") + " " + q.get("regionCode", ""))
            except Exception as e:
                notes.append(f"{q}: {str(e)[:200]}")
        want = list(ids) + [i for i in o.get("ids", []) if i not in ids]
        for i in range(0, len(want), 50):
            for v in c.api("GET", "videos", {"part": "snippet,statistics,contentDetails", "id": ",".join(want[i:i + 50])}).get("items", []):
                found.setdefault(v["id"], v).setdefault("_via", []).extend(ids.get(v["id"], ["asked"]))
        out = []
        for v in found.values():
            sn, st = v["snippet"], v.get("statistics", {})
            if sn["publishedAt"] < o["after"] and v["id"] not in o.get("ids", []):
                continue
            out.append({"id": v["id"], "title": sn["title"], "channel": sn["channelTitle"], "channelId": sn["channelId"], "at": sn["publishedAt"],
                        "views": int(st.get("viewCount", 0)), "likes": int(st.get("likeCount", 0)), "comments": int(st.get("commentCount", 0)),
                        "dur": v["contentDetails"].get("duration", ""), "cat": sn.get("categoryId"), "live": sn.get("liveBroadcastContent"),
                        "lang": sn.get("defaultAudioLanguage", ""), "tags": sn.get("tags", [])[:12], "desc": sn.get("description", "")[:300], "via": v["_via"][:4]})
        out.sort(key=lambda x: -x["views"])
        out = out[:o.get("top", 150)]
        chs = list({v["channelId"] for v in out})
        subs = {}
        for i in range(0, len(chs), 50):
            for x in c.api("GET", "channels", {"part": "statistics", "id": ",".join(chs[i:i + 50])}).get("items", []):
                subs[x["id"]] = {"subs": int(x["statistics"].get("subscriberCount", 0)), "chViews": int(x["statistics"].get("viewCount", 0)),
                                 "chVideos": int(x["statistics"].get("videoCount", 0))}
        for v in out:
            v.update(subs.get(v["channelId"], {}))
        return {"seen": len(found), "notes": notes, "videos": out}
    raise ValueError("unknown op")


def main():
    d = yt_client._fernet().decrypt((yt_client.ROOT / "secrets" / "youtube-divi.enc").read_bytes())  # one job key for both channels
    ops, k = private_jobs.open_job(json.loads(d)["job_key"], os.environ["JOB"])
    c = yt_client.YouTubeClient()
    out = []
    for o in ops:
        try:
            out.append({"ok": run(c, o)})
        except Exception as e:  # details only in the encrypted reply
            out.append({"error": f"{type(e).__name__}: {str(e)[:900]}"})
            break
    txt = Fernet(k).encrypt(json.dumps(out).encode()).decode()
    print("REPLY-START")
    for i in range(0, len(txt), 2000):
        print("R:" + txt[i:i + 2000])
    print("REPLY-END")
    # YouTube's daily upload limit and the thumbnail lock (phone not verified) are normal waits:
    # the encrypted reply reports them, so they don't fail the run and email the owner. Anything else still fails.
    waits = ("uploadLimitExceeded", "thumbnails/set", "playlistNotFound")
    real = [x for x in out if "error" in x and not any(w in x["error"] for w in waits)]
    sys.exit(1 if real else 0)


if __name__ == "__main__":
    main()
