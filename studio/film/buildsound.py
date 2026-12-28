src=open('/home/claude/film/sound.py').read().split('# ---- voice')[0].replace('D=60.','D=40.')
exec(src);import json
EV=json.load(open('build_ev.json'))
def tone(f,d,a=.004,k=8):t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,t/a)*np.exp(-t*k)
for i,(t0,w) in enumerate(EV):
    p=rng.uniform(-.5,.5);d=.34+.25*w;t=tt(d);u=t/d
    sv=np.sin(2*np.pi*np.cumsum(180+520*np.sin(np.pi*u)*(.7+.3*w))/SR)*.5+bp(nz(d),700,3500)*.5;put(fx,sv*np.sin(np.pi*u)**1.5,t0-d,.10+.05*w,p)
    x=np.tanh((np.sin(2*np.pi*np.cumsum((48+90*np.exp(-tt(.5)*28))/(.8+.25*w))/SR)*np.exp(-tt(.5)*(12-4*min(1,w)))+bp(nz(.5),250,2600)*np.exp(-tt(.5)*46)*1.3)*1.6);put(fx,x,t0,.22+.30*min(1.6,w),p*.4)
    put(fx,sum(tone(f*rng.uniform(.98,1.02),.35,.001,18)/(j+1) for j,f in enumerate((1430,2270,3650,5200))),t0,.05+.05*w,p);put(fx,bp(nz(.05),2500,9000)*np.exp(-tt(.05)*90),t0+.07,.10,p)
# power up, fans, lift
t=tt(1.4);u=t/1.4;put(fx,(np.sin(2*np.pi*np.cumsum(60+560*u**2)/SR)+.4*np.sin(4*np.pi*np.cumsum(60+560*u**2)/SR))*u*np.minimum(1,(1.4-t)/.08),32.4,.16)
for a in(33.1,33.35,33.55,33.8):put(fx,bp(nz(.12),1500,8000)*np.exp(-tt(.12)*45),a,.25);
t=tt(5.4);sp=np.interp(t,[0,1.6,4.6,5.4],[.05,1,1,.6]);p=2*np.pi*np.cumsum(38+175*sp)/SR;x=(np.sin(p)+.6*np.sin(2*p+1)+.5*np.sin(5*p)+.3*np.sin(9*p))*sp*.5+bp(nz(5.4),300,2600)*sp*(.6+.4*np.sin(p))*.9;put(fx,bp(np.tanh(x),60,5200)*np.minimum(1,(5.4-t)/.5),34.6,.17)
# music, 120 bpm, cuts land on the beat
B=.5;hz=lambda m:440*2**((m-69)/12)
def saw(f,d,det=.004):t=tt(d);return sum(2*((f*(1+q)*t+p)%1)-1 for q,p in((-det,.1),(0,.4),(det,.7)))/3
kk=np.tanh((np.sin(2*np.pi*np.cumsum(46+130*np.exp(-tt(.4)*30))/SR)*np.exp(-tt(.4)*8)+bp(nz(.4),2000)*np.exp(-tt(.4)*160)*.4)*1.8);sn=bp(nz(.25),900,9000)*np.exp(-tt(.25)*18)
pr=[(41,[0,3,7]),(37,[0,4,7]),(44,[0,4,7]),(39,[0,4,7])]
for i in range(int(40/B*4)):
    at=i*B/4;s=i%16;r_,ch=pr[(i//16)%4];lv=1 if at>=3 else .5;brk=32.4<=at<34.5
    if not brk:
        if s%4==0 and at>=3:put(mu,kk,at,.5)
        if s in(4,12) and at>=7:put(mu,sn,at,.24)
        if s%2==0 and at>=3:put(mu,bp(nz(.05),7000)*np.exp(-tt(.05)*70),at,.09,.3)
        m=r_+12+[0,12,7,12,0,10,7,12][s%8];d=B/4;put(mu,bp(saw(hz(m),d),90,900+1300*(s%4==0)+at*30)*np.exp(-tt(d)*9),at,.24*lv,(-1)**i*.3)
        if s%8==0:d=B*2;put(mu,bp(np.tanh(saw(hz(r_-0),d)*2),None,240)*np.minimum(1,(d-tt(d))/.05),at,.24*lv)
    if s==0:
        d=min(2.0,40-at);q=tt(d)
        for k in ch:put(mu,bp(saw(hz(r_+24+k),d,.007),200,1500+at*40)*np.minimum(1,q/.15)*np.minimum(1,(d-q)/.1),at,.05*lv*(1.5 if at>34 else 1),(k-3)*.12)
def rise(at,d,g):t=tt(d);u=t/d;put(fx,(bp(nz(d),500,7000)*.7+np.sin(2*np.pi*np.cumsum(90+900*u**2.5)/SR)*.4)*u**2.2,at,g)
rise(15.6,1.6,.2);rise(33.0,1.5,.26)
def boom(at,g):t=tt(2);put(fx,np.tanh((np.sin(2*np.pi*np.cumsum(30+70*np.exp(-t*9))/SR)*np.exp(-t*2.4)+bp(nz(2),None,700)*np.exp(-t*12))*1.6),at,g)
boom(18.4,.8);boom(34.5,.7);boom(0,.4)
ir=rng.standard_normal((int(1.4*SR),2))*np.exp(-tt(1.4)*4)[:,None];ir=np.column_stack([bp(ir[:,i],250,5200) for i in(0,1)]);ir/=np.sqrt((ir**2).sum(0))
w=lambda b,g:b+g*np.column_stack([fftconvolve(b[:,i],ir[:,i])[:N] for i in(0,1)])
mix=w(mu,.18)*.75+w(fx,.2)*.95;mix=np.column_stack([bp(mix[:,i],28) for i in(0,1)]);f=np.ones(N);k=int(1.0*SR);f[-k:]=np.linspace(1,0,k)**1.5;mix=np.tanh(mix*f[:,None]*.9)
sf.write('b_raw.wav',mix,SR);subprocess.run('ffmpeg -y -v error -i b_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 build.wav',shell=True)
