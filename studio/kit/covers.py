import json,glob,sys,cv2,numpy as np,build
sys.path.insert(0,'/home/claude/autopilot/studio')
from explainer_cover import cover
R={}
for a in sys.argv[1:]: k,v=a.split('=');R[k]=v
for i,f in enumerate(sorted(glob.glob('videos/*.json'))):
    d=json.load(open(f));D=d['date']
    if R and D[5:] not in R: continue
    V=f'{build.K}/V/{D}';c=json.load(open(V+'/cfg.json'));S=c['S']
    if R: t=float(R[D[5:]])
    else:
        k=d['cover'].get('shot',0);t=S[k][0]+(S[k+1][0]-S[k][0])*.55
    build.run(8300+i,V,[t],lambda t,b:open(V+'/raw.jpg','wb').write(b),'clean')
    lab={'DISCIPLINE':'DISCIPLINE','CRYPTO':'CRYPTO','AI':'AI','BUSINESS':'BUSINESS','MONEY':'MONEY','INVEST':'INVEST'}[d['pillar'].split('/')[0].strip()]
    cover(V+'/raw.jpg',V+'/cover.jpg',lab,d['cover']['lines'],'center 60%');print(D,t,flush=True)
F=sorted(glob.glob('V/202*/cover.jpg'));n=[cv2.resize(cv2.imread(x),(288,512),interpolation=3) for x in F]
while len(n)%9:n.append(n[0]*0)
cv2.imwrite('covers.jpg',np.vstack([np.hstack(n[i:i+9]) for i in range(0,len(n),9)]))
