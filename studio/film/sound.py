import numpy as np,soundfile as sf,json,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;D=60.;N=int(D*SR);rng=np.random.default_rng(5);T=np.arange(N)/SR
S=dict(s01=0,s02=3,s03=5,s04=8,s05=11,s06=13.5,s07=16,s08=19,s09=22,s10=25,s11=27,s12=30,s13=34,s14=37,s15=39,s16=42,s17=48,s18=50,s19=53,s20=57)
def bp(x,lo=None,hi=None,o=2):
    if lo and hi:q=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo:q=butter(o,lo,'high',fs=SR,output='sos')
    else:q=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(q,x)
def put(b,x,at,g=1,pan=0):
    i=int(at*SR);
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:b[i:i+n,0]+=x[:n]*g*np.sqrt(.5*(1-pan))*1.41;b[i:i+n,1]+=x[:n]*g*np.sqrt(.5*(1+pan))*1.41
def nz(s):return rng.standard_normal(int(s*SR))
def tt(s):return np.arange(int(s*SR))/SR
def auto(pts):p=np.array(pts,float);return np.interp(T,p[:,0],p[:,1])
fx=np.zeros((N,2));mu=np.zeros((N,2));vo=np.zeros((N,2))
# ---- voice
subprocess.run('ffmpeg -y -v error -i vo_raw.mp3 -ar 48000 -ac 1 vo_raw.wav',shell=True);r,_=sf.read('vo_raw.wav');off=0
LN=[(.10,2.66,.45,'This heart has sixty seconds'),(2.72,3.72,22.5,'One road.'),(3.78,4.84,23.6,'One bridge.'),(4.90,6.56,25.15,'And the storm got there first.'),(6.60,7.62,31.3,"Don't look back!"),(7.66,8.45,41.15,'Jump!'),(8.50,9.52,57.05,'One second left.')]
cap=[]
for a,b,at,tx in LN:
    x=r[int(a*SR):int(b*SR)].copy();k=int(.012*SR);x[:k]*=np.linspace(0,1,k);x[-k*3:]*=np.linspace(1,0,k*3);x=bp(x,70);x=np.tanh(x/np.abs(x).max()*1.9)/np.tanh(1.9);x=x+bp(x,2500)*.25;x*=.85/np.abs(x).max();put(vo,x,at);cap.append([at,at+len(x)/SR,tx])
json.dump(cap,open('vo.json','w'))
# ---- rain, wind, sea
rain=bp(nz(D),900,9000);rain2=bp(nz(D),900,9000);lv=auto([(0,.03),(3,.02),(5,.09),(8,.10),(19,.06),(22,.12),(27,.13),(37,.13),(37.01,.04),(39,.04),(39.01,.12),(42,.12),(42.2,.05),(48,.05),(48.1,.13),(53,.1),(57,.06),(57.2,.01),(60,0)])
fx[:,0]+=rain*lv;fx[:,1]+=rain2*lv
w=bp(nz(D),120,620)*(1+.5*np.sin(T*1.3)+.3*np.sin(T*3.1));wl=auto([(0,0),(8,.03),(8.1,.16),(16,.18),(19,.04),(22,.10),(25,.22),(37,.24),(37.01,.03),(39,.2),(42,.16),(43,.34),(47,.30),(48,.2),(50,.12),(53,.02),(60,0)]);fx+=(w*wl)[:,None]*np.array([1,.9])
# ---- engine: rev curve -> harmonics, exhaust rasp
rp=[(0,900),(5,1100),(5.3,1100),(5.45,5200),(5.62,3000),(5.75,7000),(6.3,7600),(6.7,8300)]
def gear(t0,t1,lo,hi,per):
    t=t0;o=[]
    while t<t1:e=min(t+per,t1);o+=[(t,lo),(e-.05,lo+(hi-lo)*(1 if e<t1 else (e-t)/per))];t=e;lo=min(hi-1500,lo+350)
    return o
