import numpy as np,soundfile as sf
SR=44100;m,_=sf.read('music.wav');N=len(m);x=np.zeros(N);r=np.random.default_rng(1)
def put(s,t):
    i=int(t*SR);s=s[:max(0,N-i)];x[i:i+len(s)]+=s
def tone(f0,f1,d,a,dec=6):
    t=np.arange(int(d*SR))/SR;f=np.linspace(f0,f1,len(t));return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec)*np.minimum(1,t/.004)
put(tone(80,38,.7,1.5,5),2.7);put(tone(700,1500,.18,.5,14),6.3)
for k in range(26): put(tone(900+r.random()*1500,800+r.random()*900,.09,.22,30),6.4+k*.05)
put(tone(70,36,.9,2,4),19.5);put(tone(500,1100,.3,.6,8),19.55)
for t in (22.2,22.65,23.1,52.15,53.7,14.7): put(tone(700,950,.1,.5,24),t)
put(tone(130,300,1.2,.6,2),29.6)
n=int(1.8*SR);th=np.convolve(r.standard_normal(n),np.ones(220)/220,'same')*np.exp(-np.arange(n)/SR*2.2)*5;put(th,32.7);put(tone(300,80,.8,.6,3),33.1)
for k in range(24): put(tone(500+r.random()*900,900+r.random()*600,.09,.25,28),37+k*.06)
put(tone(260,780,.8,.5,3),40.6);put(tone(240,560,.6,.5,4),43)
sf.write('music.wav',m+x[:,None]*.75*(np.sqrt((m**2).mean())/.12),SR)
