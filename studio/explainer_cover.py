"""Cover for every video, in Roland's 19 Dec 2026 cover branding (same look as assets/covers).
python studio/explainer_cover.py <picture.jpg> <out.jpg> "<LABEL>" "LINE 1" "*LIME LINE*" "LINE 3"
Use a clean frame (no captions). Max 3 short lines; the line in *stars* is lime."""
import base64, os, sys
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
def cover(img, out, kick, lines, pos="center 45%"):
    im = "data:image/jpeg;base64," + b64(img); F = os.path.join(R, "assets", "fonts")
    s = min(148, int(1850 / max(8, max(len(l.strip("*")) for l in lines))))
    css = f"""@font-face{{font-family:A;src:url(data:font/woff2;base64,{b64(F+'/anton-400.woff2')})}}@font-face{{font-family:I;font-weight:800;src:url(data:font/woff2;base64,{b64(F+'/inter-800.woff2')})}}
body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#0B1426}}
.bg{{position:absolute;inset:-60px;background:url('{im}') center/cover;filter:blur(26px) brightness(.45) saturate(1.2)}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,14,30,.92) 0%,rgba(8,14,30,.55) 40%,rgba(8,14,30,.35) 70%,rgba(8,14,30,.9) 100%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:60px 60px}}
.top{{position:absolute;top:270px;left:70px;right:70px;display:flex;justify-content:space-between;align-items:center}}
.brand{{font:800 30px I;color:#fff;letter-spacing:1px;display:flex;align-items:center;gap:12px}}.brand i{{width:34px;height:34px;border-radius:9px;background:#C6FF3D}}
.kick{{font:800 26px I;color:#0B1426;background:#fff;padding:10px 18px;border-radius:10px;letter-spacing:2px}}
.head{{position:absolute;top:350px;left:60px;right:60px;text-align:center;font:{s}px/1.02 A;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.6);white-space:nowrap}}.hi{{color:#C6FF3D}}
.card{{position:absolute;left:110px;width:860px;top:900px;height:700px;box-sizing:content-box;border-radius:34px;background:url('{im}') {pos}/cover;border:6px solid rgba(255,255,255,.92);box-shadow:0 40px 80px rgba(0,0,0,.6);transform:rotate(-1.6deg)}}
.play{{position:absolute;left:820px;top:1450px;width:110px;height:110px;border-radius:50%;background:rgba(255,255,255,.92);box-shadow:0 10px 40px rgba(0,0,0,.5)}}.play:after{{content:'';position:absolute;left:43px;top:31px;border-left:38px solid #0B1426;border-top:24px solid transparent;border-bottom:24px solid transparent}}"""
    h = "".join(f"<div class='{'hi' if l.startswith('*') else ''}'>{l.strip('*')}</div>" for l in lines)
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={"width": 1080, "height": 1920})
        g.set_content(f"<style>{css}</style><div class=bg></div><div class=shade></div><div class=grid></div><div class=top><div class=brand><i></i>ROLAND DIVINE</div><div class=kick>{kick.upper()}</div></div><div class=head>{h}</div><div class=card></div><div class=play></div>")
        g.evaluate("document.fonts.ready"); g.wait_for_timeout(150); g.screenshot(path=out, type="jpeg", quality=92); b.close()
if __name__ == "__main__":
    cover(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:])