rp+=gear(6.75,8,4600,8300,.62)+gear(8.02,16,5200,8900,1.25)+[(16.02,8700),(17.2,8800),(17.4,5200),(17.8,7000),(18.95,3600),(19,1500),(22,1300)]+gear(22.05,37,5600,9000,1.5)+[(37.02,7000),(39,7400)]+gear(39.02,41.9,6800,9300,1.5)+[(42,9300),(42.4,8600),(43.5,3200),(47.6,2900),(48.1,3000),(48.25,8800)]+gear(48.5,50,5600,8600,.8)+[(50.1,6800),(50.8,4200),(51.2,6200),(52.4,2200),(53,1100),(55,900),(60,900)]
rpm=auto(rp)*(1+.006*bp(nz(D),None,18)*8);ph=2*np.pi*np.cumsum(rpm/60)/SR
eng=sum(a*np.sin(k*ph+p) for k,a,p in((.5,.35,0),(1,.55,.4),(1.5,.4,1.1),(2,.75,.2),(2.5,.45,2),(3,.65,.9),(4,.6,1.7),(5,.35,.3),(6,.4,2.2),(8,.25,1),(10,.15,.5)))
eng=np.tanh(eng*1.3)+.35*bp(nz(D),300,3500)*(.5+.5*np.sin(2*ph))**2;eng=bp(eng,55)-.0;hi=bp(eng,1200)*(rpm/9000)**2*.9;eng=bp(eng,None,2600)+hi
el=auto([(0,.0),(3,.03),(4.9,.05),(5,.16),(5.4,.34),(8,.34),(8.01,.30),(11,.34),(16,.34),(18.95,.34),(19.0,.05),(22,.05),(22.05,.14),(25,.18),(25.01,.36),(37,.34),(37.01,.09),(39,.09),(39.01,.34),(42,.38),(42.5,.12),(43.2,.03),(48,.03),(48.2,.36),(50,.32),(52.6,.2),(53.2,.05),(55,.0),(60,0)])
pan=auto([(0,0),(8,-.5),(9.5,.1),(11,.4),(13.5,0),(22,-.4),(25,.2),(27,0),(34,-.3),(37,0),(60,0)])*.5
fx[:,0]+=eng*el*(1-pan);fx[:,1]+=eng*el*(1+pan)
# turbo hiss at the gear changes, tyre screech
for t in(6.72,9.25,10.5,11.75,13.0,14.25,17.3,23.5,26.6,28.1,29.6,31.2,32.7,34.2,40.5,49.3):
    x=bp(nz(.4),2500,9000)*np.exp(-tt(.4)*9)*.16;put(fx,x,t,1,rng.uniform(-.4,.4))
def screech(at,d,g,f0=1050,pan=0):
    t=tt(d);f=f0*(1+.10*np.sin(t*9)+.05*np.sin(t*31))-160*t/d;p=2*np.pi*np.cumsum(f)/SR;x=(np.sin(p)+.6*np.sin(2.02*p)+.35*np.sin(3.1*p))*(.6+.4*bp(nz(d),None,40)*4)+bp(nz(d),700,3200)*.9;e=np.minimum(1,t/.05)*np.minimum(1,(d-t)/.25);put(fx,bp(np.tanh(x),500,5500)*e,at,g,pan)
screech(5.42,1.5,.17);screech(12.3,.5,.09,1300,.4);screech(14.6,.55,.09,1200,-.4);screech(17.5,1.45,.17,980);screech(50.1,2.3,.19,1000,-.1);screech(48.35,.6,.12,1150);screech(32.0,.45,.07,1250)
# slowed screech for the slide
t=tt(3);x=bp(np.tanh(np.sin(2*np.pi*np.cumsum(260+40*np.sin(t*4))/SR)*2+nz(3)*.6),120,1600)*np.minimum(1,t/.3)*np.minimum(1,(3-t)/.4);put(fx,x,19,.12)
# passing traffic, truck horn
def whoosh(at,d,g,lo=200,hi=3000,pan0=-.8,pan1=.8):
    n=int(d*SR);u=np.linspace(0,1,n);x=nz(d);x=bp(x,lo,hi)*np.exp(-((u-.55)/.2)**2);p=pan0+(pan1-pan0)*u;i=int(at*SR);m=min(n,N-i);fx[i:i+m,0]+=(x*(1-p)*g)[:m];fx[i:i+m,1]+=(x*(1+p)*g)[:m]
