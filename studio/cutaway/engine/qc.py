import json,re,subprocess,sys,difflib,soundfile as sf,cv2,numpy as np,os
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8',cpu_threads=1);n=lambda s:re.sub('[^a-z0-9]','',s.lower())
B={b['slug']:b for b in json.load(open('/home/claude/autopilot/studio/scripts/'+(os.environ.get('B') or 'batch-2027-01-04.json')))}
for s in sys.argv[1:]:
    v=f'out/{s}.mp4';subprocess.run(['ffmpeg','-y','-v','error','-i',v,'-ar','16000','-ac','1','/tmp/z.wav']);x,_=sf.read('/tmp/z.wav',dtype='float32');t=' '.join(z.text for z in m.transcribe(x)[0])
    r=difflib.SequenceMatcher(None,[n(q) for q in B[s]['script'].split()],[n(q) for q in t.split()],autojunk=False).ratio()
    L=re.search(r'Input Integrated:\s+(\S+)',subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','loudnorm=print_format=summary','-f','null','-'],capture_output=True,text=True).stderr)[1]
    c=cv2.VideoCapture(v);N=int(c.get(7));low=0;pr=None;still=0
    for i in range(0,N,15):
        c.set(1,i);f=cv2.resize(c.read()[1],(90,160));low+=f.mean()<25
        if pr is not None and np.abs(f.astype(int)-pr).mean()<.25:still+=1
        pr=f.astype(int)
    print(f'{s:34s} words {r:.2f} loud {L} len {N/30:.1f}s dark {low} frozen {still} end "{t[-38:]}" {os.path.getsize(v)/1e6:.1f}MB',flush=True)
