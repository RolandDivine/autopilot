"""build.py prep|still|render|mix|all <json> [times]  : one JSON story -> V/<date>/ video"""
import sys,json,os,re,subprocess,difflib,base64,http.server,threading,time,glob
K='/home/claude/kit';os.chdir(K);SR=44100
SKY=dict(sunset=['#3B1FA8','#FF4F8B','#FFB36B'],blue=['#1746D1','#35B8FF','#B8F3FF'],orange=['#FF6A3D','#FFB52E','#FFF0A8'],purple=['#5B1BD6','#C64BFF','#FFB3E6'],teal=['#0A8F8A','#28D7C4','#D8FFE9'],grey=['#2A2F5A','#59639a','#a5afd6'],pink=['#FF2E7E','#FF7FB4','#FFE0EC'],green=['#0E9F5B','#5BD84A','#F2FFB0'],night=['#120B3D','#3A2A9C','#8A6BFF'],gold=['#E07A00','#FFC21A','#FFF3B8'],red=['#8E0F3C','#FF3D4E','#FFB08A'],cyan=['#0A62C9','#19C8E8','#D6FBFF'])
ACC=dict(lime='#C6FF3D',yellow='#FFE04D',pink='#FFB3DC',cyan='#7DF3FF',orange='#FFD08A',white='#FFFFFF')
PILLC=dict(sunset='#5B1BD6',blue='#FF2E88',orange='#C2185B',purple='#1746D1',teal='#FF2E88',grey='#FF2E7E',pink='#5B1BD6',green='#5B1BD6',night='#FF2E88',gold='#5B1BD6',red='#1746D1',cyan='#FF2E88')
def load(j): d=json.load(open(j));V=f"{K}/V/{d['date']}";os.makedirs(V,exist_ok=True);return d,V
norm=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
def words(d,V,mp3):
    if not os.path.exists(V+'/vo.wav') or os.path.getmtime(V+'/vo.wav')<os.path.getmtime(mp3):
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',mp3,'-af','silenceremove=start_periods=1:start_threshold=-45dB,atempo='+os.environ.get('TEMPO','1.07'),'-ar','44100','-ac','1',V+'/vo.wav'],check=True)
    if os.path.exists(V+'/words.json') and os.path.getmtime(V+'/words.json')>os.path.getmtime(V+'/vo.wav'): return json.load(open(V+'/words.json'))
    from faster_whisper import WhisperModel
    m=WhisperModel('small.en',compute_type='int8',cpu_threads=2)
    au=__import__('numpy').frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',V+'/vo.wav','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,'float32');s,_=m.transcribe(au,word_timestamps=True);a=[(norm(w.word),float(w.start),float(w.end)) for x in s for w in x.words]
    b=d['voice'].split();nb=[norm(w) for w in b];na=[x[0] for x in a];T=[None]*len(b)
    for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,nb,na,autojunk=False).get_opcodes():
        if t=='equal':
            for k in range(i2-i1): T[i1+k]=a[j1+k][1]
        elif i2>i1 and j2>j1:
            t0,t1=a[j1][1],a[j2-1][2]
            for k in range(i2-i1): T[i1+k]=t0+(t1-t0)*k/(i2-i1)
    end=a[-1][2];L=[i for i,x in enumerate(T) if x is not None]
    for i,x in enumerate(T):
        if x is None:
            p=max([q for q in L if q<i],default=None);n=min([q for q in L if q>i],default=None)
            T[i]=(T[p] if p is not None else 0)+(((T[n] if n is not None else end)-(T[p] if p is not None else 0))*((i-(p if p is not None else -1))/((n if n is not None else len(b))-(p if p is not None else -1))))
    miss=1-len(L)/len(b);W=[[round(t,2),w] for t,w in zip(T,b)]
    print('heard end:',' '.join(x[0] for x in a[-9:]),'| unmatched %.0f%%'%(miss*100));json.dump(W,open(V+'/words.json','w'));json.dump({'end':end},open(V+'/end.json','w'));return W
