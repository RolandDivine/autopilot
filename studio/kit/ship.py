"""ship.py date... : check finished videos and copy them into the repo with cover, caption and queue entry"""
import sys,json,glob,os,re,subprocess,shutil
K='/home/claude/kit';R='/home/claude/autopilot';os.chdir(K)
from faster_whisper import WhisperModel
import numpy as np
W=WhisperModel('small.en',compute_type='int8',cpu_threads=2);n=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower())
for D in sys.argv[1:]:
    d=json.load(open(glob.glob(f'videos/{D}*')[0]));s=d['slug'];src=f"V/{D}/{D}-{s}.mp4";assert os.path.exists(src),D
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',src,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,'float32')
    seg,_=W.transcribe(a);h=n(' '.join(x.text for x in seg)).split()
    want=n(d['voice']).split();import difflib;m=difflib.SequenceMatcher(None,want,h,autojunk=False).ratio()
    o=f"{R}/studio/explainers/{s}";os.makedirs(o,exist_ok=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',src,'-c:v','libx264','-preset','veryfast','-crf','23','-maxrate','5M','-bufsize','10M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',f'{o}/{s}.mp4'],check=True)
    shutil.copy(f'V/{D}/cover.jpg',f'{R}/assets/covers/{s}.jpg')
    open(o+'/caption.md','w').write(f"status: scheduled {D} 17:00 Lagos (Roland's standing approval, 27 Dec 2026)\n\n{d['title']}\n\n{d['caption']}\n\nSources:\n"+'\n'.join(f"- {x['claim']}: {x['url']}" for x in d['sources'])+'\n')
    shutil.copy(glob.glob(f'videos/{D}*')[0],o+'/story.json')
    q=f'{R}/queue/vo/posts-{D}.json';j=json.load(open(q)) if os.path.exists(q) else {}
    j['liclip-'+s]={'video':f'studio/explainers/{s}/{s}.mp4','cover':f'assets/covers/{s}.jpg','title':d['title'],'youtube':True,'playlist':{'DISCIPLINE':'Discipline & Growth','AI':'AI Explained','BUSINESS':'Build a Business'}.get(d['pillar'].split('/')[0].strip(),'Crypto & Money Explained'),'linkedin':True,'facebook':False,'reel_caption':d['caption'],'li_text':d['caption'],'at':'16:00','approved':True}
    json.dump(j,open(q,'w'),ensure_ascii=False,indent=1)
    print(D,s,'%.1fs'%dur,'heard %.0f%%'%(m*100),'end:',' '.join(h[-6:]),'%.1fMB'%(os.path.getsize(f'{o}/{s}.mp4')/1e6),'cap',len(d['caption']),flush=True)
