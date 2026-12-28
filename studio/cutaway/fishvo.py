import json,re,subprocess,numpy as np,soundfile as sf
f='fish/a60e6feacad1438cb837e21ccfed2911'
subprocess.run(['ffmpeg','-y','-v','error','-i',f+'.mp3','-ar','24000','-ac','1','fish/v.wav']);x,SR=sf.read('fish/v.wav')
w=json.load(open(f+'.json'));V=json.load(open('vo_kokoro.json'))
starts=['every','one','leave','but','now','then','batteries','one','so','follow'];nx=[1,1,1,1,1,1,1,1,1,1]
key=[('every','time'),('one','cabinet'),('leave','it'),('but','air'),('now','the'),('then','the'),('batteries','only'),('one','problem'),('so','the'),('follow','me')]
n=lambda s:re.sub('[^a-z0-9]','',s.lower());ix=[];p=0
for a,b in key:
    while not(n(w[p][2])==a and n(w[p+1][2])==b):p+=1
    ix.append(p);p+=1
hop=240;e=np.array([np.sqrt((x[i:i+hop]**2).mean()) for i in range(0,len(x)-hop,hop)]);cut=[0]
for i in ix[1:]:
    a=int((w[i][0]-.45)*100);b=int((w[i][0]+.12)*100);cut.append((a+int(e[a:b].argmin()))*hop+hop//2)
cut.append(len(x));out=[np.zeros(int(.1*SR))];t=.1;T=[];W=[]
for k in range(10):
    s=x[cut[k]:cut[k+1]].copy();q=int(.006*SR);s[:q]*=np.linspace(0,1,q);s[-q:]*=np.linspace(1,0,q);d=t-cut[k]/SR
    ws=[[round(a+d,2),round(b+d,2),c] for a,b,c in w[ix[k]:(ix[k+1] if k<9 else len(w))]];T.append([ws[0][0],ws[-1][1]])
    W+=ws;g=np.zeros(int(.05*SR));out+=[s,g];t+=(len(s)+len(g))/SR
y=np.concatenate(out);sf.write('vo.wav',y/np.abs(y).max()*.9,SR);json.dump(dict(lines=V['lines'],T=T,D=len(y)/SR),open('vo.json','w'));json.dump(W,open('words.json','w'));print(len(y)/SR,T)
