import sys,json,subprocess,soundfile as sf
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8')
for f in sys.argv[1:]:
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ar','16000','-ac','1',f[:-3]+'wav']);x,_=sf.read(f[:-3]+'wav',dtype='float32')
    s,_=m.transcribe(x,word_timestamps=True);w=[[round(q.start,2),round(q.end,2),q.word.strip()] for z in s for q in z.words];json.dump(w,open(f[:-3]+'json','w'));print(f[:6],' '.join(q[2] for q in w))
