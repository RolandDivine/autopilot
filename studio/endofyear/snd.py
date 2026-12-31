import sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/autopilot/studio/cutaway')
from orchestra import note,hit,Bus,hall,filt,SR
D=float(sys.argv[2]);g=np.random.default_rng(5);mu,dr,fx=Bus(D),Bus(D),Bus(D);P='Percussion/'
bd=lambda v,i=0,c=1.4:hit(f'{P}BDrumNewhit_v{v}_rr*_Sum.wav',1,c,i);tk=lambda i:hit(f'{P}Claves1_Hit_v{1+i%2}*.wav',.5,.08,i)
con=lambda v,i:hit(f'{P}Conga-HitN_v{v}*.wav',1,.45,i);sh=lambda i:hit("VSCO 1 Percussion/varWood/Camo's Shaker/shake*.wav",.35,.2,i);log=lambda v,i:hit(f'{P}LogDrumLo_MedM_v{v}_rr*_Sum.wav',1,.5,i)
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

def boom(t,v=1):
    fx.put(bd(7,int(t*10)%2,2.),t,v)
def whoosh(t,v=.5):
    d=.5;x=filt(g.standard_normal((int(d*SR),2)),350,3200,1);x/=x.std();u=np.arange(len(x))/SR/d;fx.put(x*(np.sin(np.pi*u)**3)[:,None]*.1,max(0,t-.3),v)
def riser(t,v=.6,f='susCymb1-cresc-Short_v1.wav'):
    x=hit(P+f,1);q=int(np.argmax(filt(np.abs(x).mean(1),None,20)));o=t-q/SR
    if o<0:x=x[int(-o*SR):];q-=int(-o*SR);o=0
    fx.put(x[:q],o,v)
def pad(t,d,tr,v=.4,horn=0):
    for i,n in enumerate(tr):mu.put(note(['cellosus','vlasus','vlnsus'][i],n-(12 if i==0 else 0),.6,d,.35),t,v,[-.4,.1,.4][i])
    if horn:mu.put(note('horn',tr[0],.8,d,.35),t,horn,-.1)
