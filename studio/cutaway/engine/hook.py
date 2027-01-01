"""python3 hook.py <slug>...: 1.5-2 s opening (hooks.js) + the finished video -> outH/<slug>.mp4. The voice is the video's own narrator."""
import sys,json,subprocess,os;sys.path.insert(0,'/home/claude/autopilot/studio/cutaway')
from orchestra import *
os.makedirs('outH',exist_ok=True);run=lambda *a:subprocess.run(a,check=True)
H=json.loads(subprocess.check_output(['node','-e',"const h=require('./hooks.js');console.log(JSON.stringify(Object.fromEntries(Object.entries(h).map(([k,v])=>[k,[v.d,v.from]]))))"]))
for s in sys.argv[1:]:
    d,a=H[s];V=f'/home/claude/autopilot/studio/cutaway/stories/{s}.mp4'
    run('node','cutH.js',s,'go','0','1');os.replace(f'tmp/{s}_0.mp4',f'tmp/{s}_hook.mp4')
    n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'tmp/{s}_hook.mp4']).decode().strip().strip(','));D=n/30
    run('ffmpeg','-y','-v','error','-i',V,'-ar','44100','-ac','2',f'tmp/{s}_full.wav');x,_=sf.read(f'tmp/{s}_full.wav')
    N=int(D*44100);i=int(a*44100);cl=x[i:i+N].copy();f=int(.05*44100);cl[:f]*=np.linspace(0,1,f)[:,None];q=int(.10*44100);cl[-q:]*=np.linspace(1,0,q)[:,None]
    fx=np.zeros((N,2));
    def put(y,t,v):
        y=np.atleast_2d(y) if y.ndim>1 else np.stack([y,y],1);j=int(t*44100)
        if j<0:y=y[-j:];j=0
        m=min(len(y),N-j);fx[j:j+m]+=y[:m]*v
    b=hit('Percussion/BDrumNewhit_v5*.wav',1,2.);put(b/np.abs(b).max(),0,.38)
    c=hit('Percussion/susCymb1-cresc-Short_v1.wav',1);e=np.abs(c if c.ndim==1 else c.mean(1));k=int(np.argmax(e));put(c[:k]/np.abs(c).max(),D-k/44100,.20)
    y=np.concatenate([cl*.96+fx,x]);y=np.clip(y,-.9,.9);sf.write(f'tmp/{s}_j.wav',y,44100)
    run('ffmpeg','-y','-v','error','-i',f'tmp/{s}_hook.mp4','-i',V,'-i',f'tmp/{s}_j.wav','-filter_complex','[0:v]fps=30,setsar=1,format=yuv420p[a];[1:v]fps=30,setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v]','-map','[v]','-map','2:a','-c:v','libx264','-crf','20','-maxrate','6M','-bufsize','12M','-preset','medium','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',f'outH/{s}.mp4')
    print(s,'hook %.2fs'%D,flush=True)
