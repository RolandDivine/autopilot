"""Score + sound design + voice mix for 'Inside the AI building'. Run in the video folder (needs vo44.wav, T.json)."""
import json,subprocess,sys,os,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from orchestra import *
T=json.loads(open('T.json').read().split('\n')[0].rsplit(' ',1)[0]);D=float(open('T.json').read().split('\n')[0].rsplit(' ',1)[1]);N=int(D*SR)
dry,perc,pad,fx=[Bus(D) for _ in range(4)];g=np.random.default_rng(5);B=60/104;h=lambda s=.008:g.normal(0,s)
vsus='vlnsus'
CH=dict(F=(41,[65,69,72]),Dm=(38,[62,65,69]),Bb=(34,[62,65,70]),C=(36,[64,67,72]),Gm=(31,[62,67,70]),A=(33,[61,64,69]))
def mode(t):
    if t<T['cab']-.3:return'intro'
    if t<T['hot']-.9:return'light'
    if t<T['cold']-.2:return'tense'
    if t<T['out']-.05:return'groove'
    if t<T['batt']-.05:return'dark'
    if t<T['wake']:return'pulse'
    if t<T['prob']-.2:return'drive'
    if t<T['flood']-.1:return'tense'
    if t<T['end']-.1:return'light'
    return'final'
