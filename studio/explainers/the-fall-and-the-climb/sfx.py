import numpy as np,soundfile as sf
SR=44100;m,_=sf.read('music.wav');N=len(m);x=np.zeros(N);r=np.random.default_rng(1)
def put(s,t):
    i=int(t*SR);s=s[:max(0,N-i)];x[i:i+len(s)]+=s
def tone(f0,f1,d,a,dec=6):
    t=np.arange(int(d*SR))/SR;f=np.linspace(f0,f1,len(t));return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec)*np.minimum(1,t/.004)
put(tone(1100,240,1.95,.45,.5),.45)          # falling slide whistle
for k in range(5): put(tone(150,70,.18,.9,18),.55+k*.34)
put(tone(90,35,.5,1.6,7),2.42)                # thud
for k in range(9): put(tone(420+k*45,430+k*45,.09,.45,30),18.0+k*.25)   # rungs
for k in range(16): put(tone(300+k*60,320+k*60,.08,.4,28),23.2+k*.05)
for k in range(24): put(tone(1800+r.random()*900,1700,.09,.22,40),25.25+k*.065)
for k in range(40): put(tone(1500+r.random()*1400,1200,.12,.28,30),28.05+r.random()*1.3)
for k in range(12): put(tone(900+k*50,950+k*50,.08,.3,30),31+k*.15)
for t in (36,39.7,41.7,43.6): put(tone(240,110,.35,.7,9),t)
for t in (37.7,40.75,42.55): put(tone(260,620,.35,.5,7),t)
put(tone(200,1300,.8,.6,2),44.55)
for t in (10.88,15.68,20.0,33.24,47,47.35,47.7): put(tone(700,900,.09,.5,28),t)
for t in (53.55,55.2): put(tone(500,900,.16,.6,16),t)
sf.write('music.wav',m+x[:,None]*.75*(np.sqrt((m**2).mean())/.12),SR)