def drive(t0,t1,CH,full):
    k=0;t=t0
    while t<t1-.02:
        q=k%8;r,tr=CH[(k//8)%len(CH)];a=1 if q%4==0 else .7
        mu.put(note('cellosp',r+12+[0,0,12,0,7,0,12,7][q],.7*a+.1),t,.7,-.25);mu.put(note('vlnsp',tr[[0,1,2,1,0,2,1,2][q]]+12,.6*a),t,.4,.4)
        if q in(0,3,6):mu.put(note('bass',r,.85),t,1.)
        if full:
            dr.put(con(3 if q in(0,3,6) else 1,q),t,.55 if q in(0,3,6) else .25,-.3);dr.put(sh(q),t,.35,.4)
            if q in(0,4):dr.put(bd(6,q),t,1.1)
            if q in(2,6):dr.put(log(3,q),t,.6,.1)
        k+=1;t+=.25
F=(41,[65,69,72]);C=(36,[64,67,72]);Dm=(38,[62,65,69]);Bb=(34,[62,65,70]);Am=(33,[60,64,69])
VO=None
if sys.argv[1]=='a':
    for t in(.02,.28,.54):boom(t,.8);whoosh(t+.05,.4)
    boom(1.0,1.2)
    for i in range(9):fx.put(tk(i),i*.25,.4)
    pad(0,2.3,Dm[1],.35);riser(2.28,.45)
    drive(2.3,3.7,[Dm],0);pad(2.3,1.4,Dm[1],.35);riser(3.72,.5);strike(3.72,.8);drive(3.72,6.3,[Bb,C],1);pad(3.72,1.3,Bb[1],.4,.4);pad(5.0,1.35,C[1],.4,.45)
    for t in(4.4,4.95,6.32,8.45,9.25,17.55,18.6,19.44):whoosh(t,.5)
    strike(6.32,.6);drive(6.32,10.1,[F,C],1);pad(6.32,2.,F[1],.45,.6);pad(8.32,1.8,C[1],.45,.6);crowd(6.6,3.7,.75);riser(10.15,.4)
    for t in(10.2,11.25,12.12,13.0):boom(t,1.3)
    pad(10.15,1.95,Dm[1],.5);pad(12.1,2.3,Am[1],.5);mu.put(note('cellosus',38,.8,4.1,.4),10.15,.6);[mu.put(note('piano',n,.5),t,.6) for n,t in((69,10.2),(65,11.25),(64,12.1),(60,13.0))]
    for i in range(20):
        r,tr=[Bb,F,C,Dm][(i//8)%4];mu.put(note('piano',[tr[0],tr[1],tr[2],tr[1],tr[0]+12,tr[2],tr[1],tr[2]][i%8],.42),14.6+i*.25,.75,-.1);
        if i%4==0:fx.put(tk(i),14.6+i*.25,.3)
    pad(16.05,3.4,F[1],.28)
    drive(19.44,22.6,[Bb,C],1);pad(19.44,1.6,Bb[1],.45,.4);pad(21.0,1.6,C[1],.5,.6);riser(22.6,.8)
    for i in range(12):dr.put(bd(5,i),20.2+i*2.45/12,.5+.05*i)
    mu.put(note('piano',65,.5),22.68,.8);mu.put(note('piano',69,.45),22.7,.7);mu.put(note('harp',72,.5),23.9,.7);pad(22.68,2.6,F[1],.22)
    for t in(22.8,23.55,24.3):boom(t,.35)
    E=25.4;riser(E,.7);VO=[(0,9.95,.1),(12.66,16.5,10.2),(16.7,24.5,14.5),(24.6,26.05,22.8),(26.1,28.05,25.0)]
else:
    B=1.0
    for i in range(10):
        t=i*B;strike(t,.45 if i not in(7,8,9) else .15) if i not in(7,8) else boom(t,.5);whoosh(t+.03,.4)
        fx.put(tk(i),t,.7);fx.put(tk(i+1),t+B/2,.35)
        if i in(3,4):crowd(t,1.2,.7)
    drive(0,5*B,[Dm,Bb],1);pad(0,2*B,Dm[1],.4,.4);pad(2*B,B,Bb[1],.4,.4);pad(3*B,2*B,C[1],.45,.6)
    pad(5*B,2*B,Dm[1],.5);mu.put(note('cellosus',38,.8,2*B,.4),5*B,.6)
    for k,n in enumerate((69,65,72,69)):mu.put(note('piano',n,.5),7*B+k*B/2,.9)
    pad(7*B,2*B,Bb[1],.25);pad(9*B,B,C[1],.4,.4);E=10*B+.35;riser(E,.9)
# midnight
strike(E,1.15);firework(E,16,D-E-.6,.75,30);crowd(E,D-E,.75);t=E;k=0
drive(E,D-.6,[F,C],1)
while t<D-1:
    pad(t,2.02,(F,C)[k%2][1],.55,.7);t+=2;k+=1
N=mu.N;m=hall(mu.b,.26,1.7);d_=hall(dr.b,.15,1.1);f=hall(fx.b,.2,1.6)
rms=lambda x:np.sqrt((x[:N]**2).mean());bed=(m/rms(m)*.75+d_/rms(d_)*.55+f/rms(f)*.75)[:N];bed=filt(bed,30);k=int(.5*SR);bed[-k:]*=np.linspace(1,.1,k)[:,None];bed/=np.percentile(np.abs(bed),99.5)
n=sys.argv[1]
if VO:
    subprocess.run('ffmpeg -y -v error -i vo.mp3 -af highpass=f=75,acompressor=threshold=-20dB:ratio=3:attack=6:release=120:makeup=2 -ar 44100 -ac 2 vo.wav',shell=True,check=True)
    v,_=sf.read('vo.wav');vv=np.zeros((N,2))
    for a,b,o in VO:
        s=v[int(a*SR):int(b*SR)].copy();q=int(.02*SR);s[:q]*=np.linspace(0,1,q)[:,None];s[-q:]*=np.linspace(1,0,q)[:,None];i=int(o*SR);vv[i:i+len(s)]+=s[:N-i]
    e=filt(np.abs(vv).max(1),None,5);e=np.clip(e/np.percentile(e,92),0,1);vv/=np.percentile(np.abs(v),99.5);x=bed*.62*(1-.66*e)[:,None]+vv*.92
else:x=bed*.8
x=np.tanh(x*1.05);sf.write(n+'_mix.wav',x,SR)
subprocess.run(f'ffmpeg -y -v error -i {n}_mix.wav -af loudnorm=I=-14:TP=-1.8:LRA=9,aresample=192000,alimiter=limit=0.8:level=false,aresample=48000 -ar 48000 {n}.wav',shell=True,check=True)