for at in(11.5,12.1,12.9,13.6,14.1,14.5,15.0,15.4,15.8):sd=rng.choice([-1,1]);whoosh(at-.25,.5,.32,180,2200,.1*sd,.9*sd)
t=tt(2.0);f=1-.05*np.minimum(1,np.maximum(0,(t-1.3)*3));p=2*np.pi*np.cumsum(f)/SR;h=sum(np.sign(np.sin(p*q))*.3+np.sin(p*q)*.6 for q in(277,349,415));put(fx,bp(h,180,3200)*np.minimum(1,t/.05)*np.minimum(1,(2-t)/.3),16.9,.13,-.1)
# impacts
def boom(at,g=1,f0=95,f1=32,d=1.6):
    t=tt(d);x=np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*9))/SR)*np.exp(-t*2.6)+bp(nz(d),None,900)*np.exp(-t*12)*1.2;put(fx,np.tanh(x*1.5),at,g*.6)
def crash(at,g=1,d=1.4,pan=0):
    t=tt(d);x=bp(nz(d),60,1800)*np.exp(-t*4);
    for _ in range(18):q=rng.uniform(0,d*.7);k=int(q*SR);y=bp(nz(.18),150,rng.uniform(800,4500))*np.exp(-tt(.18)*rng.uniform(18,50));x[k:k+len(y)]+=y[:len(x)-k]*rng.uniform(.4,1.6)
    put(fx,np.tanh(x*1.2),at,g*.42,pan)
def thunder(at,g=1):
    d=4.;t=tt(d);x=bp(nz(d),None,240)*4*np.exp(-t*.9)*(1+.6*np.sin(t*7+np.sin(t*3)*3))+bp(nz(d),400,6000)*np.exp(-t*16)*2.2;put(fx,np.tanh(x*.8),at,g*.5,rng.uniform(-.4,.4))
for at,g in((22.92,1.1),(24.17,1),(27.17,.9),(32.1,.8),(35.25,.9),(40.67,1),(43.95,.8),(46.2,.7),(48.12,.6)):thunder(at,g)
for at in np.arange(27.2,37,.42):crash(at+rng.uniform(-.08,.08),rng.uniform(.5,.95),1.4,rng.uniform(-.6,.6))
def groan(at,d,g,f=70):t=tt(d);x=np.tanh(sum(np.sin(2*np.pi*np.cumsum(f*k*(1+.12*np.sin(t*2.1+k)))/SR)/k for k in(1,2.76,5.4,8.9))*2)*np.sin(np.pi*t/d)**1.5;put(fx,x,at,g)
groan(26.0,2.4,.22);groan(33.5,3,.16,58);groan(39.5,2.6,.2,64);groan(43,4,.10,48)
boom(27.05,1.2);boom(42.02,1.3,120,28,2.4);boom(48.18,1.7,130,30,1.8);crash(48.18,1.5,1.2);boom(18.98,1.1,110,26,2.2);boom(22.0,1.0);boom(57.0,.7,60,28,2)
for at in np.arange(17.2,19,.07):put(fx,bp(nz(.05),3000,12000)*np.exp(-tt(.05)*70),at+rng.uniform(0,.05),rng.uniform(.03,.12),rng.uniform(-.7,.7))
for at in np.concatenate([np.arange(48.2,49.3,.03),np.arange(19.1,21.8,.08)]):put(fx,bp(nz(.05),2500,11000)*np.exp(-tt(.05)*60),at+rng.uniform(0,.03),rng.uniform(.03,.14),rng.uniform(-.7,.7))
# whooshes into the cuts and slow motion ramps
for k in('s03','s05','s06','s07','s10','s12','s13','s15','s18'):whoosh(S[k]-.28,.5,.34,250,4500,-.6,.6)
def ramp(at,d,up=True,g=.2):
    t=tt(d);u=t/d if up else 1-t/d;x=np.sin(2*np.pi*np.cumsum(80+900*u**2.5)/SR)*.5+bp(nz(d),500,7000)*.8;put(fx,x*u**2.2,at,g)
