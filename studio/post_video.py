"""python studio/post_video.py <json under repo> <key> [nostory] [ytonly]: Reel + LinkedIn + IG story (auto-split under 60 s) + YouTube Short, prints links."""
import json, os, re, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = "repos/RolandDivine/autopilot"
def sh(*a): return subprocess.run(a, check=True, capture_output=True, text=True, cwd=ROOT).stdout
sh("git", "pull", "-q")
f, key = sys.argv[1], sys.argv[2]
d = json.load(open(os.path.join(ROOT, f)))[key]
if d.get("approved") is not True: sys.exit(f"{key}: not approved by Roland (set \"approved\": true only after he OKs the exact video and caption)")
if not d.get("cover") or not os.path.exists(os.path.join(ROOT, d["cover"])): sys.exit(f"{key}: no cover. Make one with studio/explainer_cover.py (Roland, 27 Dec 2026: every video needs a branded cover)")
def now(): return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 5))
def run(wf, fields):
    t = now()
    sh("gh", "api", "-X", "POST", f"{R}/actions/workflows/{wf}/dispatches", "-f", "ref=main", *sum([["-f", f"inputs[{k}]={v}"] for k, v in fields.items()], []))
    for _ in range(120):
        time.sleep(10)
        r = json.loads(sh("gh", "api", f"{R}/actions/workflows/{wf}/runs?per_page=3"))["workflow_runs"]
        r = [x for x in r if x["created_at"] >= t]
        if r and r[-1]["status"] == "completed":
            r = r[-1]; break
    else:
        return wf, "timed out", ""
    jobs = json.loads(sh("gh", "api", f"{R}/actions/runs/{r['id']}/jobs"))["jobs"]
    notes = []
    for j in jobs:
        for a in json.loads(sh("gh", "api", f"{R}/check-runs/{j['id']}/annotations")):
            notes.append(f"{a['title']}: {a['message']}")
    return wf, r["conclusion"], " | ".join(notes) or r["html_url"]
def yt():
    if not d.get("youtube"):  # Roland, 16 Oct: YouTube is crypto-only
        return ("youtube", "skipped (not crypto)", "")
    desc = re.sub(r"\n?📤.*\n?📌.*\n", "\n", d.get("yt_desc") or d["reel_caption"]).strip() + "\n\nFollow for more: Instagram @defi_ring_master · LinkedIn Roland Divine"
    tags = ",".join(re.findall(r"#(\w+)", d["reel_caption"])) or "ai,crypto"
    res = run("youtube-publish.yml", {"paths": d["video"], "title": (d["title"][:90] + " #Shorts"), "description": desc, "tags": tags, "privacy": "public"})
    m = re.search(r"youtube\.com/shorts/([\w-]+)", res[2])
    if m: print(run("youtube-admin.yml", {"ops": json.dumps([{"op": "thumbnail", "id": m.group(1), "path": d["cover"]}])}))
    if m and d.get("playlist"):
        run("youtube-admin.yml", {"ops": json.dumps([{"op": "add_to_playlist", "playlist": d["playlist"], "video_ids": [m.group(1)]}])})
    return res
if "ytonly" in sys.argv:
    print(yt()); sys.exit()
if d.get("instagram_reel", True):  # 1 Reel a day on Instagram (21 Oct review): the second video goes to Stories + LinkedIn only
    print(run("instagram-publish.yml", {"kind": "reel", "paths": d["video"], "caption": d["reel_caption"], "extras": json.dumps({"cover": d["cover"]})}))
if d.get("linkedin", False):  # LinkedIn = 1 post a day, Mon-Fri, from the day slots (21 Oct 2026); videos opt in
    print(run("linkedin-publish.yml", {"media": d["video"], "text": d["li_text"], "title": d["title"]}))
if d.get("x_text"):  # Roland, 30 Dec 2026: every daily video also goes to X, with its own statement
    print(run("x-admin.yml", {"ops": json.dumps([{"op": "video", "path": d["video"], "text": d["x_text"], "key": key}])}))
def story_parts(video):
    """Instagram story videos must be 60 s or less (Roland, 20 Oct 2026: split, don't skip).
    Longer videos are cut at the quietest pause nearest each 55 s mark and committed to assets/reels/stories/."""
    root = ROOT
    if not os.path.exists(os.path.join(ROOT, video)):  # videos.yml checks out without the big folders
        sh("git", "sparse-checkout", "add", "/" + video)
    dur = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video))
    if dur <= 59.5:
        return [video]
    err = subprocess.run(["ffmpeg", "-i", video, "-af", "silencedetect=noise=-35dB:d=0.25", "-f", "null", "-"],
                         cwd=root, capture_output=True, text=True).stderr
    pauses = [(float(a) + float(b)) / 2 for a, b in zip(re.findall(r"silence_start: ([\d.]+)", err),
                                                         re.findall(r"silence_end: ([\d.]+)", err))]
    n = int(dur // 55) + 1
    cuts, start = [], 0.0
    for _ in range(n - 1):
        target = start + (dur - start) / (n - len(cuts))
        ok = [t for t in pauses if start + 15 < t < start + 59 and dur - t > 3]
        cut = min(ok, key=lambda t: abs(t - target)) if ok else min(start + 58, (start + dur) / 2)
        cuts.append(cut)
        start = cut
    bounds = [0.0] + cuts + [dur]
    stem = video.rsplit("/", 1)[-1][:-4]
    out = []
    for i, (a, b) in enumerate(zip(bounds, bounds[1:])):
        f = f"assets/reels/stories/{stem}-{chr(97 + i)}.mp4"
        sh("mkdir", "-p", "assets/reels/stories")
        sh("ffmpeg", "-loglevel", "error", "-y", "-ss", f"{a:.2f}", "-i", video, "-t", f"{b - a:.2f}", "-c:v", "libx264", "-crf", "21",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", f)
        out.append(f)
    sh("git", "add", *out)
    subprocess.run(["git", "commit", "-qm", f"story cuts: {stem}"], cwd=root)
    sh("git", "pull", "-q", "--rebase")
    sh("git", "push", "-q")
    return out
if d.get("facebook"):  # Roland, 5 Nov 2026: trend Reels also go to the Facebook Page
    print(run("facebook-admin.yml", {"ops": json.dumps([{"op": "video", "path": d["video"], "title": d["title"][:90],
        "description": re.sub(r"\n?🔔.*", "", d.get("fb_text") or d["reel_caption"]).strip()}])}))
if "nostory" not in sys.argv:  # stories are on by default (Roland, 20 Oct 2026)
    print(run("instagram-publish.yml", {"kind": "stories", "paths": " ".join(story_parts(d["video"]))}))
print(yt())
