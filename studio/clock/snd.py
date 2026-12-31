import sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/autopilot/studio/cutaway')
from orchestra import note,hit,Bus,hall,filt,SR
D=29.2;g=np.random.default_rng(5);mu,dr,fx=Bus(D),Bus(D),Bus(D);P='Percussion/'
T=dict(wide=2.36,syd=4.62,tok=6.68,lag=8.74,ny=11.08,globe=13.42,buy=15.36,all=16.84,breathe=18.86,late=21.58,ff=22.55,yours=24.02,end=25.7);ST=[0,22.98,23.5,24.06]
bd=lambda v,i=0,c=1.4:hit(f'{P}BDrumNewhit_v{v}_rr*_Sum.wav',1,c,i);tk=lambda i:hit(f'{P}Claves1_Hit_v{1+i%2}*.wav',.5,.08,i)
con=lambda v,i:hit(f'{P}Conga-HitN_v{v}*.wav',1,.45,i);sh=lambda i:hit("VSCO 1 Percussion/varWood/Camo's Shaker/shake*.wav",.35,.2,i);log=lambda v,i:hit(f'{P}LogDrumLo_MedM_v{v}_rr*_Sum.wav',1,.5,i)
# the ticking clock: one real wood hit a second, a softer one between
for i in range(int(28.4*2)):
    t=i*.5
    if t<.4 or 24<t:continue
    fx.put(tk(i),t,(.55 if i%2==0 else .24)*(1.25 if T['breathe']<t<T['late'] else 1),.12*(-1)**i)
# F major, 120 bpm, 2 s a bar
CH=[(41,[65,69,72]),(36,[64,67,72]),(38,[62,65,69]),(34,[62,65,70])]
def bar(t0,k,L,q0=0,q1=8):
    r,tr=CH[k%4]
    for q in range(q0,q1):
        t=t0+q*.25
        if t>25.45:break
        a=1 if q%4==0 else .7
        arp=[tr[0],tr[1],tr[2],tr[1],tr[0]+12,tr[2],tr[1],tr[2]][q]
        if 'p' in L:mu.put(note('piano',arp,.4*a+.15),t+g.normal(0,.006),.5,-.1)
        if 'm' in L:mu.put(note('marimba',arp+12,.45*a),t,.42,-.4)
        if 'z' in L:mu.put(note('vlasp',arp,.5*a),t,.42,.3)
        if 'b' in L and q in(0,3,6):mu.put(note('bass',r,.8),t,1.,0)
        if 's' in L:mu.put(note('cellosp',r+12+[0,0,12,0,7,0,12,7][q],.6*a+.1),t,.5,-.25)
        if 'v' in L:mu.put(note('vlnsp',arp+12,.55*a),t,.36,.4)
        if 'c' in L:
            dr.put(con(3 if q in(0,3,6) else 1,q),t+g.normal(0,.004),.55 if q in(0,3,6) else .25,-.3);dr.put(sh(q),t,.35,.4)
        if 'k' in L and q in(0,4):dr.put(bd(6,q),t,1.1)
        if 'k' in L and q in(2,6):dr.put(log(3,q),t,.55,.1)
    if 'h' in L:
        for i,n in enumerate(tr):mu.put(note(['cellosus','vlasus','vlnsus'][i],n-(12 if i==0 else 0)+(12 if i==2 else 0),.5,min(2.05,25.5-t0),.35),t0-.03,.32,[-.4,.1,.4][i])
        mu.put(note('horn',tr[0]-0,.6,min(1.95,25.5-t0),.35),t0,.38,-.1)
L=['bskvhc','bskvh','sb','bszh','bszm','bszmc','bskzc','ph','phb','p','p','bskvh','bskvhc','']
for k in range(13):
    t0=k*2.
    if t0>=24:break
    bar(t0,k,L[k])
# arrivals: each city adds its own instrument
for t in(T['syd'],T['tok'],T['lag'],T['ny'],T['wide'],T['globe'],T['breathe'],T['ff']):
    d=.5;x=filt(g.standard_normal((int(d*SR),2)),350,3200,1);x/=x.std();u=np.arange(len(x))/SR/d;fx.put(x*(np.sin(np.pi*u)**3)[:,None]*.1,t-.12,.5);fx.put(bd(5,int(t)),t+.22,.7)
def firework(a,n,span,v,seed):
    r=np.random.default_rng(seed)
    for i in range(n):
        t=a+(r.random()*span if i else 0);p=r.uniform(-.7,.7);dd=1.1;m=int(dd*SR);u=np.arange(m)/SR
        b=filt(r.standard_normal((m,2)),45,420,2)*np.exp(-u*9)[:,None];b/=np.abs(b).max();fx.put(b,t,v*(1 if i==0 else .55),p)
        c=np.zeros((m,2));
        for j in r.integers(int(.12*SR),m-400,46):c[j:j+220]+=r.standard_normal((220,2))*np.exp(-np.arange(220)/36)[:,None]*np.exp(-u[j]*2.6)
        c=filt(c,1800,9000,1);c/=np.abs(c).max();fx.put(c,t,v*.34,p)
