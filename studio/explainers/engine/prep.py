import numpy as np,cv2,json,re,difflib,subprocess,soundfile as sf
from PIL import Image
from rembg import remove,new_session
s=new_session('isnet-general-use');FG='3a 3c 3g 3h 4a 4g 4f 5b 5c 5g'.split()
import glob
for p in sorted(glob.glob('raw/*.jpg')):
    n=p[4:6];im=Image.open(p).convert('RGB').resize((1296,2304),Image.LANCZOS);im.save(f'e/{n}.jpg',quality=93)
    if n in FG:
        a=np.array(remove(im,session=s))[...,3]/255.;al=np.clip((a-.55)/.35,0,1);k,l,st,_=cv2.connectedComponentsWithStats((al>.3).astype('uint8'));al=al*np.isin(l,[i for i in range(1,k) if st[i,4]>9000]);al=cv2.GaussianBlur(al.astype('float32'),(0,0),1.2)
        Image.fromarray(np.dstack([np.array(im),(al*255).astype('uint8')])).save(f'e/{n}f.webp',quality=92);print(n,round(float(al.mean()),3))
T={3:"You are going to quit in the second week of January. Not because you're lazy. It's so common, the running app Strava gave it a name. Quitter's Day. Here's what happens. You climb for a week. You miss one step. And you tell yourself, it's over. But researchers in London followed people building one small habit. Missing one day made almost no difference. So guess how long it took to feel automatic. Not 21 days. 66, on average. For some, more than 200. You didn't fail. You were just early. So the one who wins isn't the one who never misses. It's the one who's back on the stairs tomorrow. Save this, and open it on January 8th. Follow me for the next story. And send this to the person you're starting the year with.",
4:"You asked this man a question today. He smiled. And he may have made it all up. His name is AI. In 2023, two New York lawyers asked ChatGPT for past court cases. It gave them six. With judges. With quotes. None of them existed. They took them to a real judge, and got a $5,000 fine. Why does he do it? He's not always looking things up. He's guessing the next word. And his wrong guess sounds just as sure as his right one. So ask him three things. Where did you get this? Can you give me the link? What are you not sure about? Then open the link yourself. Save those three before work tomorrow. Follow me for the next story. And send this to one person who believes everything AI says.",
5:"Your money is in a storm. Every coin is falling. One isn't moving. It's called a stablecoin. One coin, one dollar. So is it safe? In March 2023, one of the biggest fell to about 87 cents. In one weekend. Here's why. A stablecoin is a cloakroom ticket. The ticket is only as good as the coat behind it. That weekend, part of the coat was locked inside a bank that had just collapsed. $3.3 billion. When the money came back, so did the dollar. So before you hold one, ask three things. What's behind it? Who checks it? Can I swap it back today? Save those three. You'll need them in the next storm. Follow me for the next story. And send this to one friend who holds stablecoins."}
from faster_whisper import WhisperModel
M=WhisperModel('small.en',compute_type='int8');n=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
for k,tx in T.items():
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'vo{k}.mp3','-ar','16000','-ac','1','a.wav']);S=tx.split()
    W=[(w.start,w.word.strip()) for q in M.transcribe(sf.read('a.wav',dtype='float32')[0],word_timestamps=True)[0] for w in q.words]
    sm=difflib.SequenceMatcher(None,[n(x) for x in S],[n(w) for _,w in W],autojunk=False);t=[None]*len(S)
    for i,j,c in sm.get_matching_blocks():
        for q in range(c): t[i+q]=W[j+q][0]
    if t[0] is None:t[0]=0
    print(k,[S[i] for i in range(len(S)) if t[i] is None])
    for i in range(len(S)):
        if t[i] is None:
            p=i-1;q=next((c for c in range(i,len(S)) if t[c] is not None),None);t[i]=t[p]+((t[q]-t[p])/(q-p) if q else .2)
    json.dump([[round(float(a),2),b] for a,b in zip(t,S)],open(f'e/words{k}.json','w'))
