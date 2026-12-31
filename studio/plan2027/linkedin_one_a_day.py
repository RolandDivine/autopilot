"""LinkedIn, one post a day at 1300 Lagos (Roland, 31 Dec 2026). Turns every other LinkedIn post off (their Instagram carousels stay) and writes POSTS into the 1300 slot.
Usage: python studio/plan2027/linkedin_one_a_day.py   Safe to run again. visual: {"photo": name in assets/photos/roland} or {"card": card for studio/cards.py}."""
import json, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT))
from studio.cards import render
from autopilot.lint import lint_slot
from autopilot.queue import Slot
POSTS = json.load(open(ROOT / "studio/plan2027/linkedin-daily.json"))
bad = 0
for f in sorted((ROOT / "queue").glob("202[67]-*/[0-9]*.json")):
    d, s = f.parent.name, f.stem
    if (d, s) < ("2026-12-31", "1300") or (s == "1300" and d > "2026-12-31"): continue
    q = json.loads(f.read_text())
    if (q.get("linkedin") or {}).get("enabled"):
        q["linkedin"]["enabled"] = False; f.write_text(json.dumps(q, indent=1, ensure_ascii=False))
for d, p in POSTS.items():
    f = ROOT / "queue" / d / "1300.json"; q = json.loads(f.read_text()); m = f.parent / "media"; m.mkdir(exist_ok=True)
    if "photo" in p: shutil.copy(ROOT / "assets/photos/roland" / (p["photo"] + ".jpg"), m / "li-day.jpg"); media = "media/li-day.jpg"
    else: render([p["card"]], m, "li-day"); media = "media/li-day.png"
    q["linkedin"] = {"enabled": True, "text": "\n\n".join(p["lines"]), "media": media}
    f.write_text(json.dumps(q, indent=1, ensure_ascii=False))
    issues = [i for i in lint_slot(q, Slot(d, "1300", f)) if i[1] == "linkedin"]
    if "\u2014" in q["linkedin"]["text"]: issues.append("em-dash")
    print(d, len(q["linkedin"]["text"]), media, issues or "ok"); bad += bool(issues)
sys.exit(bool(bad))