def crowd(a,d,v):
    m=int(d*SR);u=np.arange(m)/SR;x=sum(filt(g.standard_normal((m,2)),lo,hi,1)*w for lo,hi,w in((420,900,1),(1100,1900,.7),(2400,3400,.35)));x/=x.std();e=np.minimum(1,u/.35)*np.minimum(1,(d-u)/(d*.6))*(.8+.2*np.sin(2*np.pi*3.1*u+np.sin(2*np.pi*.7*u)*3));fx.put(x*e[:,None]*.1,a,v)
def strike(t,big):
    for k in range(2):fx.put(bd(7,k,2.),t,1.3*big)
    fx.put(hit(f'{P}cymbal-crash1_mp_rr1.wav',.6,2.6),t,.5*big);fx.put(hit('VSCO 1 Percussion/varMetal/Gong/gong_hit_mf.wav',1,2.6),t,.28*big)
    for i,n in enumerate((77,81,84,89)):fx.put(note('glock',n,.6),t+i*.05,.24,.2)
strike(0,1);firework(0,9,2.1,.9,1);crowd(0,2.6,.55);firework(4.75,5,1.6,.6,2);crowd(4.7,2.,.4)
for i,t in enumerate(ST[1:]):strike(t,.7+.18*i);firework(t,5+2*i,1.4,.65+.1*i,10+i)
firework(24.5,14,3.8,.6,30);crowd(23.0,5.6,.55)
x=hit(f'{P}susCymb1-cresc-Short_v1.wav',1);q=int(np.argmax(filt(np.abs(x).mean(1),None,20)))
for t in(22.98,24.06):fx.put(x[:q],t-q/SR,.5)
# final chord run, everything lands together, tail runs into the loop
for k,(t0,c) in enumerate([(24.06,0),(25.06,3),(26.06,1),(27.06,0)]):
    r,tr=CH[c]
    for i,n in enumerate(tr):mu.put(note(['cellosus','vlasus','vlnsus'][i],n+(12 if i==2 else 0),.8,1.02 if k<3 else 1.7,.4),t0,.5,[-.4,.1,.4][i])
    mu.put(note('horn',tr[0],.9,1. if k<3 else 1.7,.4),t0,.7,-.1);mu.put(note('horn',tr[2],.8,1. if k<3 else 1.7,.4),t0,.5,.15);mu.put(note('bass',r,.9),t0,1.2)
    for q in range(4 if k<3 else 2):
        t=t0+q*.25;mu.put(note('vlnsp',tr[q%3]+12,.8),t,.5,.35);mu.put(note('cellosp',r+12,.8),t,.6,-.25);dr.put(bd(6,q),t,1. if q%2==0 else .5);dr.put(con(3,q),t,.55,-.3);dr.put(sh(q),t,.4,.4)
    mu.put(note('harp',tr[1]+12,.7),t0,.5)
strike(27.06,.7)
N=mu.N;m=hall(mu.b,.26,1.7);d_=hall(dr.b,.15,1.1);f=hall(fx.b,.2,1.6)
rms=lambda x:np.sqrt((x[:N]**2).mean());bed=(m/rms(m)*.75+d_/rms(d_)*.6+f/rms(f)*.8)[:N];bed=filt(bed,30);k=int(.35*SR);bed[-k:]*=np.linspace(1,.25,k)[:,None]
subprocess.run('ffmpeg -y -v error -i /home/claude/ny/37f7e8920768433985b0753b20278c13.mp3 -af highpass=f=75,acompressor=threshold=-20dB:ratio=3:attack=6:release=120:makeup=2 -ar 44100 -ac 2 /home/claude/ny/vo.wav',shell=True,check=True)
v,_=sf.read('/home/claude/ny/vo.wav');vv=np.zeros((N,2));vv[:len(v)]=v[:N];e=filt(np.abs(vv).max(1),None,5);e=np.clip(e/(np.percentile(e,92)),0,1)
bed/=np.percentile(np.abs(bed),99.5);vv/=np.percentile(np.abs(vv[:len(v)]),99.5)
x=bed*.62*(1-.66*e)[:,None]+vv*.92;x=np.tanh(x*1.05);sf.write('/home/claude/ny/mix.wav',x,SR)
subprocess.run('ffmpeg -y -v error -i /home/claude/ny/mix.wav -af loudnorm=I=-14:TP=-1.8:LRA=9,aresample=192000,alimiter=limit=0.8:level=false,aresample=48000 -ar 48000 /home/claude/ny/final.wav',shell=True,check=True)
