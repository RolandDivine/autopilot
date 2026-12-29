import soundfile as sf,numpy as np,json,subprocess
K,sr=sf.read('v/K2.wav');O,_=sf.read('v/O2.wav')
# who, start, end, gap after
S=[('k',.20,1.42,.16),('k',1.80,2.60,.14),('k',2.90,3.66,.22),('k',4.07,6.2,.2),('k',6.48,7.42,.26),('k',7.86,10.05,1.0),('k',10.70,12.15,.4),('k',12.6,13.72,.75),
('o',.04,1.95,.35),('o',2.42,3.82,.30),('k',14.27,15.2,.28),('o',4.8,7.25,.32),('o',7.72,8.80,.22),('k',15.75,16.5,.45),('o',10.17,12.2,.35),('o',12.75,15.9,.35),
('k',16.87,18.12,.35),('o',17.07,20.35,.5),('o',21.6,28.88,.4),('k',18.65,20.12,.5),('o',30.0,31.78,.42),('o',32.5,33.8,.45),('k',20.6,22.4,.22),('k',22.65,24.97,.24),('k',25.28,27.24,.4),('k',27.75,30.1,.12)]
y=[];T=[];t=0
rk=np.sqrt((K[np.abs(K)>.02]**2).mean());ro=np.sqrt((O[np.abs(O)>.02]**2).mean())
for w,a,b,g in S:
    x=(K/rk if w=='k' else O/ro*1.05)[int(a*sr):int(b*sr)].copy()*.1;f=int(.012*sr);x[:f]*=np.linspace(0,1,f);x[-f*3:]*=np.linspace(1,0,f*3);T.append([w,round(t,3),round(t+len(x)/sr,3)]);y+=[x,np.zeros(int(g*sr))];t+=len(x)/sr+g
y=np.concatenate(y);sf.write('/tmp/r.wav',y,sr);R=1.07;subprocess.run(f'ffmpeg -y -v error -i /tmp/r.wav -af atempo={R} /tmp/r2.wav',shell=True);y,_=sf.read('/tmp/r2.wav');T=[[w,round(a/R,3),round(b/R,3)] for w,a,b in T];y*=.8/np.abs(y).max();sf.write('vo.wav',y,sr);subprocess.run('ffmpeg -y -v error -i vo.wav -ar 16000 /tmp/vo16.wav',shell=True)
from faster_whisper import WhisperModel
x,_=sf.read('/tmp/vo16.wav',dtype='float32');W=[[round(float(q.start),2),round(float(q.end),2),q.word.strip()] for s in WhisperModel('small.en',compute_type='int8').transcribe(x,word_timestamps=True)[0] for q in s.words]
h=sr//24;env=[float(np.sqrt((y[i*h:(i+1)*h]**2).mean())) for i in range(len(y)//h)]
json.dump(dict(D=len(y)/sr,seg=T,words=W,env=env),open('tl.json','w'));print(len(y)/sr);print(T);print(' '.join(f'{a[2]}@{a[0]:.1f}' for a in W))
