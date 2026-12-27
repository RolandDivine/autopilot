import sys,json,base64,subprocess,time,http.server,threading,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def run(port,ts,sink):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),Q); threading.Thread(target=srv.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=b.new_page(); pg.on('console',lambda m:print(m.text[:300]) if m.type=='error' else None); pg.on('pageerror',lambda e:print('ERR',e))
        pg.goto(f'http://127.0.0.1:{port}/index.html'); pg.evaluate('w=>setup(w)',json.load(open('words.json')))
        if 'clean' in sys.argv: pg.evaluate('window.CLEAN=1')
        for t in ts: sink(t,base64.b64decode(pg.evaluate(f'grab({t})').split(',')[1]))
        b.close()
if sys.argv[1]=='still':
    ts=[float(x) for x in sys.argv[2:] if x!='clean']; t0=time.time(); run(8791,ts,lambda t,d:open(f's_{t}.jpg','wb').write(d)); print('s/frame',(time.time()-t0)/len(ts))
else:  # part k n
    k,n=int(sys.argv[2]),int(sys.argv[3]); FPS=24; a,b=(53*FPS,int(59.4*FPS)) if k==9 else (lambda N:(N*k//n,N*(k+1)//n))(int(59.4*FPS))
    ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',f'p{k}.mp4'],stdin=subprocess.PIPE)
    run(8800+k,[i/FPS for i in range(a,b)],lambda t,d:ff.stdin.write(d)); ff.stdin.close(); ff.wait()
