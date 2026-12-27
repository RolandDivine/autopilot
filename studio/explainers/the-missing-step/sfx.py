import json,subprocess,os,numpy as np,soundfile as sf
SR=44100;D=44.6;cuts=[0,2.72,4.1,7.45,8.66,11.12,12.46,14.5,18.25,21.05,23.4,25.05,28.95,31.24,34.02,36.65,39.18]
json.dump({'duration':D,'scenes':[['s',c,0,{'flash':c in(7.45,25.05,39.18)}] for c in cuts]},open('t.json','w'))
subprocess.run(['python3','/home/claude/week/music.py','t.json'],env={**os.environ,'BPM':'112','PROG':'c','SEED':'77'},capture_output=True)
m,_=sf.read('music.wav');N=len(m);x=np.zeros(N);r=np.random.default_rng(3)
def put(s,t):
    i=int(t*SR);s=s[:max(0,N-i)];x[i:i+len(s)]+=s
def tone(f0,f1,d,a,dec=6):
    t=np.arange(int(d*SR))/SR;f=np.linspace(f0,f1,len(t));return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*dec)*np.minimum(1,t/.004)
def noise(d,a,w,dec): n=int(d*SR);return np.convolve(r.standard_normal(n),np.ones(w)/w,'same')*np.exp(-np.arange(n)/SR*dec)*a*np.sqrt(w)/3
def steps(a,b,rate,vol=.35):
    t=a
    while t<b: put(noise(.06,vol,30,55),t);put(tone(210+r.random()*50,120,.05,vol,50),t);t+=1/rate
steps(0,.6,7);put(noise(.5,1.1,18,9),.62);put(tone(900,160,1.4,.4,1.2),.7)
for k in range(5): put(tone(190+30*k,80,.14,.9,22),.85+k*.27)
put(tone(80,34,.6,1.7,6),2.1)
for k in range(9): put(noise(.35,.6,20,10),4.45+k*.2);put(tone(700+r.random()*300,150,.8,.16,2),4.5+k*.2);put(tone(110,50,.25,.7,12),5.75+k*.2)
put(tone(75,34,.9,2,4.5),7.5)
steps(8.7,11.1,4.4)
for k in range(7): put(tone(440*2**(k/7),445*2**(k/7),.16,.4,16),8.95+k*.31)
put(noise(.6,1.2,18,8),11.62);put(tone(800,120,.9,.5,2.5),11.65);put(tone(220,196,1.2,.35,2),12.6)
for t in(14.75,15.05,15.35): put(tone(500,900,.12,.6,18),t)
put(tone(300,1100,1.6,.3,1),18.4);steps(21.1,25,6.2)
for k in range(12): put(tone(500+k*45,520+k*45,.06,.3,34),21.2+k*.18)
steps(25.05,26.3,8)
for k,f in enumerate((523,659,784,1047)): put(tone(f,f,.7,.42,4),26.3+k*.09)
put(noise(.7,.6,8,6),26.35);put(tone(392,523,.35,.4,6),30.3);steps(34.05,34.75,7);put(tone(260,900,.6,.5,2.5),34.75);put(tone(95,42,.4,1.5,8),35.5);steps(35.55,39,6.5,.25)
for t in(36.75,37.2,37.7,37.05,39.35,40.95): put(tone(650,980,.1,.6,22),t)
sf.write('music.wav',m+x[:,None]*.8*(np.sqrt((m**2).mean())/.12),SR)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','../s345/vo3.mp3','-af',f'apad=whole_dur={D}','-ar','44100','-ac','1','vo.wav'],check=True)
subprocess.run(['python3','../df2/mixit.py','t.json','vo.wav','music.wav','mix.wav'])
