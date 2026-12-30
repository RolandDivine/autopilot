"""Turn every queued LinkedIn post into an Instagram carousel (Roland, 30 Dec 2026: "every single carousel ... also going to move it to Instagram").
Usage: python studio/igcards.py 2027-01-08 2027-01-30   (skips slots that already have an instagram block unless --force)
Slide 1 = the LinkedIn card (or a new cover), then the words of the post on 2-5 slides, then an end card. PDFs become the slides themselves."""
import sys, re, json, html, subprocess, datetime as dt
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio import cards as K
ROOT = Path(__file__).resolve().parents[1]
TAGS = {"gen12": "#gen12 #selfgrowth #builders #mindset #purpose", "discipline": "#discipline #habits #consistency #productivity #selfimprovement", "money basics": "#moneytips #personalfinance #investing #financialliteracy #wealthbuilding",
 "building builders": "#entrepreneurship #startup #sidehustle #buildinpublic #founder", "business": "#businessstory #entrepreneur #leadership #smallbusiness #startup", "coaching": "#businesstips #coaching #entrepreneur #leadership #growth",
 "AI for work": "#aitools #ai #productivity #futureofwork #chatgpt", "teaching AI video": "#aivideo #animation #contentcreator #storytelling #ai", "invitation": "#speaker #ai #leadership #events #consulting", "klaerus": "#buildinpublic #startup #fintech #crypto #productdesign"}