def cfg(d,V):
    mp3=f"{K}/vo/{d['date']}.mp3";W=words(d,V,mp3);end=json.load(open(V+'/end.json'))['end'];txt=d['voice'];pos=[];p=0
    for _,w in W: p=txt.index(w,p);pos.append(p);p+=len(w)
    def tm(phrase,after):
        i=txt.index(phrase,after);j=max(k for k in range(len(pos)) if pos[k]<=i);return max(0,W[j][0]-.06),i+1
    S=[];q=0;SRC=[]
    for i,s in enumerate(d['shots']):
        t,q=tm(s['at'],q);t=0 if i==0 else t;A=SKY[s.get('sky','blue')];c=s.get('card');k={}
        if s.get('count'): k['cnt']={'pre':'','post':'',**s['count']}
        if s.get('fx')=='lightning': k['lt']=1
        if c: ln=[c['big'],c.get('small','')]
        else: ln=[x.upper() for x in s.get('lines',[])]
        S.append([round(t,2),'card' if c else '3d',A,0,0,ln,ACC.get(s.get('accent','lime'),'#C6FF3D'),PILLC[s.get('sky','blue')],k])
    lt,q=tm(d['list']['at'],q);ft=W[max(k for k in range(len(pos)) if pos[k]<=txt.rindex('Follow me'))][0]-.05;st=W[max(k for k in range(len(pos)) if pos[k]<=txt.lower().rindex('send this'))][0]
    lt=min(lt,ft-1.6);N=len(d['list']['items'])
    last=len(d['shots']);sp=json.loads(json.dumps(d));ld=next(x for x in d['shots'] if not x.get('card'))
    sp['shots'].append({'sky':'blue','cam':'wide','ground':'flat','act':[{'who':w,'do':'dance' if i%2 else 'cheer','from':[(-1.3+2.6*i/max(1,len(d['actors'])-1)) if len(d['actors'])>1 else 0,0,1.5]} for i,w in enumerate(list(d['actors'])[:4])]})
    S.append([round(lt,2),'3d',SKY[d['list'].get('sky','purple')],0,0,[],'#C6FF3D','#5B1BD6',{'h':d['list']['title'].upper(),'list':[[lt+.05+.32*i,x.upper()] for i,x in enumerate(re.sub(r'^\d+[.)] *','',q0) for q0 in d['list']['items'])],'save':lt+.3}])
    S.append([round(ft,2),'end',['#7B2BFF','#FF2E9A','#1a0633'],0,0,[],'#C6FF3D','#12c46a',''])
    E=round(max(end+1.6,st+2.8),2)
    for i,s in enumerate(d['shots']):
        n=(s.get('card') or {}).get('note') or s.get('src')
        if n: SRC.append([S[i][0],S[i+1][0],n if s.get('src') else n])
    c={'PILL':d['pillar']+' · STORY','END':E,'at':[round(ft+.05,2),round(st,2)],'SEND':[x.upper() for x in d['send']],'Q':d['question'],'SRC':SRC,'S':S,'spec':sp}
    json.dump(c,open(V+'/cfg.json','w'));return c,W
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def run(port,V,ts,sink,fn='grab'):
    from playwright.sync_api import sync_playwright
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',port),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page();pg.on('console',lambda m:print('JS',m.text[:300]) if m.type=='error' else None);pg.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        pg.goto(f'http://127.0.0.1:{port}/index.html');pg.evaluate('([w,c])=>setup(w,c)',[json.load(open(V+'/words.json')),json.load(open(V+'/cfg.json'))])
        for t in ts: sink(t,base64.b64decode(pg.evaluate(f'{fn}({t})').split(',')[1]))
        b.close()
    srv.shutdown()
def sheet(d,V,c,port):
    import cv2,numpy as np
    S=c['S'];E=c['END'];ts=[]
    for i,s in enumerate(S):
        e=S[i+1][0] if i+1<len(S) else E;ts.append(round(s[0]+(e-s[0])*(.45 if s[1]!='end' else .8),2))
    ts.insert(1,0.15);f=[]
    run(port,V,ts,lambda t,b:f.append(cv2.resize(cv2.imdecode(np.frombuffer(b,np.uint8),1),(360,640),interpolation=cv2.INTER_AREA)))
    while len(f)%8: f.append(np.zeros_like(f[0]))
    cv2.imwrite(V+'/sheet.jpg',np.vstack([np.hstack(f[i:i+8]) for i in range(0,len(f),8)]),[1,82])