ramp(18.1,.9,True,.22);ramp(19,.7,False,.2);ramp(21.4,.6,True,.2);ramp(39.6,2.4,True,.3);ramp(42,1.0,False,.24);ramp(47,1.0,True,.26);ramp(6.9,1.1,True,.2);ramp(25.9,1.1,True,.2)
# lift fans and thrusters open over the gap
t=tt(6.0);sp=np.interp(t,[0,.3,1.3,5.4,6],[0,.1,1,1,.3]);p=2*np.pi*np.cumsum(40+170*sp)/SR;x=(np.sin(p)+.6*np.sin(2*p+1)+.5*np.sin(5*p)+.3*np.sin(9*p))*sp*.5+bp(nz(6),300,2600)*sp*(.6+.4*np.sin(p))*.9;put(fx,bp(np.tanh(x),60,5200)*np.minimum(1,t/.2)*np.minimum(1,(6-t)/.4),42.2,.17)
for at in(42.3,42.42,42.9):put(fx,bp(nz(.12),400,3500)*np.exp(-tt(.12)*40),at,.4)
# heartbeat
def beat(at,g=1):
    for o,q in((0,1),(.2,.62)):t=tt(.32);put(fx,np.tanh((np.sin(2*np.pi*np.cumsum(38+48*np.exp(-t*26))/SR)*np.exp(-t*11)+bp(nz(.32),None,180)*np.exp(-t*30)*2)*1.6),at+o,g*q*.62)
for at in(.06,.69,1.31,1.94,2.56,3.2,3.85,4.45):beat(at,.9)
for at in(19.3,20.1,20.9,21.6):beat(at,.9)
for at in np.arange(37.04,39,.385):beat(at,1.15)
for at in(42.7,43.6,44.5,45.35,46.1,46.8,47.4):beat(at,.95)
beat(58.25,1.5);beat(59.09,1.5)
# monitor: flat tone, then blips
t=tt(1.2);put(fx,np.sin(2*np.pi*880*t)*np.minimum(1,t/.02)*np.minimum(1,(1.2-t)/.02),57.02,.045)
for at in(58.25,59.09):t=tt(.13);put(fx,np.sin(2*np.pi*1046*t)*np.minimum(1,t/.004)*np.minimum(1,(.13-t)/.02),at,.10)
# clock ticks in the last run and the opening
for at in np.concatenate([np.arange(1,5),np.arange(50.0,57,.5)]):put(fx,bp(nz(.03),2200,7000)*np.exp(-tt(.03)*160),at,.22)
# doors, running steps
for at in np.arange(53.1,56.9,.183*1):put(fx,bp(nz(.09),120,1600)*np.exp(-tt(.09)*45),at,.16*np.interp(at,[53,57],[1,.35]))
# ---- score, D minor, 150 bpm
B=60/150.;hz=lambda m:440*2**((m-69)/12)
def saw(f,d,det=.004):t=tt(d);return sum(2*((f*(1+q)*t+p)%1)-1 for q,p in((-det,.1),(0,.4),(det,.7)))/3
def braam(at,m,g=1,d=2.4):
    t=tt(d);x=sum(saw(hz(m+k),d,.006)*a for k,a in((-12,1),(0,.9),(7,.5),(12,.35)));q=np.exp(-t*1.1);lo=bp(x,None,500);hi_=bp(x,500,2600)*np.exp(-t*3);put(mu,np.tanh((lo+hi_)*1.8)*q*np.minimum(1,t/.02),at,g*.34)
