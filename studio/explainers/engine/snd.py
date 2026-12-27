import json,subprocess,os,numpy as np,soundfile as sf,re
cfg=open('e/cfg.js').read();SR=44100
P={3:(100,'c',41,44.6),4:(108,'b',52,44.8),5:(96,'a',63,44.2)}
CARD={3:[7.45,23.38,25.02,36.65,39.18],4:[5.3,18.75,30.18,38.42],5:[12.68,25.36,32.65,38.76]}
POP={3:[36.75,37.2,37.7,39.35,40.95],4:[30.24,31.5,32.86,34.7,36.5,38.55,40.1],5:[32.7,33.7,34.62,36.15,38.9,40.3]}
def tone(f0,f1,d,a,dec=6):
    t=np.arange(int(d*SR))/SR;f=np.linspace(f0,f1,len(t));return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec)*np.minimum(1,t/.004)
for k,(bpm,prog,seed,D) in P.items():
    blk=cfg[cfg.index(f'\n{k}:{{PILL'):];blk=blk[:blk.index("'end'")]
    cuts=[float(x) for x in re.findall(r"\[(\d+(?:\.\d+)?),'(?:\d\w|card)'",blk)]+[CARD[k][-1]]
    d=f'm{k}';os.makedirs(d,exist_ok=True);json.dump({'duration':D,'scenes':[['s',c,0,{'flash':c in CARD[k][1:]}] for c in cuts]},open(d+'/t.json','w'))
    subprocess.run(['python3','/home/claude/week/music.py','t.json'],cwd=d,env={**os.environ,'BPM':str(bpm),'PROG':prog,'SEED':str(seed)},capture_output=True)
    m,_=sf.read(d+'/music.wav');N=len(m);x=np.zeros(N);r=np.random.default_rng(k)
    def put(s,t):
        i=int(t*SR);s=s[:max(0,N-i)];x[i:i+len(s)]+=s
    for c in CARD[k]: put(tone(75,36,.8,1.7,5),c+.03)
    for c in POP[k]: put(tone(650,980,.1,.6,22),c)
    put(tone(95,40,.6,1.4,6),.02)
    if k==3: put(tone(500,90,.7,.7,3),11.9); [put(tone(300+j*70,330+j*70,.08,.5,28),9.95+j*.13) for j in range(8)]
    if k==4: put(tone(1400,300,1.0,.4,2),15.5)
    if k==5:
        n=int(1.8*SR)
        for c in(.1,2.05): put(np.convolve(r.standard_normal(n),np.ones(220)/220,'same')*np.exp(-np.arange(n)/SR*2.2)*5,c)
        [put(tone(1500+r.random()*1200,1100,.12,.3,28),2.7+r.random()*.8) for _ in range(20)];[put(tone(2200+r.random()*900,1500,.1,.35,30),12.0+r.random()*.4) for _ in range(12)]
    sf.write(d+'/music.wav',m+x[:,None]*.75*(np.sqrt((m**2).mean())/.12),SR)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'vo{k}.mp3','-af',f'apad=whole_dur={D}','-ar','44100','-ac','1',d+'/vo.wav'],check=True)
    print(k,cuts[:4],subprocess.run(['python3','/home/claude/df2/mixit.py','t.json','vo.wav','music.wav','mix.wav'],cwd=d,capture_output=True,text=True).stdout[-60:])
