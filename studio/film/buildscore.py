"""Car build soundtrack: original score, real recorded instruments (VSCO 2 CE, CC0). 120 bpm, 40 s, D minor.
Roland (30 Dec 2026) liked the driving percussion bed of a reference reel. Only the tempo and energy are shared: no audio or melody is taken from it."""
import sys,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/autopilot/studio/cutaway')
from orchestra import note,hit,Bus,hall,filt,SR
EV=json.load(open('/home/claude/film/build_ev.json'));D=40;mu=Bus(D);dr=Bus(D);fx=Bus(D);rng=np.random.default_rng(4)
P='Percussion/';S=.125
bd=lambda v,i:hit(f'{P}BDrumNewhit_v{v}_rr*_Sum.wav',1,1.4,i);con=lambda v,i:hit(f'{P}Conga-HitN_v{v}_rr*_Sum.wav',1,.5,i);qu=lambda v,i:hit(f'{P}Quinto-HitN_v{v}_rr*_Sum.wav',1,.4,i)
log=lambda v,i:hit(f'{P}LogDrumLo_MedM_v{v}_rr*_Sum.wav',1,.5,i);sn=lambda v,i:hit(f'{P}Snare2-HitSN_v{v}_rr*_Sum.wav',1,.5,i)
brk=lambda t:16.95<=t<18.45 or 32.95<=t<34.45
roots=[38,34,41,36];chords=[(0,3,7),(0,4,7),(0,4,7),(0,4,7)]
for i in range(int(38.6/S)):
    t=i*S;s=i%16;b=(i//16);r=roots[b%4]
    if brk(t):continue
    L=0 if t<2 else 1 if t<7.9 else 2 if t<17 else 3 if t<33 else 4
    h=rng.uniform(-.004,.004);acc=s in(0,3,6,8,11,14)
    # low strings motor
    if L>=0:mu.put(note('cellosp',r+12+(0 if s%8!=6 else 7),.85 if s%4==0 else .5,.14),t+h+.004,.9 if L else .5,-.25)
    if L>=2 and s%2==0:mu.put(note('vlasp',r+24+[0,7,0,3 if r==38 else 4,0,7,12,7][s//2],.6,.15),t+h+.004,.55,.25)
    if L>=3:mu.put(note('vlnsp',r+36+[0,7,12,7][s%4],.75 if acc else .4,.12),t+h+.004,.34 if L==3 else .45,.4)
    if s%8==0:mu.put(note('bass',r,.8),t,1.0,0)
    # drums
    if s==0 or(L>=1 and s==8)or(L>=2 and s in(6,14))or(L>=4 and s==11):dr.put(bd(7 if s==0 else 5,i),max(0,t),1.5 if s==0 else 1.0,0)
    if L>=1 and acc:dr.put(con(3 if s in(0,8) else 2,i),t+h,.62,-.35)
    if L>=2 and not acc:dr.put(qu(2 if s%2 else 1,i),t+h,.34,.4)
    if L>=2 and s in(4,12):dr.put(log(3,i),t,.6,.1);dr.put(sn(7 if L>=3 else 5,i),t,.5 if L>=3 else .32,.08)
    if L>=3 and s in(13,15):dr.put(sn(3,i),t,.22,.08)
    if s==0 and L>=1:
        long=min(2.,38.6-t)
        for k,c in enumerate(chords[b%4]):mu.put(note('cellosus',r+12+c,.5,long,.3),t,.30+.05*L,(k-1)*.3)
        if L>=3:
            mu.put(note('horn',r+24+(7 if b%2 else 12) if r<40 else r+12+7,.7,long,.35),t,.5,-.15);mu.put(note('vlnsus',r+36+chords[b%4][1],.6,long,.35),t,.32,.35)
def roll(a,z,g):  # snare + drum rolls into the two drops
    n=int((z-a)/S*2)
    for i in range(n):
        u=i/n;t=a+(z-a)*u;dr.put(sn(1 if u<.4 else 5 if u<.75 else 7,i),t,g*(.1+u*u),.05)
        if i%4==0:dr.put(bd(3 if u<.6 else 6,i),t,g*(.5+u))
    x=note('cellotr',50,.7,z-a,.05);q=min(len(x),int((z-a)*SR));x[:q]*=np.linspace(.1,1,q)[:,None];mu.put(x,a,1.0);x=note('vlntr',74,.7,z-a,.05);q=min(len(x),int((z-a)*SR));x[:q]*=np.linspace(.05,1,q)[:,None];mu.put(x,a,.7,.3)
roll(16.95,18.4,.6);roll(32.95,34.4,.7)
for t in(18.45,34.45):
    for k in range(2):dr.put(bd(7,k),t+.0*k,1.5)
    for m in(26,38,45,50):mu.put(note('horn' if m>40 else 'basssus',m,.95,1.6,.6),t,.9)
for m in(26,38,45,50,53,57,62):mu.put(note('horn' if 44<m<58 else 'cellosus' if m<44 else 'vlnsus',m,.9,.9,.9),38.6,.7)
for k in(0,1):dr.put(bd(7,k),38.6,1.5)
# every part that lands: air whoosh + real metal and wood
for i,(t0,w) in enumerate(EV):
    p=rng.uniform(-.5,.5);d=.3+.2*w;n=int(d*SR);u=np.linspace(0,1,n);z=filt(rng.standard_normal((n,2)),500,3200)*(np.sin(np.pi*u**1.6)**2)[:,None];fx.put(z,t0-d,.10+.05*w,p)
    v=3 if w>=.8 else 2 if w>=.4 else 1
    fx.put(hit(f'{P}BrakeDrum1_Hammer_v{v}_Sum.wav',1,.45),t0,.30+.25*min(1.2,w),p*.5);fx.put(log(v,i),t0,.3+.3*w,p*.4)
    if w>=.6:fx.put(hit(f'{P}Anvil_Hit1_v{min(3,v)}_Sum.wav',1,.9),t0,.16+.08*w,p*.4);fx.put(bd(6,i),t0,.9)
    fx.put(hit(f'{P}Ratchet1-Crank_v1_rr*_Sum.wav',1,.12,i),t0+.06,.16,p)
n=int(4.6*SR);u=np.arange(n)/SR;z=filt(rng.standard_normal((n,2)),90,900)*(np.interp(u,[0,1,3.6,4.6],[0,1,.8,0])*(.75+.25*np.sin(2*np.pi*13*u)))[:,None];fx.put(z,34.4,.16)
N=mu.N;m=hall(mu.b,.28,1.7);dd=hall(dr.b,.16,1.1);f=hall(fx.b,.16,1.0)
rms=lambda x:np.sqrt((x[:N]**2).mean());m/=rms(m);dd/=rms(dd);f/=rms(f)
x=(m*.80+dd*.95+f*.62)[:N];x=filt(x,30);k=int(.5*SR);x[-k:]*=np.linspace(1,0,k)[:,None]**1.3
x=np.tanh(x/np.percentile(np.abs(x),99.7)*1.1);o=sys.argv[1];sf.write(o+'.raw.wav',x,SR)
subprocess.run(['ffmpeg','-y','-v','error','-i',o+'.raw.wav','-af','treble=g=4:f=4500,loudnorm=I=-14:TP=-2:LRA=9,aresample=192000,alimiter=limit=0.79:level=false,aresample=48000','-ar','48000',o],check=True)
