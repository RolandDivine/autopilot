# ONE CALL score: real instruments. Night (piano, low strings) -> memory (harp, strings) -> dawn (full strings, horn) -> bright ending
import sys,json,subprocess;sys.path.insert(0,'/home/claude/autopilot/studio/cutaway')
from orchestra import *
J=json.load(open('tl.json'));D=J['D'];G=[s[1] for s in J['seg']];N=int(D*SR);g=np.random.default_rng(3)
dry,pad,fx=[Bus(D+2) for _ in range(3)]
nz=lambda d:g.standard_normal((int(d*SR),2))
def whoosh(a,d=.9,v=.3,lo=250,hi=3000):
    t=np.arange(int(d*SR))/SR;x=filt(nz(d),lo,hi,1);x/=x.std();fx.put(x*(np.sin(np.pi*np.clip(t/d,0,1))**3)[:,None]*.1,max(0,a),v)
boom=lambda a,v=.7:fx.put(hit('Percussion/BDrumNewhit_v5*.wav',1,2.),a,v)
def ring(a,v=.4):  # old bell phone: two real glockenspiel notes trilled
    for i in range(11):fx.put(note('glock',84+(i%2)*4,.8),a+i*.052,v)
B=60/76.
CH=dict(Dm=(38,[62,65,69]),Bb=(34,[62,65,70]),F=(41,[60,65,69]),C=(36,[60,64,67]),Gm=(31,[62,67,70]),Am=(33,[60,64,69]),D=(38,[62,66,69]),A=(33,[61,64,69]),G=(31,[62,67,71]),Bm=(35,[62,66,71]),E7=(40,[59,64,68]))
def bar(t,c,mode,ln=4):
    r,tr=CH[c]
    if mode=='night':
        for i,q in enumerate((0,1.5,3)):dry.put(note('piano',tr[(0,2,1)[i]]+12,.28),t+q*B,.34,(-.2,.1,.25)[i])
        dry.put(note('bass',r,.35),t,.42);pad.put(note('cellosus',tr[0]-12,.3,ln*B,.6),t,.22,-.3);pad.put(note('vlasus',tr[1],.25,ln*B,.6),t,.15,.3)
    if mode=='memory':
        for q in range(8):dry.put(note('harp',[tr[0],tr[2],tr[1]+12,tr[2],tr[0]+12,tr[2],tr[1]+12,tr[1]][q],.42),t+q*B/2,.26,.2)
        dry.put(note('bass',r,.4),t,.45)
        for i,n in enumerate(tr):pad.put(note(['cellosus','vlasus','vlnsus'][i],n-(12 if i==0 else 0),.35,ln*B,.6),t,.22,[-.4,.1,.4][i])
    if mode=='dawn':
        for q in range(8):dry.put(note('cellosp',(r if r>=36 else r+12)+[0,7,12,7,0,7,12,7][q],.5),t+q*B/2,.34,-.2);dry.put(note('vlasp',tr[[0,1,2,1,0,1,2,1][q]],.4),t+q*B/2,.24,.25)
        dry.put(note('bass',r,.7),t,.7);dry.put(note('bass',r,.6),t+2*B,.5)
        for i,n in enumerate(tr+[tr[0]+12]):pad.put(note(['cellosus','vlasus','vlnsus','vlnsus'][i],n-(12 if i==0 else 0),.55,ln*B,.5),t,.34,[-.5,-.1,.2,.5][i])
def line(k,t,L,v=.3):
    for a,l,n in L:pad.put(note(k,n,.5,l*B*1.05,.18),t+a*B,v,.15)
# 0 - 9.0 : call. ring in the first instant, silence, then piano
ring(.0,.34);boom(0,.6);whoosh(G[3]-.35)
t=G[3]
for c in('Dm','Bb'):bar(t,c,'night');t+=4*B
line('flute',G[4],[(0,1,74),(1,1,77),(2,2,76)],.12)
# the silence: "why are you so quiet" one low note only
pad.put(note('cellosus',38,.3,3.4,1.),G[6]-.6,.30);whoosh(G[6]-.65,1.1,.35)
t=G[8]-.55;whoosh(t,1.3,.4)
for c in('Bb','F','Gm','Dm'):bar(t,c,'memory');t+=4*B
for k in(10,11,13,14,16):whoosh(G[k]-.15,.7,.26)
line('vlnsus',G[14],[(0,2,74),(2,2,72),(4,3,70)],.16)
t2=G[14]-.1
for c in('Gm','Am'):
    if t2>t-1:bar(t2,c,'memory');t2+=4*B
