from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('file:///home/claude/call/plan/2027 planner.html');g.wait_for_timeout(1500)
    print(g.evaluate("[...document.querySelectorAll('.p')].map((e,i)=>[i+1,e.scrollHeight-e.clientHeight,e.querySelector('.f')?Math.round(e.getBoundingClientRect().bottom-e.querySelector('.f').getBoundingClientRect().bottom):0])"))
    g.pdf(path='2027 planner.pdf',prefer_css_page_size=True,print_background=True);b.close()
