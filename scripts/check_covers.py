"""Read-only: compare each Instagram Reel's current cover with the cover we made (config/cover_map.json).
Prints one COVER line per Reel: match (yes/no), distance to its own cover, and the closest cover if different."""
import io, json, os, sys
import requests
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from autopilot.ig_client import InstagramClient  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def dhash(im, n=16):
    g = im.convert("L").resize((n + 1, n), Image.LANCZOS)
    p = list(g.getdata())
    return [p[r * (n + 1) + c] > p[r * (n + 1) + c + 1] for r in range(n) for c in range(n)]
def norm(im):  # compare the same 9:16 area whatever size Instagram serves
    w, h = im.size; t = 9 / 16
    if w / h > t:
        nw = int(h * t); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / t); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im
dist = lambda a, b: sum(x != y for x, y in zip(a, b))
M = json.load(open(os.path.join(ROOT, "config/cover_map.json")))
ours = {mid: dhash(norm(Image.open(os.path.join(ROOT, v["cover"])))) for mid, v in M.items()}
c = InstagramClient()
ok = 0
for mid, v in M.items():
    try:
        m = c._req("get", mid, params={"fields": "thumbnail_url"})
        im = norm(Image.open(io.BytesIO(requests.get(m["thumbnail_url"], timeout=60).content)))
        h = dhash(im); d = dist(h, ours[mid])
        best = min(ours, key=lambda k: dist(h, ours[k])); bd = dist(h, ours[best])
        match = d <= 60
        ok += match
        print("COVER", json.dumps({"id": mid, "date": v["date"], "match": match, "dist": d,
                                   "closest": None if best == mid else M[best]["cover"], "closest_dist": bd, "link": v["link"]}))
    except Exception as e:  # noqa: BLE001
        print("COVER", json.dumps({"id": mid, "date": v["date"], "error": str(e)[:120], "link": v["link"]}))
print(f"::notice title=covers::{ok} of {len(M)} Reels show the new cover")
