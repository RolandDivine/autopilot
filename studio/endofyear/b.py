from film import *
B=1.0;D=10*B+4.4
Q=[("10","THE WINTER GAMES, ITALY",[(7353,2,1.4,.45),(3346,3,1.3,.6)]),("9","FOUR PEOPLE FLY ROUND THE MOON",[('launch',58,3,.5),('recap',18.6,1,.5)]),("8","AN ECLIPSE SEEN FROM SPACE",[[('recap',42.8),('recap',53),('recap',38)]]),
("7","48 TEAMS. ONE WORLD CUP",[(30326,1,2,.5),(43499,1.2,1.2,.6)]),("6","SPAIN WINS IT",[(43483,.6,1,.35),(9585,6,1.4,.5)]),("5","THE FIRES",[(22587,2,1,.5)]),("4","THE FLOODS",[[(9979,1),(9953,3),(28089,3)]]),
("3","THE PEOPLE WE LOST",[(48919,3,1,.82)]),("2","THE PEOPLE WHO STAYED",[(6213,1.5,1,.55)]),("1","AND YOU. STILL HERE.",[(26923,1,1,.55)])]
S=[];N=[];L=[]
for i,(n,l,c) in enumerate(Q):
    for j,q in enumerate(c):
        a=i*B+j*B/len(c);S.append(Shot(a,i*B+(j+1)*B/len(c),q,'flash' if j==0 and i else 'cut',.12,step=.1))
    N.append(text([[(n,False)]],760,fill=(255,205,64)));L.append(text([[(l,False)]],120))
Z=10*B+.35
S+=[Shot(10*B,Z,(3672,8,1,.5),'cut',.1),Shot(Z,Z+1.3,(28374,2,1.2,.35),'flash',.14),Shot(Z+1.3,D,[(28374,8),(45743,.4),(51539,3)],'wu',step=.14)]
y=text([[("2027",False)]],520,fill=(255,205,64));h=text([[("YOU MADE IT.",False)]],170);q=text([[("ONE WORD FOR",False)],[("YOUR 2026?",True)]],150);hk=text([[("2026",False)],[("IN 10 SECONDS",False)]],90)
def over(f,t):
    i=int(t/B)
    if t<10*B:
        u=t-i*B;im=N[i];paste(f,im,820,min(1,1000/(im.shape[1]-80))*(1+.35*np.exp(-u*13)),.94*min(1,u/.04))
        im=L[i];paste(f,im,1400,min(1,900/(im.shape[1]-80))*(1+.1*np.exp(-u*12)),min(1,max(0,u-.05)/.08))
        paste(f,hk,300,1,.95)
    elif t>=Z:
        u=t-Z;e=1+.3*np.exp(-u*12)
        if t<Z+2.1:paste(f,y,830,min(1,960/(y.shape[1]-80))*e,1);paste(f,h,1230,min(1,900/(h.shape[1]-80))*e,1)
        else:
            u=t-Z-2.1;paste(f,q,900,1+.25*np.exp(-u*12),min(1,u/.08))
if __name__=='__main__':
    if sys.argv[1]=='sheet':render(S,over,D,'b_sheet.jpg',None,[min(D-.05,s.t0+(s.t1-s.t0)*.7) for s in S]+[D-.2])
    else:render(S,over,D,'b.mp4','b.wav')
