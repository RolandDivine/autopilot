from film import *
D=30.
SEG=[(0,9.95,.1),(12.66,16.5,10.2),(16.7,24.5,14.5),(24.6,26.05,22.8),(26.1,28.05,25.0)]
def mp(t):
    for a,b,o in SEG:
        if a-.02<=t<=b:return t-a+o
wd=[(w,mp(a),mp(min(b,28.0)) or 27) for w,a,b in json.load(open('w.json')) if mp(a) is not None]
CH=[["We've come","to the end"],["of *2026*"],["This year,"],["*four people*"],["flew farther"],["from Earth"],["than *anyone*","in history."],["*Three countries*"],["hosted one"],["*World Cup*,"],["and *Spain*"],["took it home."],["There were","*fires.*"],["There were","*floods.*"],["There were *wars*"],["we *begged*","to stop."],["And there were"],["*ordinary*","*mornings,*"],["when you"],["got up *anyway.*"],["*Nobody* wrote"],["a headline","about that."],["But *you did it*"],["*365* times."],["So *breathe.*"],["You *made it.*"],["Welcome to"],["*2027*"]]
CAP=[];k=0
for c in CH:
    n=sum(len(l.replace('*','').split()) for l in c);L=[]
    for l in c:
        h=False;r=[]
        for w in l.split():
            if w[0]=='*':h=True
            r.append((w.replace('*','').upper(),h))
            if w.rstrip('.,')[-1]=='*':h=False
        L.append(r)
    CAP.append([wd[k][1],None,L]);print(c,wd[k][0],wd[k+n-1][0],round(wd[k][1],2));k+=n
assert k==len(wd),(k,len(wd))
for i,c in enumerate(CAP):c[1]=CAP[i+1][0]-.035 if i+1<len(CAP) and CAP[i+1][0]-c[0]<2.4 else c[0]+1.9
CAP[-1][1]=27.6
CAP[23][1]=22.6
IM=[text(c[2],168 if sum(len(w) for l in c[2] for w,_ in l)>12 else 200) for c in CAP];IM[-1]=text([[("2027",True)]],470);IM[1]=text([[("OF",False),("2026",True)]],300)
nas=text([[("NASA FOOTAGE, APRIL 2026",False)]],38);end=text([[("WHICH COUNTRY ARE",False)],[("YOU WATCHING FROM?",True)]],112)
hny=text([[("HAPPY NEW YEAR",False)]],150)
def over(f,t):
    for c,im in zip(CAP,IM):
        if c[0]-.03<=t<c[1]:
            u=t-c[0]+.03;s=1+.28*np.exp(-u*16);w=im.shape[1];s*=min(1,900/(w-80));cy=1290 if im is not IM[-1] else 900
            paste(f,im,cy,s,min(1,u/.05))
    if 2.28<=t<6.3:paste(f,nas,1560,1,.85)
    if t>=26.3:paste(f,hny,1235,min(1,900/hny.shape[1])*(1+.2*np.exp(-(t-26.3)*12)),min(1,(t-26.3)/.1)*(t<27.7))
    if t>=27.75:paste(f,end,960,1+.2*np.exp(-(t-27.75)*12),min(1,(t-27.75)/.1))
S=[Shot(0,1.0,[(30137,.5,1.5),(4442,1,1.5),(4353,1,1.5)],step=.26),
Shot(1.0,2.28,(3672,1,1.,.5),'wu',.12),
Shot(2.28,3.12,('tli',3,1,.45),'wl'),Shot(3.12,3.72,('recap',19,1,.5)),Shot(3.72,4.4,('launch',58,3,.5),'flash',.16),Shot(4.4,4.95,('recap',8.4,1,.62),'wu'),Shot(4.95,6.32,[('recap',42.8),('recap',53),('recap',38)],'wu',step=.18),
Shot(6.32,7.5,[(30326,1),(43499,1.2,1.2),(9585,2)],'cut',step=.2),Shot(7.5,8.45,(9585,6,1.4,.5),'flash',.14),Shot(8.45,9.25,(43483,.6,1,.35),'wr'),Shot(9.25,10.15,(9585,14,1.6,.3),'wl',.16),
Shot(10.15,11.22,(22587,2,1,.5),'flash',.12),Shot(11.22,12.1,[(9979,1),(9953,3),(28089,3)],'cut',step=.14),Shot(12.1,13.0,(17426,4,1,.4),'fade',.05),Shot(13.0,14.4,(33755,1,1,.42),'cut',.07),
Shot(14.4,14.65,(48919,3,1,.82),'cut'),Shot(14.65,16.05,(42897,3,1,.5),'fade',.06),Shot(16.05,17.55,(26923,.5,1,.55),'cut',.07),
Shot(17.55,18.6,(4180,.5,1.5,.5),'wl'),Shot(18.6,19.44,(20077,.5,1.5,.55),'wr'),Shot(19.44,20.2,(608,1,1,.52),'wu',.1)]
R=[(2081,2,8,.6),(1599,2,2,.5),(4394,3,3,.55),(1623,1,2,.6),(4519,2,1,.45),(30137,4,1.5,.5),(20077,4,3,.7),(6734,3,2,.6),(46148,2,1,.5),(4079,1,4,.4),(608,8,1,.5),(26923,4,1,.55)]
for i,r in enumerate(R):a=20.2+i*2.45/12;S.append(Shot(a,20.2+(i+1)*2.45/12,r,'cut',.05))
S+=[Shot(22.65,23.95,(6734,8,1,.6),'fade',.06),Shot(23.95,25.12,(6213,1.5,1,.55),'cut',.08),Shot(25.12,25.4,(3672,8,1,.5),'cut',.1),
Shot(25.4,26.35,(28374,2,1.2,.35),'flash',.14),Shot(26.35,27.7,[(28374,6),(45743,.4),(51539,3)],'wu',step=.14),Shot(27.7,D,(28374,12,1.1,.6),'flash',.16)]
if sys.argv[1]=='sheet':
    render(S,over,D,'a_sheet.jpg',None,[min(D-.05,s.t0+min(.45,(s.t1-s.t0)*.7)) for s in S])
else:render(S,over,D,'a.mp4','a.wav')