SEQ=dict(intro=['F','Dm'],light=['F','Dm','Bb','C'],groove=['Dm','Bb','F','C'],dark=['Dm','Dm'],pulse=['Dm','Bb'],drive=['Dm','Bb','F','C'],tense=['Dm','Gm','A','A'],final=['F','C','Dm','Bb'])
MEL=dict(Dm=[(0,1.5,69),(1.5,.5,74),(2,2,72)],Bb=[(0,1.5,74),(1.5,.5,72),(2,2,70)],F=[(0,1.5,69),(1.5,.5,72),(2,2,77)],C=[(0,1,76),(1,1,74),(2,2,72)])
end=T['sky2']+.55;bars=int(D/(4*B))+1;prev=None;k=0
for b in range(bars):
    t0=.12+b*4*B
    for q in range(8):
        t=t0+q*B/2
        if t>end-.05:break
        m=mode(t)
        if m!=prev:k=0 if q==0 else -0;prev=m;base=b
        ch=SEQ[m][(b-base)%len(SEQ[m])];r,tr=CH[ch];beat=q/2;ac=1 if q%4==0 else .75 if q%2==0 else .55
        arp=[tr[0],tr[2],tr[1]+12,tr[2],tr[0]+12,tr[2],tr[1]+12,tr[1]][q]
        if m in('intro','light'):
            dry.put(note('vla',arp-(12 if arp>74 else 0),.35*ac+.2),t+h(),.62,.25)
            if q%2==0:dry.put(note('marimba',tr[(q//2)%3]+12,.5),t+h(),.34,-.35)
            if q in(0,5) and m=='light':dry.put(note('bass',r,.6),t+h(.005),1.0,0)
            if q in(3,6) and m=='light':dry.put(note('clar',tr[2 if q==3 else 1]+0,.4),t+h(),.26,.4)
        if m in('groove','final'):
            dry.put(note('vlnsp' if q%2 else 'vlasp',arp if q%2 else tr[q//2%3],.3*ac+.15),t+h(),.34,.35 if q%2 else -.3)
            dry.put(note('cello',tr[[0,2,1,2,0,2,1,2][q]]-12,.45*ac),t+h(),.5,.15)
            if q in(0,3,4,7):dry.put(note('bass',r+(12 if q in(3,7) else 0),.6),t+h(.004),1.05,0)
            if q%2==0:dry.put(note('marimba',tr[(q//2+1)%3]+12,.5),t+h(),.26,-.4)
        if m in('pulse','drive'):
            dry.put(note('cellosp',(r if r>=36 else r+12)+[0,0,12,0,7,0,12,7][q],.45*ac+.2),t+h(.005),.72 if m=='drive' else .55,.12)
            dry.put(note('vlasp',tr[[0,1,2,1,0,2,1,2][q]],.35*ac+.2),t+h(),.42,-.3)
            if q in(0,4):dry.put(note('bass',r,.8),t,1.1)
        # percussion: soft hand drums and shaker, never a loud kit
        if m in('light','groove','pulse','drive','final'):
            perc.put(hit("VSCO 1 Percussion/varWood/Camo's Shaker/shake*.wav",.10+.07*(q%2),.22,g.integers(8)),t+h(.004),.55,.45)
            if m!='light':
                if q in(0,5):perc.put(hit('Percussion/Tumba-HitN_v2*.wav',.4,.6,q),t+h(.004),.55,-.15)
                if q in(2,6):perc.put(hit('Percussion/Conga-HitN_v2*.wav',.34,.5,q),t+h(.004),.42,.2)
                if q in(3,7):perc.put(hit('Percussion/Quinto-Tap1*.wav',.2,.4,q),t+h(.004),.4,.3)
            if m=='drive' and q in(0,3,6):perc.put(hit('Percussion/BDrumNewhit_v3*.wav',.6,1.2,q),t,.5)
        if q==0:
            d=min(4*B,max(.4,end-t))
            if m in('groove','final','drive','light'):
                for i,n in enumerate(tr):pad.put(note(['cellosus','vlasus','vlasus'][i],n-(12 if i==0 else 0),.35,d,.5),t-.03,.30 if m!='light' else .2,[-.4,.1,.4][i])
            if m in('dark',):pad.put(note('basssus',38,.5,d,.6),t,.6);pad.put(note('vlntr',69,.3,d,.6),t,.16,.3);pad.put(note('vlatr',62,.3,d,.6),t,.2,-.3)
            if m=='tense':
                for n,i,p in((tr[0]-12,'cellotr',-.3),(tr[1],'vlatr',.1),(tr[2],'vlntr',.4)):pad.put(note(i,n,.55,d,.3),t,.34,p)
            if m=='drive':
                for n in(r+12,tr[2]-12):pad.put(note('horn',n,.45,d*.9,.4),t,.34,.2)
            if m in('groove','final') and ch in MEL and not(m=='groove' and b-base<2):
                for(a,l,n)in MEL[ch]:
                    if t+a*B<end-.1:pad.put(note(vsus,n,.4,min(l*B*1.04,end-t-a*B+.2),.16),t+a*B+h(),.30,.3)
        if m=='tense' and q%2==0:dry.put(note('cellosp',r+12 if r<36 else r,.5*ac+.2),t,.6);
        if m=='tense' and q in(0,3):perc.put(hit('Percussion/BDrumNewhit_v2*.wav',.5,1.2,q),t,.5)
        if m=='dark' and q in(0,1):perc.put(hit('Percussion/BDrumNewhit_v2*.wav',.6,1.,q),t,.6)
# last chord, rings out
for n,i,p in((41,'cellosus',-.3),(60,'vlasus',0),(69,'vlnsus',.3),(77,'vlnsus',.4)):pad.put(note(i,n,.5,1.0,.7),end,.4,p)
for i,n in enumerate((53,57,60,65,69,72,77)):dry.put(note('harp',n,.6),end+i*.035,.5,.1*i-.3)
dry.put(note('bass',41,.8),end,1.1);dry.put(note('glock',89,.5),end+.24,.12,.4)
# ---- sound design, all recorded except air, water and engine noise
S=lambda n:"VSCO 1 Percussion/varMetal/Cymbals/susp/"+n
nz=lambda d:g.standard_normal((int(d*SR),2))
def air(a,d,lo,hi,v,att=.3,rel=.4):
    t=np.arange(int(d*SR))/SR;x=filt(nz(d),lo,hi,1);x/=x.std();fx.put(x*(np.minimum(1,t/att)*np.clip((d-t)/rel,0,1))[:,None]*.1,a,v)
def whoosh(a,v=.35):
    d=.5;t=np.arange(int(d*SR))/SR;x=filt(nz(d),350,3200,1);x/=x.std();fx.put(x*(np.sin(np.pi*t/d)**3)[:,None]*.1,a-.3,v)
def swell(a,v=.5):
    x=hit('Percussion/susCymb1-cresc-Short_v1.wav',1);p=int(np.argmax(filt(np.abs(x).mean(1),None,20)));fx.put(x[:p+int(.5*SR)]*np.r_[np.ones(p),np.linspace(1,0,int(.5*SR))**2][:len(x[:p+int(.5*SR)]),None],a-p/SR,v)
boom=lambda a,v=.8:fx.put(hit('Percussion/BDrumNewhit_v5*.wav',1,2.),a,v)
def tick(a,v=.3,n=84):fx.put(note('marimba',n,.5),a,v)
for i in range(17):fx.put(hit('Percussion/Claves1_Hit_v1*.wav',.12,.06,i),.42+i*.085,.35,.2)
whoosh(1.9);swell(T['cab'],.35)
for a in('cab','cold','air','water','roof','batt','diesel','end','fol'):whoosh(T[a],.28)
tick(T['chips'],.5,77);tick(T['kw'],.5,81)
for i in range(20):tick(T['heaters']+i*.055,.16,72+[0,2,4,7,9][i%5]+12*(i//10))
boom(T['fridge']-.25,.6);swell(T['hot']+.2,.4)
boom(T['seal']+.33,.7);fx.put(hit('Percussion/Anvil_Hit1_v1_Sum.wav',.3,.8),T['seal']+.34,.3)
for a,n in(('aisle',84),('cp',84),('ct',86),('ups',81),('bg',84),('ca',89)):   # name labels: one glockenspiel note and a soft drum
    fx.put(note('glock',n,.5),T[a]+.02,.30,.15);boom(T[a],.35)
boom(T['press']+.35,.8);air(T['press']+.35,1.1,2500,9000,.22,.01,1.0)
air(T['liquid'],T['water']-T['liquid'],300,1500,.10);air(T['pumps'],T['out']-T['pumps'],180,900,.13);air(T['fans'],T['out']+.3-T['fans'],150,1200,.22)
boom(T['out']+.05,1.1);fx.put(hit('VSCO 1 Percussion/varMetal/Gong/gong_hit_mf.wav',1,3.6),T['out']+.05,.5)
x=note('basssus',43,.7,1.5,.5);i=np.cumsum(2**(-np.linspace(0,1.6,len(x))));i=i[i<len(x)-1].astype(int);fx.put(x[i],T['out']+.35,.8)
for i in range(6):tick(T['vanish']+i*.17,.2,84-2*i)
swell(T['batt'],.45);boom(T['batt'],.8)
for i in range(5):fx.put(hit('Percussion/Claves1_Hit_v2*.wav',.3,.1,i),T['min']+.4+i*.5,.35)
def engine(a,b,v):
    d=b-a;t=np.arange(int(d*SR))/SR;r=np.interp(t,[0,.8,d],[9,24,25]);p=2*np.pi*np.cumsum(r)/SR;x=filt(nz(d),40,420,1);x/=x.std();fx.put(x*((.45+.55*np.sin(p)**2)*np.interp(t,[0,.3,d-.8,d],[.2,1,.8,0]))[:,None]*.1,a,v)
engine(T['wake'],T['prob'],.55);boom(T['wake'],.9);swell(T['carry'],.35)
# fire: soft roar with separate crackles
d=T['kills']+.9-T['fire'];air(T['fire'],d,120,900,.34,.25,.9)
for _ in range(60):
    a=T['fire']+g.random()*d;q=.004+.012*g.random();c=filt(nz(.05),1200,7000,1)*np.exp(-np.arange(int(.05*SR))/SR/q)[:,None];fx.put(c/np.abs(c).max()*.1,a,.35*g.random(),g.uniform(-.6,.6))
boom(T['fire'],.7);air(T['spray']+.35,.7,700,5000,.35,.2,.4);fx.put(hit('Percussion/LogDrumLo_MedM_v2_rr1_Sum.wav',1,.8),T['ruin'],.5);fx.put(hit('Percussion/LogDrumLo_MedM_v2_rr1_Sum.wav',1,.8),T['ruin']+.17,.45)
air(T['flood'],3.2,1400,8000,.30,.15,2.6)
for i,n in enumerate((77,81,84,89)):fx.put(note('harp',n,.6),T['dry']+i*.06,.4)
for i,(a,n)in enumerate((('cooled',84),('pow',86),('guard',89))):fx.put(note('glock',n,.5),T[a]-.02,.26);tick(T[a],.4,n-12)
fx.put(note('glock',89,.5),T['fol']+.2,.22);boom(T['sky2'],.5);whoosh(T['sky2']+.6,.4)
# ---- mix
cut=lambda s:s.b[:N]
music=hall(cut(dry),.20)+hall(cut(perc),.12)+hall(cut(pad),.30);music=filt(music,45,14500,1);music=music-.35*filt(music,None,220,1)+.5*filt(music,3500,None,1)
f=hall(cut(fx),.10);f=filt(f,32,15000,1)
subprocess.run(['ffmpeg','-y','-v','error','-i','vo44.wav','-af','highpass=f=70,bass=g=-3.5:f=170,equalizer=f=330:t=q:w=1:g=-2,equalizer=f=2600:t=q:w=.7:g=3,treble=g=2.5:f=6500,acompressor=threshold=-22dB:ratio=2.2:attack=12:release=160:knee=6,deesser=i=0.25','-ar',str(SR),'_v.wav'],check=True)
v=sf.read('_v.wav')[0];v=np.pad(v,(0,max(0,N-len(v))))[:N];act=np.abs(v)>.02;rms=lambda x:np.sqrt((x**2).mean());v*=.1/rms(v[act])
e=filt(np.abs(v),None,2.2,1);duck=1-.42*np.clip(e/.05,0,1)               # gentle, slow duck: no pumping
music*=.1*10**(-13.5/20)/rms(music.mean(1));music*=duck[:,None]
f*=.62*(.6+.4*duck[:,None])
vv=np.stack([v,v],1);room=hall(vv,.018,.4)
mix=room+music+f;fo=np.ones(N);q=int(.35*SR);fo[-q:]=np.linspace(1,0,q);mix*=fo[:,None];mix*=.5/np.abs(mix).max()
for n,x in(('st_voice',room),('st_music',music),('st_fx',f)):sf.write(n+'.wav',x,SR)
sf.write('raw.wav',mix,SR,subtype='PCM_24')
import re
m=subprocess.run(['ffmpeg','-hide_banner','-i','raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(m[m.rindex('{'):m.rindex('}')+1])
gain=-14-float(j['input_i'])
subprocess.run(['ffmpeg','-y','-v','error','-i','raw.wav','-af',f'volume={gain}dB,alimiter=limit=0.82:attack=4:release=80:level=false','-ar','48000','mix.wav'],check=True)
a,b=rms(room[act]),rms((music+f)[act]);print('voice over bed dB',20*np.log10(a/b),'gain',gain,j['input_i'],j['input_tp'])