CSS2 = "<style>.tx{margin:auto 0;display:flex;flex-direction:column;gap:.62em;line-height:1.34;font-weight:520;letter-spacing:-.012em;text-wrap:pretty}.tx p{margin:0}</style>"
def paras(t): return [p.strip() for p in t.split("\n\n") if p.strip()]
def height(ps, s): return sum(sum(-(-max(1, len(l)) // int(924 / (s * .49))) for l in p.split("\n")) * s * 1.34 for p in ps) + (len(ps) - 1) * s * .62
def split(ps, s=52, cap=960):
    out = [[]]
    for p in ps:
        if out[-1] and height(out[-1] + [p], s) > cap: out.append([])
        out[-1].append(p)
    if len(out) > 1 and height(out[-1], s) < 220 and len(out[-2]) > 1: out[-1].insert(0, out[-2].pop())
    return out
def tone_of(png):
    r, g, b = Image.open(png).convert("RGB").getpixel((20, 20)); return "p" if r > 200 else "g" if g > 60 else ""
def text_html(ps, tone, i, of):
    body = "".join("<p>" + html.escape(p, quote=False).replace("\n", "<br>") + "</p>" for p in ps)
    h = K.page({"kind": "say", "text": "x", "tone": tone}, i, of); a = h.index("<div class='big'"); b = h.index("<div class='f'>")
    return CSS2 + h[:a] + f"<div class='tx' style='font-size:52px'>{body}</div>" + h[b:]
def build(day, slot, pw):
    f = ROOT / "queue" / day / f"{slot}.json"; j = json.loads(f.read_text()); L = j["linkedin"]; t = L["text"]; out = f.parent / "ig"; out.mkdir(exist_ok=True); m = L.get("media"); files = []
    P = paras(t); tail = P[-1] if re.search(r"\b(Follow|Share|Send) ", P[-1]) else ""; body = P[:-1] if tail and not re.search(r"@gmail", tail) else P[:]
    q = next((p for p in reversed(P) if "?" in p and len(p) < 120 and "\n" not in p), None)
    if not q and tail: q = next((x.strip() for x in re.split(r"(?<=[.?!])\s", tail) if x.strip().endswith("?")), None)
    sh = re.search(r"(?:and |And )?(?:[Ss]hare|[Ss]end|[Pp]ass) this (?:with|to) [^.?!]+", tail or ""); sh = re.sub(r"^(and|And) ", "", sh.group(0)) if sh else "Share this with someone who needs it"; sh = sh[0].upper() + sh[1:]
    hook = P[0]
    if m and m.endswith(".pdf"):
        tmp = out / f"_{slot}"; subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=90", "-scale-to-x", "1080", "-scale-to-y", "1350", str(f.parent / m), str(tmp)], check=True)
        for i, x in enumerate(sorted(out.glob(f"_{slot}-*.jpg")), 1): y = out / f"{slot}-{i}.jpg"; x.rename(y); files.append(y)
        files = files[:10]
    else:
        pages = []; tone = tone_of(f.parent / m) if m else ["", "g", "p"][(int(day[-2:]) + int(slot[:2])) % 3]
        cover = None if m else (hook if len(hook) <= 95 and "\n" not in hook else j["title"])
        if not m and cover == hook and len(body) > 3: body = body[1:]
        if q and q in body and body.index(q) >= len(body) - 2: body.remove(q)
        S = split(body); n = len(S) + 2
        if m: files.append(out / f"{slot}-1.jpg"); Image.open(f.parent / m).convert("RGB").save(files[0], quality=90)
        else: pages.append((1, K.page({"kind": "cover", "text": cover, "tone": tone}, 1, n)))
        for i, ps in enumerate(S, 2): pages.append((i, text_html(ps, tone, i, n)))
        pages.append((n, K.page({"kind": "end", "text": q or "Which line do you *need* today?", "small": f"Follow @defi_ring_master. {sh}.", "tone": "" if tone == "g" else "g"}, n, n)))
        for i, h in pages:
            g = out / "_c.html"; g.write_text(h); pw.goto(f"file://{g.resolve()}"); pw.wait_for_timeout(60)
            pw.evaluate("""()=>{const e=document.querySelector('.tx')||document.querySelector('.big');if(!e)return;let s=parseFloat(getComputedStyle(e).fontSize);const f=document.querySelector('.f');while((f.getBoundingClientRect().bottom>1282||e.getBoundingClientRect().top<70||e.scrollWidth>e.clientWidth+2)&&s>34){s-=2;e.style.fontSize=s+'px'}}""")
            y = out / f"{slot}-{i}.jpg"; pw.screenshot(path=str(y), type="jpeg", quality=90); files.append(y)
        (out / "_c.html").unlink(missing_ok=True); files.sort(key=lambda p: int(p.stem.split("-")[1]))
    cap = hook if len(hook) < 220 else hook[:200].rsplit(" ", 1)[0] + "..."
    if len(P) > 1 and len(cap) < 90 and len(P[1]) < 260 and P[1] != q: cap += "\n\n" + P[1]
    kind = j.get("kind", ""); extra = "\n\nEducation, not financial advice." if kind == "money basics" else ""
    if q and q not in cap: cap += "\n\n" + q
    cap += f"\n\nLike it, save it and follow @defi_ring_master. {sh}.{extra}\n\n{TAGS.get(kind, TAGS['gen12'])}"
    j["instagram"] = {"enabled": True, "caption": cap, "media": [f"ig/{x.name}" for x in files], "alt": [f"{j['title']}, slide {i}" for i in range(1, len(files) + 1)]}
    f.write_text(json.dumps(j, indent=1, ensure_ascii=False)); return len(files)
if __name__ == "__main__":
    a, b = sys.argv[1:3]; force = "--force" in sys.argv; d = dt.date.fromisoformat(a); from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(); pw = br.new_page(viewport={"width": 1080, "height": 1350})
        while d <= dt.date.fromisoformat(b):
            for f in sorted((ROOT / "queue" / str(d)).glob("[0-9]*.json")):
                j = json.loads(f.read_text())
                if not j.get("linkedin", {}).get("enabled") or (j.get("instagram", {}).get("enabled") and not force): continue
                if (j["linkedin"].get("media") or "").endswith(".mp4"): print("skip video", f); continue
                print(d, f.stem, build(str(d), f.stem, pw), flush=True)
            d += dt.timedelta(1)
        br.close()
