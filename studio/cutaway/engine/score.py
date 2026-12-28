import sys,json,subprocess,os,re;sys.path.insert(0,'/home/claude/autopilot/studio/cutaway')
from orchestra import *
slug=sys.argv[1];p=json.load(open(f'w/{slug}.plan.json'));D=p['D'];N=int(D*SR);A='/home/claude/autopilot/studio/scripts/voice/'
seed=sum(map(ord,slug));g=np.random.default_rng(seed);dry,perc,pad,fx=[Bus(D) for _ in range(4)];B=60/p['bpm'];K=p['key'];h=lambda s=.008:g.normal(0,s)
M=p['mood'];mode=lambda t:[m for a,m in M if a<=t+.05][-1] if any(a<=t+.05 for a,_ in M) else M[0][1]
CH=dict(F=(41,[65,69,72]),Dm=(38,[62,65,69]),Bb=(34,[62,65,70]),C=(36,[64,67,72]),Gm=(31,[62,67,70]),A=(33,[61,64,69]),Am=(33,[60,64,69]))
v=seed%3
SEQ=dict(light=[['F','Dm','Bb','C'],['F','C','Bb','C'],['F','Am','Bb','C']][v],warm=[['F','C','Dm','Bb'],['Bb','F','Gm','C'],['F','Am','Dm','Bb']][v],dark=[['Dm','Bb','Gm','A'],['Dm','Gm','Dm','A'],['Dm','Am','Bb','A']][v],tense=['Dm','Gm','A','A'],drive=[['Dm','Bb','F','C'],['Dm','F','C','Gm'],['Dm','C','Bb','C']][v])
MEL=dict(Dm=[(0,1.5,69),(1.5,.5,74),(2,2,72)],Bb=[(0,1.5,74),(1.5,.5,72),(2,2,70)],F=[(0,1.5,69),(1.5,.5,72),(2,2,77)],C=[(0,1,76),(1,1,74),(2,2,72)],Am=[(0,2,72),(2,2,76)],Gm=[(0,1.5,74),(1.5,.5,70),(2,2,67)],A=[(0,2,73),(2,2,69)])
end=max(p['send']+1.0,D-1.7);prev=None;base=0;lead=['piano','harp','marimba'][(seed//3)%3]
for b in range(int(D/(4*B))+1):
    t0=.05+b*4*B
    for q in range(8):
        t=t0+q*B/2
        if t>end-.05:break
        m=mode(t)
        if m!=prev:prev=m;base=b
        cn=SEQ[m][(b-base)%4];r,tr=CH[cn];tr=[x+K for x in tr];r+=K;ac=1 if q%4==0 else .75 if q%2==0 else .55;arp=[tr[0],tr[2],tr[1]+12,tr[2],tr[0]+12,tr[2],tr[1]+12,tr[1]][q]
        if m=='light':
            dry.put(note('vla',arp-(12 if arp>76 else 0),.3*ac+.2),t+h(),.55,.25)
            if q%2==0:dry.put(note(lead,tr[(q//2)%3]+(12 if lead!='piano' else 0),.5),t+h(),.30,-.35)
            if q in(0,5):dry.put(note('bass',r,.6),t+h(.005),.9)
        if m=='warm':
            dry.put(note('piano' if lead!='harp' else 'harp',arp-(0 if arp<78 else 12),.35*ac+.15),t+h(),.42,-.1)
            if q in(0,4):dry.put(note('bass',r,.5),t+h(.005),.8)
        if m=='dark':
            if q in(0,3,6):dry.put(note('piano',[tr[0],tr[2],tr[1]][q//3],.3),t+h(.012),.40,-.15)
            if q==0:dry.put(note('bass',r,.5),t,.8)
        if m=='tense':
            if q%2==0:dry.put(note('cellosp',r+12 if r<36 else r,.5*ac+.2),t,.55)
            if q in(0,3):perc.put(hit('Percussion/BDrumNewhit_v2*.wav',.5,1.2,q),t,.5)
        if m=='drive':
            dry.put(note('cellosp',(r if r>=36 else r+12)+[0,0,12,0,7,0,12,7][q],.4*ac+.2),t+h(.005),.55,.12);dry.put(note('vlasp',tr[[0,1,2,1,0,2,1,2][q]],.35*ac+.15),t+h(),.38,-.3)
            if q in(0,4):dry.put(note('bass',r,.7),t,1.)
        if m in('light','drive'):
            perc.put(hit("VSCO 1 Percussion/varWood/Camo's Shaker/shake*.wav",.09+.06*(q%2),.22,int(g.integers(8))),t+h(.004),.5,.45)
            if m=='drive' and q in(0,5):perc.put(hit('Percussion/Tumba-HitN_v2*.wav',.4,.6,q),t+h(.004),.5,-.15)
            if q in(2,6):perc.put(hit('Percussion/Conga-HitN_v2*.wav',.26,.5,q),t+h(.004),.38,.2)
        if q==0:
            d=min(4*B,max(.4,end-t))
            if m in('warm','drive','light','dark'):
                for i,n in enumerate(tr):pad.put(note(['cellosus','vlasus','vlasus'][i],n-(12 if i==0 else 0),.35,d,.5),t-.03,{'warm':.34,'drive':.26,'light':.17,'dark':.28}[m],[-.4,.1,.4][i])
            if m=='tense':
                for n,i,q_ in((tr[0]-12,'cellotr',-.3),(tr[1],'vlatr',.1),(tr[2],'vlntr',.4)):pad.put(note(i,n,.55,d,.3),t,.32,q_)
            if m=='warm' or(m=='drive' and b-base>1):
                for a,l,n in MEL[cn]:
                    if t+a*B<end-.1:pad.put(note('vlnsus' if seed%2 or m=='drive' else 'flute',n+K,.4,min(l*B*1.04,end-t-a*B+.2),.16),t+a*B+h(),.28,.3)
for n,i,q in((41,'cellosus',-.3),(60,'vlasus',0),(69,'vlnsus',.3),(77,'vlnsus',.4)):pad.put(note(i,n+K,.5,.9,.6),end,.36,q)
for i,n in enumerate((53,57,60,65,69,72,77)):dry.put(note('harp',n+K,.6),end+i*.035,.42,.1*i-.3)
dry.put(note('bass',41+K,.7),end,1.)
nz=lambda d:g.standard_normal((int(d*SR),2))
def whoosh(a,v=.24):
    d=.5;t=np.arange(int(d*SR))/SR;x=filt(nz(d),350,3200,1);x/=x.std();fx.put(x*(np.sin(np.pi*t/d)**3)[:,None]*.1,a-.1,v)
boom=lambda a,v=.7:fx.put(hit('Percussion/BDrumNewhit_v5*.wav',1,2.),a,v)
tick=lambda a,v=.3,n=77:fx.put(note('marimba',n+K,.5),a,v)
for t in p['shots'][1:]:whoosh(t+.25)
for t in p['labels']:fx.put(note('glock',84+K,.5),t,.26,.15);boom(t,.32)
for t,d in p['nums']:
    tick(t,.4,81)
    for i in range(int(d/.07)):tick(t+i*.07,.10,72+[0,2,4,7,9][i%5])
    boom(t+d,.4)
for i,(t,k) in enumerate(p['fx']):
    if k=='pop':tick(t+.08,.28,72+[0,4,7,9][i%4])
    elif k=='door':fx.put(hit('Percussion/LogDrumLo_MedM_v2_rr1_Sum.wav',.7,.6),t,.4);whoosh(t,.2)
    elif k=='click':fx.put(hit('Percussion/Claves1_Hit_v2*.wav',.3,.1,i),t,.4)
    elif k=='crash':boom(t,1.);fx.put(hit('Percussion/cymbal-crash1_mp_rr1.wav',.5,1.6),t,.4)
for t in p['shake']:boom(t,.9)
for t,k in p['snd']:
    if k=='boom':boom(t,.9)
    elif k=='swell':
        x=hit('Percussion/susCymb1-cresc-Short_v1.wav',1);q=int(np.argmax(filt(np.abs(x).mean(1),None,20)));fx.put(x[:q+int(.4*SR)]*np.r_[np.ones(q),np.linspace(1,0,int(.4*SR))**2][:len(x[:q+int(.4*SR)]),None],t-q/SR,.42)
    elif k=='gong':fx.put(hit('VSCO 1 Percussion/varMetal/Gong/gong_hit_mf.wav',1,3.),t,.45)
    elif k=='slam':fx.put(hit('Percussion/LogDrumLo_MedM_v2_rr1_Sum.wav',1,.8),t,.6);boom(t,.6)
    elif k=='ding':fx.put(note('glock',89+K,.6),t,.3)
    elif k=='harp':
        for i,n in enumerate((65,69,72,77,81)):fx.put(note('harp',n+K,.6),t+i*.05,.38)
    elif k=='tick':
        for i in range(6):fx.put(hit('Percussion/Claves1_Hit_v1*.wav',.25,.08,i),t+i*.5,.4)
    elif k=='cheer':
        d=2.2;tt=np.arange(int(d*SR))/SR;x=filt(nz(d),500,2600,1);x/=x.std();fx.put(x*(np.minimum(1,tt/.4)*np.exp(-tt*1.1))[:,None]*.1,t,.30)
fx.put(note('glock',89+K,.5),p['fol']+.1,.2);tick(p['send'],.4,84);boom(p['send'],.4)
cut=lambda s:s.b[:N]
music=hall(cut(dry),.20)+hall(cut(perc),.12)+hall(cut(pad),.30);music=filt(music,45,14500,1);music=music-.35*filt(music,None,220,1)+.5*filt(music,3500,None,1);f=filt(hall(cut(fx),.10),32,15000,1)
tmp=f'tmp/{slug}_v.wav'
subprocess.run(['ffmpeg','-y','-v','error','-i',A+slug+'.mp3','-af','highpass=f=70,bass=g=-3.5:f=170,equalizer=f=330:t=q:w=1:g=-2,equalizer=f=2600:t=q:w=.7:g=3,treble=g=2.5:f=6500,acompressor=threshold=-22dB:ratio=2.2:attack=12:release=160:knee=6,deesser=i=0.25','-ar',str(SR),'-ac','1',tmp],check=True)
v=sf.read(tmp)[0];v=np.pad(v,(0,max(0,N-len(v))))[:N];act=np.abs(v)>.02;rms=lambda x:np.sqrt((x**2).mean());v*=.1/rms(v[act])
e=filt(np.abs(v),None,2.2,1);duck=1-.42*np.clip(e/.05,0,1);music*=.1*10**(-13/20)/rms(music.mean(1));music*=duck[:,None];f*=.6*(.6+.4*duck[:,None])
room=hall(np.stack([v,v],1),.018,.4);mix=room+music+f;q=int(.3*SR);fo=np.ones(N);fo[-q:]=np.linspace(1,0,q);mix*=fo[:,None];mix*=.5/np.abs(mix).max()
raw=f'tmp/{slug}_r.wav';sf.write(raw,mix,SR,subtype='PCM_24')
m=subprocess.run(['ffmpeg','-hide_banner','-i',raw,'-af','loudnorm=I=-14:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(m[m.rindex('{'):m.rindex('}')+1])
subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-af',f"volume={-14-float(j['input_i'])}dB,alimiter=limit=0.82:attack=4:release=80:level=false",'-ar','48000',f'tmp/{slug}.wav'],check=True)
print(slug,'voice over bed %.1f dB'%(20*np.log10(rms(room[act])/rms((music+f)[act]))),flush=True)