def render(V,k,n,E):
    N=int(E*30);ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',f'{V}/p{k}.mp4'],stdin=subprocess.PIPE)
    run(9100+k+(os.getpid()%400)*2,V,[i/30 for i in range(N*k//n,N*(k+1)//n)],lambda t,b:ff.stdin.write(b));ff.stdin.close();ff.wait()
def audio(d,V,c):
    import numpy as np,soundfile as sf
    D=c['END'];cuts=[s[0] for s in c['S']];h=sum(map(ord,d['slug']));json.dump({'duration':D,'scenes':[['s',x,0,{'flash':c['S'][i][1]!='3d'}] for i,x in enumerate(cuts)]},open(V+'/t.json','w'))
    subprocess.run(['python3','/home/claude/week/music.py','t.json'],cwd=V,env={**os.environ,'BPM':str([104,112,118,124,108][h%5]),'PROG':'abc'[h%3],'SEED':str(h%97)},capture_output=True,check=True)
    m,_=sf.read(V+'/music.wav');N=len(m);x=np.zeros(N);r=np.random.default_rng(h)
    def put(s,t):
        i=int(t*SR)
        if 0<=i<N: s=s[:N-i];x[i:i+len(s)]+=s
    def tone(f0,f1,d,a,dec=6): t=np.arange(int(d*SR))/SR;f=np.linspace(f0,f1,len(t));return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec)*np.minimum(1,t/.004)
    def noise(d,a,w,dec): n=int(d*SR);return np.convolve(r.standard_normal(n),np.ones(w)/w,'same')*np.exp(-np.arange(n)/SR*dec)*a*np.sqrt(w)/3
    for i,s in enumerate(d['shots']):
        t0,t1=c['S'][i][0],c['S'][i+1][0]
        if s.get('card'): put(tone(75,34,.9,1.9,4.5),t0);continue
        for a in s.get('act',[]):
            o=a['do'];mv=a.get('to') and a['to']!=a.get('from')
            if o in('run','walk','climb','push','carry') and mv:
                q=t0
                while q<t1-.05: put(noise(.06,.3,30,55),q);put(tone(200+r.random()*50,120,.05,.3,50),q);q+=1/(5.1 if o=='run' else 2.8)
            if o=='fall': put(tone(850,160,min(1.4,t1-t0),.35,1.3),t0);put(tone(80,34,.5,1.5,6),t0+min(1.6,(t1-t0))*.97)
            if o in('jump','cheer','dance'): put(tone(320,760,.18,.35,12),t0+.05)
            if o=='sad': put(tone(330,220,.7,.3,3),t0+.05)
            if o=='type':
                for q in np.arange(t0,t1,.11): put(noise(.03,.35,6,90),q)
        for pr in s.get('props',[]):
            a=pr.get('anim','none');u=t0+(pr.get('delay') or 0)
            if a=='drop': put(tone(95,40,.45,1.6,8),u+.42);put(noise(.2,.6,24,16),u+.42)
            if a=='pop': put(tone(520,980,.1,.45,22),u)
            if a=='break': put(noise(.5,1.2,14,9),u);put(noise(.3,.6,4,14),u)
            if a in('grow','rise','fly'): put(tone(260,820,.6,.3,3),u)
            if a in('shrink','melt'): put(tone(700,200,.8,.3,2.5),u)
            if a=='tip': put(tone(110,45,.4,1.2,9),u+.65)
        f=s.get('fx')
        if f=='confetti': [put(tone(q,q,.6,.3,4),t0+.05+.08*k) for k,q in enumerate((523,659,784,1047))]
        if f=='money':  [put(tone(1300+200*r.random(),1500,.12,.2,20),t0+q) for q in np.arange(.05,1,.13)]
        if f=='lightning': put(noise(1.1,1.5,40,3.5),t0+.1)
    for i in range(len(d['list']['items'])): put(tone(650,980,.1,.55,22),c['S'][-2][0]+.05+.32*i)
    for t in c['at']: put(tone(650,980,.1,.55,22),t)
    sf.write(V+'/music.wav',m+x[:,None]*.8*(np.sqrt((m**2).mean())/.12),SR)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',V+'/vo.wav','-af',f'apad=whole_dur={D}','-ar','44100','-ac','1',V+'/voc.wav'],check=True)
    subprocess.run(['python3','/home/claude/df2/mixit.py','t.json','voc.wav','music.wav','mix.wav'],cwd=V,check=True)
def final(d,V):
    open(V+'/l.txt','w').write("file 'p0.mp4'\nfile 'p1.mp4'\n");o=f"{V}/{d['date']}-{d['slug']}.mp4"
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',V+'/l.txt','-i',V+'/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:v','libx264','-preset','medium','-crf','20','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',o],check=True)
    [os.remove(f'{V}/{x}') for x in('p0.mp4','p1.mp4','music.wav','voc.wav','_voc.wav') if os.path.exists(f'{V}/{x}')];return o
if __name__=='__main__':
    m,j=sys.argv[1:3];d,V=load(j)
    if m=='part': render(V,int(sys.argv[3]),2,json.load(open(V+'/cfg.json'))['END']);sys.exit()
    c,W=cfg(d,V);print(d['date'],d['slug'],'END',c['END'],[s[0] for s in c['S']])
    if m=='still': sheet(d,V,c,8800+os.getpid()%200)
    if m=='shot':
        i=d['cover'].get('shot',0);run(8700,V,[float(sys.argv[3])],lambda t,b:open(V+'/cover_raw.jpg','wb').write(b),'clean')
    if m=='all':
        t=time.time();ps=[subprocess.Popen(['python3','build.py','part',j,str(k)]) for k in(0,1)];audio(d,V,c);assert not any(p.wait() for p in ps);print('OK',final(d,V),round(time.time()-t),'s')
