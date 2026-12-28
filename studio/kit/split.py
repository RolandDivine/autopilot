"""split.py long.mp3 date date ... : cut one long take into vo/<date>.mp3 by aligning to each script"""
import sys,json,glob,re,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
n=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
au=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,'float32')
s,_=WhisperModel('small.en',compute_type='int8',cpu_threads=2).transcribe(au,word_timestamps=True)
a=[(n(w.word),w.start,w.end) for x in s for w in x.words];na=[x[0] for x in a];D=sys.argv[2:];b=[];st=[]
for d in D:
    st.append(len(b));b+=[n(w) for w in json.load(open(glob.glob(f'videos/{d}*')[0]))['voice'].split()]
M={}
for m in difflib.SequenceMatcher(None,b,na,autojunk=False).get_matching_blocks():
    for k in range(m.size): M[m.a+k]=m.b+k
print('matched %.0f%%'%(100*len(M)/len(b)))
cuts=[0]
for i in st[1:]:
    j=min(M[k] for k in M if k>=i);p=max(M[k] for k in M if k<i);e,f=a[p][2],a[j][1]
    lo,hi=max(0,int((min(e,f)-.25)*16000)),int((max(e,f)+.25)*16000);w=np.convolve(au[lo:hi]**2,np.ones(1600)/1600,'same');cuts.append((lo+int(np.argmin(w)))/16000);print(D[len(cuts)-1],round(e,2),round(f,2),round(cuts[-1],2))
cuts.append(len(au)/16000)
for d,x,y in zip(D,cuts,cuts[1:]): subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(x),'-to',str(y),'-i',sys.argv[1],'-b:a','192k',f'vo/{d}.mp3'],check=True)
