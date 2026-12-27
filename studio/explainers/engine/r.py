import sys
KEY=sys.argv.pop(1);DUR={'3':44.6,'4':44.8,'5':44.2}[KEY]
import json,base64,subprocess,http.server,threading,functools,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def run(port,ts,sink,fn='grab'):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.goto(f'http://127.0.0.1:{port}/index.html#'+KEY); pg.evaluate('w=>setup(w)',json.load(open(f'words{KEY}.json')))
        for t in ts: sink(t,base64.b64decode(pg.evaluate(f'{fn}({t})').split(',')[1]))
        b.close()
m=sys.argv[1]
if m in('still','clean'): run(8860+int(KEY),[float(x) for x in sys.argv[2:]],lambda t,d:open(f'{"c" if m=="clean" else "s"}{KEY}_{t}.jpg','wb').write(d),'clean' if m=='clean' else 'grab')
else:
    k,n=int(sys.argv[2]),int(sys.argv[3]);N=int(DUR*30)
    ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',f'p{KEY}_{k}.mp4'],stdin=subprocess.PIPE)
    run(8870+int(KEY)*10+k,[i/30 for i in range(N*k//n,N*(k+1)//n)],lambda t,d:ff.stdin.write(d)); ff.stdin.close(); ff.wait()
