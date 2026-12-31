"""Klærus build log (Roland's build journey document, 30 Dec 2026). python studio/klaerus/klaerus.py posts.json
Slides 1080x1350 in the Klærus look. LinkedIn = PDF, Instagram = the same slides, X = short text + 2 slides.
Rules: real build date in every log, past tense, no web address, no names, no formula, fee, multiplier or limit, no promise of profit or dates."""
import sys, json, html, re, base64
from pathlib import Path
from PIL import Image, ImageFilter
D = Path(__file__).resolve().parent; ROOT = D.parents[1]; sys.path.insert(0, str(ROOT))
CSS = """@font-face{font-family:BG;src:url(fonts/bricolage-grotesque-latin-wght-normal.woff2);font-weight:200 800}@font-face{font-family:MO;src:url(fonts/ibm-plex-mono-latin-500-normal.woff2)}@font-face{font-family:SA;src:url(fonts/ibm-plex-sans-latin-400-normal.woff2);font-weight:400}@font-face{font-family:SA;src:url(fonts/ibm-plex-sans-latin-600-normal.woff2);font-weight:600}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;background:#280338;color:#FBF4FF;font-family:SA;overflow:hidden}.c{width:1080px;height:1350px;padding:70px 72px 58px;display:flex;flex-direction:column;background:radial-gradient(900px 700px at 100% 0,#45105c 0,#280338 70%)}
.h{display:flex;align-items:center;font:500 27px MO;color:#FF6FE0;letter-spacing:.04em}.h b{margin-left:auto;font:500 44px BG;color:#fff;letter-spacing:-.02em}.m{margin:auto 0;width:100%}.big{font:700 112px/1.02 BG;letter-spacing:-.035em;text-wrap:balance}.big i,.t i{font-style:normal;color:#FF6FE0}.s{font-size:42px;line-height:1.36;margin-top:38px;color:#E6D4EF;text-wrap:pretty}
.t{font:700 66px/1.08 BG;letter-spacing:-.03em;text-wrap:balance}.g{display:flex;flex-direction:column;gap:26px;margin-top:44px;align-items:center}.g img{width:100%;border-radius:18px;display:block}.g span{font:600 30px SA;align-self:flex-start;color:#F5C7EC;margin-bottom:-14px}.f{display:flex;align-items:center;gap:20px;font-size:29px;font-weight:600}.f img{width:78px;height:78px;border-radius:50%;object-fit:cover;object-position:50% 20%}.f span{display:block;font-weight:400;font-size:25px;color:#D9BFE6}.f b{margin-left:auto;font:500 26px MO;color:#D9BFE6}"""
R = lambda t: re.sub(r"\*(.+?)\*", r"<i>\1</i>", html.escape(t, quote=False)).replace("\n", "<br>")
def slide(s, lab, i, n):
    if "img" in s:
        g = "".join((f"<span>{R(c)}</span>" if c else "") + f"<img src='img/{x}'>" for x, c in s["img"]); b = f"<div class='m'><div class='t'>{R(s['t'])}</div><div class='g'>{g}</div>" + (f"<div class='s'>{R(s['s'])}</div>" if s.get("s") else "") + "</div>"
    else: b = f"<div class='m'><div class='big'>{R(s['t'])}</div>" + (f"<div class='s'>{R(s['s'])}</div>" if s.get("s") else "") + "</div>"
    return f"<!doctype html><meta charset=utf-8><style>{CSS}</style><div class='c'><div class='h'>{lab}<b>Klærus</b></div>{b}<div class='f'><img src='../../assets/brand/profile-picture.jpg'><div>Roland Divine<span>Building with a small team. Testnet, no real money.</span></div><b>{i}/{n}</b></div></div>"
def main(src):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(); pw = br.new_page(viewport={"width": 1080, "height": 1350})
        for q in json.load(open(src)):
            d = ROOT / "queue" / q["date"]; (d / "ig").mkdir(parents=True, exist_ok=True); (d / "media").mkdir(exist_ok=True); L = q["slides"]; F = []
            for i, s in enumerate(L, 1):
                h = D / "_s.html"; h.write_text(slide(s, q["label"], i, len(L))); pw.goto(f"file://{h}"); pw.wait_for_function("document.fonts.ready.then(()=>true)"); pw.wait_for_timeout(80)
                pw.evaluate("()=>{const f=document.querySelector('.f'),m=document.querySelector('.m'),e=document.querySelector('.big'),g=document.querySelector('.g');let k=100;const bad=()=>f.getBoundingClientRect().bottom>1300||m.getBoundingClientRect().top<135||(e&&e.scrollWidth>e.clientWidth+2);while(bad()&&k>50){k-=3;if(e)e.style.fontSize=112*k/100+'px';if(g)g.querySelectorAll('img').forEach(x=>x.style.width=k+'%')}}")
                y = d / "ig" / f"1300-{i}.jpg"; pw.screenshot(path=str(y), type="jpeg", quality=92); F.append(y)
            pdf = d / "media" / "klaerus.pdf"; im = [Image.open(x).convert("RGB") for x in F]; im[0].save(pdf, save_all=True, append_images=im[1:], quality=92)
            T = re.sub(r"\*", "", L[0]["t"]).replace("\n", " ")
            cap = q["ig"] + "\n\nIt runs on testnet, with no real money. Follow @defi_ring_master to watch it being built, and share this with someone who builds.\n\n#buildinpublic #startup #fintech #crypto #productdesign"
            json.dump({"title": q["title"], "kind": "klaerus", "approved": True, "x": {"enabled": False}, "linkedin": {"enabled": True, "text": q["li"], "media": "media/klaerus.pdf", "media_title": T}, "instagram": {"enabled": True, "caption": cap, "media": [f"ig/{x.name}" for x in F], "alt": [f"{q['title']}, slide {i}" for i in range(1, len(F) + 1)]}}, open(d / "1300.json", "w"), indent=1, ensure_ascii=False)
            if q.get("x"):
                assert len(q["x"]) <= 280, (q["date"], len(q["x"])); k = q.get("xi", [1, 2])
                json.dump({"title": q["title"], "kind": "klaerus", "approved": True, "x": {"enabled": True, "posts": [{"text": q["x"], "media": [f"ig/1300-{a}.jpg" for a in k]}]}, "linkedin": {"enabled": False}}, open(d / "1930.json", "w"), indent=1, ensure_ascii=False)
            print(q["date"], q["title"], len(F))
        br.close()
    (D / "_s.html").unlink(missing_ok=True)
if __name__ == "__main__": main(sys.argv[1])