kick=lambda:np.tanh((np.sin(2*np.pi*np.cumsum(46+130*np.exp(-tt(.42)*30))/SR)*np.exp(-tt(.42)*8)+bp(nz(.42),2000)*np.exp(-tt(.42)*160)*.4)*1.8)
def tom(f):t=tt(.7);return np.tanh((np.sin(2*np.pi*np.cumsum(f*(1+.6*np.exp(-t*18)))/SR)+bp(nz(.7),100,1500)*.5*np.exp(-t*20))*np.exp(-t*6)*1.6)
snare=lambda:(bp(nz(.28),900,9000)*np.exp(-tt(.28)*17)+np.sin(2*np.pi*190*tt(.28))*np.exp(-tt(.28)*22)*.8)
prog=[(38,[0,3,7]),(34,[0,4,7]),(41,[0,4,7]),(36,[0,4,7])]
def section(t0,t1,inten,start=0):
    n=int(round((t1-t0)/B*4))
    for i in range(n):
        at=t0+i*B/4;bar=(i//16+start)%4;root,ch=prog[bar];s=i%16
        if s in(0,6,10) or(inten>1 and s in(3,13)):put(mu,kick(),at,.5)
        if s in(4,12):put(mu,snare(),at,.24*min(1,inten))
        if inten>1 and s in(8,11,14):put(mu,tom([92,78,64][(8,11,14).index(s)]),at,.3,[-.4,0,.4][(8,11,14).index(s)])
        pat=[0,12,7,12,0,12,3,12,0,12,7,12,3,12,7,15][s];m=root+12+(pat if pat not in(3,15) else (3 if ch[1]==3 else 4)+(12 if pat==15 else 0));d=B/4*.95;tq=tt(d);x=bp(saw(hz(m),d),90,1100+1500*(s%4==0)+600*inten)*np.exp(-tq*9);put(mu,x,at,.30*(1.25 if s%4==0 else .9),(-1)**i*.25)
        if s%8==0:d=B*2;put(mu,bp(np.tanh(saw(hz(root),d)*2),None,260)*np.minimum(1,tt(d)/.01)*np.minimum(1,(d-tt(d))/.05),at,.26)
        if s%2==0:put(mu,bp(nz(.05),7000)*np.exp(-tt(.05)*70),at,.10,.3)
        if s==0:
            d=B*4;tq=tt(d)
            for k in ch:put(mu,bp(saw(hz(root+24+k),d,.007),200,2400)*np.minimum(1,tq/.12)*np.minimum(1,(d-tq)/.1),at,.075*inten,(k-3)*.12)
def pad(t0,t1,notes,g=.05,hi=900):
    d=t1-t0;t=tt(d);e=np.minimum(1,t/1.0)*np.minimum(1,(d-t)/.5)
    for i,m in enumerate(notes):put(mu,bp(saw(hz(m),d,.005),None,hi)*e*(1+.2*np.sin(t*3+i)),t0,g,(i/(len(notes)-1)-.5) if len(notes)>1 else 0)
pad(0,5.1,[26,38,45,50],.10,420);pad(3,5.2,[62,65],.04,1500);braam(0,38,.75,3);braam(5.0,38,.7)
section(8,17.6,1.0);braam(8,38,.9);braam(11,34,.6);braam(16,41,.7)
pad(19,22.1,[26,38,50,57,62],.07,700);braam(18.98,26,.8,3)
braam(22,38,1.1,3);pad(22,27,[38,45,50,53],.08,900);section(25.4,27,.8,3);braam(27,34,1.1)
section(27,36.6,1.45);braam(30.2,38,.8);braam(33.4,41,.8)
pad(37,39.2,[38,50,53,57],.07,800);section(39,41.8,1.45,2)
pad(42.1,48.1,[38,50,57,62,65,69],.085,1900);pad(44.5,48.1,[74,77],.045,2600)
braam(48.15,38,1.2,3);section(48.2,52.9,1.5);braam(50,34,.7)
pad(52.6,57.1,[38,50,53,57,62],.09,1300);braam(53,34,.7,3)
pad(58.2,60,[38,50,54,57,62,66,74],.12,3000);braam(58.25,38,.55,1.7)
# ---- space, ducking, master
ir=rng.standard_normal((int(1.6*SR),2))*np.exp(-tt(1.6)*3.6)[:,None];ir=np.column_stack([bp(ir[:,i],250,5200) for i in(0,1)]);ir/=np.sqrt((ir**2).sum(0))
wet=lambda b,g:b+g*np.column_stack([fftconvolve(b[:,i],ir[:,i])[:N] for i in(0,1)])
mu=wet(mu,.22);fx=wet(fx,.12);vo=wet(vo,.10)
env=np.maximum.reduce([bp(np.abs(vo[:,0]),None,6)*3,np.zeros(N)]);duck=1/(1+2.6*np.clip(env,0,.5));duck=np.interp(T,T[::480],np.minimum.accumulate(duck[::480][None],0)[0])
mix=mu*.80*duck[:,None]+fx*.82*duck[:,None]+vo*1.15
mix=np.column_stack([bp(mix[:,i],28) for i in(0,1)]);f=np.ones(N);k=int(.25*SR);f[-k:]=np.linspace(1,0,k);mix*=f[:,None];mix=np.tanh(mix*.9)
for nme,b in(('mu',mu),('fx',fx),('vo',vo)):print(nme,round(20*np.log10(np.sqrt((b**2).mean())+1e-9),1))
sf.write('mix_raw.wav',mix,SR)
subprocess.run('ffmpeg -y -v error -i mix_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 mix.wav',shell=True)
