import sys,json,numpy as np,soundfile as sf,subprocess
tj,vo,mus,out=sys.argv[1:5]
d=json.load(open(tj));D=d['duration'];SR=44100;N=int(D*SR)
subprocess.run(["ffmpeg","-loglevel","error","-y","-i",vo,"-af","highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=120","-ar","44100","-ac","1","_voc.wav"],check=True)
v=sf.read('_voc.wav')[0];x=np.zeros(N);x[:min(N,len(v))]=v[:N];x*=10**(-16/20)/(np.sqrt((v**2).mean())+1e-9)
m=sf.read(mus)[0];m=np.pad(m[:N],((0,max(0,N-len(m))),(0,0)))
e=np.convolve(np.abs(x),np.ones(int(.25*SR))/int(.25*SR),'same');duck=1-.6*np.clip(e/(e.max()*.15),0,1)
sfx=np.zeros(N);rng=np.random.default_rng(3)
for s in d['scenes'][1:]:
    i=int(s[1]*SR);L=int(.25*SR)
    if i-L>0 and i<N: sfx[i-L:i]+=np.convolve(rng.standard_normal(L)*np.linspace(0,1,L)**2,np.ones(30)/30,'same')*.25
    if s[3].get('flash') and i+int(.4*SR)<N:
        tt=np.arange(int(.4*SR))/SR;sfx[i:i+len(tt)]+=np.sin(2*np.pi*55*tt)*np.exp(-tt*9)*.5
mix=x[:,None]+m*.32*duck[:,None]+sfx[:,None];mix/=max(1,np.abs(mix).max()/.95);sf.write(out,mix,SR)