# dawn
y=G[17]-.1;x=hit('Percussion/susCymb1-cresc-Short_v1.wav',1);q=int(np.argmax(filt(np.abs(x).mean(1),None,20)));fx.put(x[:q+SR//3],y+.35-q/SR,.45);boom(y+.35,1.0);whoosh(y-.3,1.2,.4)
t=y+.35
for i,c in enumerate(('Bb','C','Dm','Bb','F','C')):bar(t,c,'dawn' if i!=99 else 'memory');t+=4*B
line('vlnsus',y+.35,[(0,3,74),(3,1,77),(4,3,79),(7,1,76),(8,3,77),(11,1,74),(12,3,74),(15,1,72),(16,3,72),(19,1,76),(20,3,76)],.30)
# phone answers: marimba ring; lamps
for i in range(4):
    for n in(0,4,7):fx.put(note('marimba',77+n,.5),G[18]+.25+i*.42+n*.02,.20)
for i in range(16):fx.put(note('glock',77+[0,3,5,7,10,12][i%6]+12*(i//12),.4),G[18]+3.3+i*.17,.10,(-1)**i*.4)
# ask: thin out, then bright ending
t=max(t,G[22]-.2)
for c in('F','Bb','C','F'):
    if t<D-1.2:bar(t,c,'dawn' if t<G[25]-.6 else 'memory');t+=4*B
b=G[23]+.45;boom(b,.8);[fx.put(note('harp',n,.6),b+i*.045,.34) for i,n in enumerate((65,69,72,77,81,84))]
whoosh(G[25]-.25,.8,.4);ring(D-.62,.20)
for n in(53,60,65,69):dry.put(note('piano',n,.6),D-1.05,.35)
cut=lambda s:s.b[:N];music=hall(cut(dry),.24)+hall(cut(pad),.34);music=filt(music,40,14500,1);f=filt(hall(cut(fx),.14),32,15000,1)
subprocess.run(['ffmpeg','-y','-v','error','-i','vo.wav','-af','highpass=f=75,equalizer=f=330:t=q:w=1:g=-1.5,equalizer=f=2800:t=q:w=.8:g=2,treble=g=2:f=7000,acompressor=threshold=-22dB:ratio=2.2:attack=10:release=150:knee=6,deesser=i=0.3','-ar',str(SR),'-ac','1','/tmp/v.wav'],check=True)
v=sf.read('/tmp/v.wav')[0];v=np.pad(v,(0,max(0,N-len(v))))[:N]
# the old voice sits warmer and a little further away
P_=np.zeros(N)
for w,a,b_ in J['seg']:P_[int(a*SR):int(b_*SR)]=1 if w=='o' else 0
act=np.abs(v)>.02;rms=lambda z:np.sqrt((z**2).mean());v*=.1/rms(v[act]);e=filt(np.abs(v),None,2.2,1);duck=1-.48*np.clip(e/.05,0,1)
music*=.1*10**(-11.5/20)/rms(music.mean(1));tt=np.arange(N)/SR;music*=(duck*np.interp(tt,[0,G[17]-.5,G[17]+1.5,G[25],D],[.8,.85,1.3,1.35,1.2]))[:,None];f*=.55*(.55+.45*duck[:,None])
st=np.stack([v,v],1);wet=hall(st*P_[:,None],.10,1.2)-0*st;room=hall(st*(1-P_[:,None]),.03,.5)+wet
mix=room+music+f;mix[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None];mix*=.5/np.abs(mix).max();sf.write('/tmp/m.wav',mix,SR,subtype='PCM_24')
m=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/m.wav','-af','loudnorm=I=-14:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(m[m.rindex('{'):m.rindex('}')+1])
subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/m.wav','-af',f"volume={-14-float(j['input_i'])}dB,alimiter=limit=0.82:attack=4:release=80:level=false",'-ar','48000','mix.wav'],check=True)
print('voice over bed %.1f dB'%(20*np.log10(rms(room[act])/rms((music+f)[act]))),D)
for i in range(0,int(D),3):print(i,round(20*np.log10(rms(mix[i*SR:(i+3)*SR])+1e-9)),round(20*np.log10(rms((music+f)[i*SR:(i+3)*SR])+1e-9)),end=' | ')
