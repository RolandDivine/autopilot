"""Queue LinkedIn and X text posts. Usage: python studio/plan2027/queue_text.py posts.json
posts.json: [{"date":"2027-01-02","slot":"0730","platform":"linkedin"|"x","title":"...","topic":"...","text":"..."}]
LinkedIn slots 0730 1000 1300 1600 1900; X slots 0900 1200 1700 2100 (Lagos). Refuses anything the linter fails."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from autopilot.lint import lint_slot
from autopilot.queue import Slot
seen = {}
for f in (ROOT / "queue").glob("2026-12-3*/*.json"): seen[f.read_text()] = f
bad = 0
for p in json.load(open(sys.argv[1])):
    f = ROOT / "queue" / p["date"] / f"{p['slot']}.json"
    d = {"title": p["title"], "kind": p.get("topic", "text"), "approved": True, "x": {"enabled": False}, "linkedin": {"enabled": False}}
    if p["platform"] == "x": d["x"] = {"enabled": True, "posts": [{"text": p["text"]}]}
    else: d["linkedin"] = {"enabled": True, "text": p["text"]}
    chk = {**d, "x": {**d["x"], "enabled": bool(d["x"].get("posts"))}}  # X is queued off: it goes out from the signed-in account
    fails = [i for i in lint_slot(chk, Slot(p["date"], p["slot"], f)) if i[0] == "FAIL"]
    if "\u2014" in p["text"]: fails.append(("FAIL", p["platform"], "em-dash", ""))
    if fails: bad += 1; print("REFUSED", p["date"], p["slot"], fails); continue
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d, indent=1, ensure_ascii=False))
    print("ok", p["date"], p["slot"], p["platform"], p["title"])
sys.exit(1 if bad else 0)
