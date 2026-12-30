"""Hook cards and carousels, 1080x1350, for LinkedIn and X. Usage: from studio.cards import render; render(list_of_cards, outdir, name)
card kinds: say(text, small), versus(left, right, small), number(big, small), cover(text, small), step(n, of, title, body), end(text, small).
*word* in text is drawn in green."""
import html, re, asyncio, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CSS = """*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;font-family:'Inter Display','Inter',sans-serif;color:#F6F4EC;overflow:hidden}
.c{width:1080px;height:1350px;padding:84px 78px 70px;display:flex;flex-direction:column;background:#06120C;position:relative}
.c.g{background:#0B4A2C}.c.p{background:#F3EFE3;color:#0A1A12}.c.p .hl{color:#0B7A3E}.c.g .hl{color:#F2C14E}.hl{color:#35E37A}
.big{font-weight:800;letter-spacing:-.03em;line-height:1.03;margin:auto 0;text-wrap:balance}.sm{font-size:42px;line-height:1.34;font-weight:500;opacity:.86;margin-top:44px;text-wrap:pretty}
.f{display:flex;align-items:center;gap:22px;font-size:31px;font-weight:600}.f img{width:84px;height:84px;border-radius:50%;object-fit:cover;object-position:50% 20%}.f span{opacity:.7;font-weight:500;display:block;font-size:27px}
.f b{margin-left:auto;font-size:30px;opacity:.8}.n{font-size:330px;font-weight:800;letter-spacing:-.06em;line-height:.9}.t{font-size:88px;font-weight:800;letter-spacing:-.03em;line-height:1.04;margin-top:40px;text-wrap:balance}
.v{margin:auto 0;display:grid;gap:30px}.v div{padding:54px 50px;border-radius:26px;font-size:66px;font-weight:750;letter-spacing:-.02em;line-height:1.1}.v .a{background:#1B2620;color:#A9B4AD}.v .b{background:#35E37A;color:#04140B}"""
def rich(t): return re.sub(r"\*(.+?)\*", r"<span class='hl'>\1</span>", html.escape(t, quote=False)).replace("\n", "<br>")
def size(t):
    n = len(t.replace("*", "")); w = max(len(x) for x in t.replace("*", "").split())
    if w > 10: return min(130, 142 if n < 55 else 118 if n < 85 else 98 if n < 120 else 82)
    return 168 if n < 34 else 142 if n < 55 else 118 if n < 85 else 98 if n < 120 else 82
def page(c, i, of):
    k, tone = c["kind"], c.get("tone", "")
    if k in ("say", "cover", "end"): b = f"<div class='big' style='font-size:{size(c['text'])}px'>{rich(c['text'])}" + (f"<div class='sm' style='letter-spacing:0'>{rich(c['small'])}</div>" if c.get("small") else "") + "</div>"
    elif k == "number": b = f"<div style='margin:auto 0'><div class='n hl' style='font-size:{min(330, int(1500/len(c['big'])))}px'>{rich(c['big'])}</div><div class='t' style='font-size:76px'>{rich(c['small'])}</div></div>"
    elif k == "versus": b = f"<div class='v'><div class='a'>{rich(c['left'])}</div><div class='b'>{rich(c['right'])}</div>" + (f"<div class='sm' style='padding:10px 0;font-size:44px;font-weight:500;letter-spacing:0'>{rich(c['small'])}</div>" if c.get("small") else "") + "</div>"
    elif k == "step": b = f"<div style='margin:auto 0'><div class='n hl' style='font-size:230px'>{c['n']}</div><div class='t'>{rich(c['title'])}</div><div class='sm' style='font-size:46px'>{rich(c['body'])}</div></div>"
    pos = (f"{i} / {of}" + ("  \u2192" if i < of else "")) if of > 1 else ""
    return f"<meta charset=utf-8><style>{CSS}</style><div class='c {tone}'>{b}<div class='f'><img src='file://{ROOT}/assets/brand/profile-picture.jpg'><div>Roland Divine<span>Invest. Build. Become.</span></div><b>{pos}</b></div></div>"
def render(cards, outdir, name, pdf=False):
    from playwright.sync_api import sync_playwright
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True); files = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for i, c in enumerate(cards, 1):
            h = out / "_c.html"; h.write_text(page(c, i, len(cards))); pg.goto(f"file://{h.resolve()}"); pg.wait_for_timeout(120)
            over = pg.evaluate("()=>{const c=document.querySelector('.c'),f=document.querySelector('.f').getBoundingClientRect();return c.scrollWidth>1080||f.bottom>1350||[...document.querySelectorAll('.big,.t,.n,.v div')].some(e=>e.scrollWidth>e.clientWidth+2)}")
            if over: print("OVERFLOW", name, i)
            f = out / (f"{name}-{i}.png" if len(cards) > 1 else f"{name}.png"); pg.screenshot(path=str(f)); files.append(f)
        b.close()
    (out / "_c.html").unlink()
    if pdf:
        from PIL import Image
        im = [Image.open(f).convert("RGB") for f in files]; im[0].save(out / f"{name}.pdf", save_all=True, append_images=im[1:], quality=92)
    return files
