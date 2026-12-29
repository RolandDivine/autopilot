import json,re,difflib,os,subprocess
A='/home/claude/autopilot/studio/scripts/';B=json.load(open(A+(os.environ.get('B') or 'batch-2027-01-04.json')));n=lambda s:re.sub('[^a-z0-9]','',s.lower())
os.makedirs('w',exist_ok=True)
for b in B:
    w=json.load(open(A+'voice/'+b['slug']+'.json'));s=b['script'].split();r=[n(x) for x in s];h=[n(x[2]) for x in w];t=[None]*len(s)
    for a,c,l in difflib.SequenceMatcher(None,r,h,autojunk=False).get_matching_blocks():
        for j in range(l):t[a+j]=[w[c+j][0],w[c+j][1]]
    i=0
    while i<len(s):
        if t[i]:i+=1;continue
        j=i
        while j<len(s) and not t[j]:j+=1
        p=t[i-1][1] if i else 0;q=t[j][0] if j<len(s) else w[-1][1];L=sum(len(x)+1 for x in s[i:j]);u=p
        for k in range(i,j):d=(q-p)*(len(s[k])+1)/L;t[k]=[round(u,2),round(u+d,2)];u+=d
        i=j
    D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',A+'voice/'+b['slug']+'.mp3'],capture_output=True,text=True).stdout)
    json.dump(dict(D=D,W=[[*t[i],s[i]] for i in range(len(s))]),open('w/'+b['slug']+'.json','w'))
