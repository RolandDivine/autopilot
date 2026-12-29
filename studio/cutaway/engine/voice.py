# voice.py <slug> <fish task id> <date> : download, tighten pauses, fit under 59 s, word timings
import sys,subprocess,numpy as np,soundfile as sf,json
from faster_whisper import WhisperModel
s,i,d=sys.argv[1:4];o='/home/claude/autopilot/studio/scripts/voice/'+s
subprocess.run(f'curl -sSf -o v8/{s}.mp3 https://platform.r2.fish.audio/tasks/{d}/{i}.mp3 && ffmpeg -y -v error -i v8/{s}.mp3 -ac 1 -ar 44100 v8/{s}.wav',shell=True,check=True)
x,sr=sf.read(f'v8/{s}.wav');h=int(.01*sr);n=len(x)//h;q=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))<.008;out=[];p=a=0
while a<n:
    if not q[a]:a+=1;continue
    b=a
    while b<n and q[b]:b+=1
    if b-a>=35:
        k=42 if b-a>=60 else 34;k1=k//2;y=x[p:(a+k1)*h].copy();f=min(200,len(y));y[-f:]*=np.linspace(1,0,f);out.append(y);p=(b-(k-k1))*h
    a=b
out.append(x[p:]);y=np.concatenate(out);L=len(y)/sr;t=max(1.,L/58.9);sf.write('v8/c.wav',y,sr);print(len(x)/sr,L,t)
subprocess.run(f'ffmpeg -y -v error -i v8/c.wav -af atempo={t:.4f} -b:a 192k {o}.mp3 && ffmpeg -y -v error -i {o}.mp3 -ar 16000 -ac 1 v8/f.wav',shell=True,check=True)
z,_=sf.read('v8/f.wav',dtype='float32');w=[[round(w.start,2),round(w.end,2),w.word.strip()] for g in WhisperModel('small.en',compute_type='int8').transcribe(z,word_timestamps=True)[0] for w in g.words]
json.dump(w,open(o+'.json','w'));print(' '.join(a[2] for a in w))
