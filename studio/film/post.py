"""EXR frames -> finished 1080x1920 frames: fog, bloom, tyre spray, dust, rain, grain, titles."""
import json,os,sys,math,random,numpy as np,cv2,subprocess
from multiprocessing import Pool
from grade import hdr,look,load
from PIL import Image,ImageDraw,ImageFont
F='/home/claude/film/';EX=os.environ.get('EX',F+'ex/');OUT=os.environ.get('OUT',F+'out/');FPS=24
ORDER=[('s01',72),('s02',48),('s03',72),('s04',72),('s05',60),('s06',60),('s07',72),('s08',72),('s09',72),('s10',48),('s11',72),('s12',96),('s13',72),('s14',48),('s15',72),('s16',144),('s17',48),('s18',72),('s19',96),('s20',72)]
START={};t=0
for s,n in ORDER:START[s]=t;t+=n
TOTAL=t
RAIN={'s03':1,'s04':1,'s05':1,'s06':1,'s07':1,'s08':1,'s09':1.2,'s10':1.2,'s11':1.3,'s12':1.3,'s13':1.3,'s15':1.3,'s16':1.2,'s17':1.3,'s18':1,'s19':.9}
SPRAY={'s04':1,'s05':1,'s06':1,'s07':1,'s10':1.3,'s11':1,'s12':1,'s13':1,'s15':1,'s17':1.3,'s18':.8,'s03':.8,'s08':.9}
SLOW={'s08':.35,'s16':.35}
W2,H2=270,480
_j={}
def meta(s):
    if s not in _j:
        m=json.load(open(EX+s+'.json'));_j[s]={int(k):dict(cam=np.array(v['cam']),lens=v['lens'],car=np.array(v['car']) if v['car'] else None) for k,v in m.items()}
    return _j[s]
def proj(m,P,h=960,w=540):
    R=m['cam'];q=(np.asarray(P)-R[:3,3])@R[:3,:3];d=-q[:,2];f=m['lens']/36*h;d2=np.maximum(d,1e-3);return np.stack([w/2+q[:,0]*f/d2,h/2-q[:,1]*f/d2,d],1),f
puff=[]
def puffs():
    if puff:return puff
    rs=np.random.RandomState(4)
    for k in range(6):
        n=sum(cv2.resize(rs.rand(2**o,2**o).astype(np.float32),(96,96),interpolation=cv2.INTER_CUBIC)/2**(o-2) for o in(2,3,4,5));n=(n-n.min())/np.ptp(n);y,x=np.mgrid[-1:1:96j,-1:1:96j];r=np.sqrt(x*x+y*y);puff.append((np.clip(1-r,0,1)**.8*np.clip(n*1.7-.35,0,1)).astype(np.float32))
    return puff
def particles(s,f):
    """soft puffs as (x,y,z,size,alpha,kind)"""
    M=meta(s);out=[];sp=SLOW.get(s,1)
    if s in SPRAY:
        L=int(15/sp)
        for b in range(max(0,f-L),f+1):
            rs=np.random.RandomState(b*7+int(s[1:])*1000);c=M[b]['car'];c0=M[b-1]['car'];v=(c[:3,3]-c0[:3,3])*FPS*(1 if s!='s08' else 1);spd=np.linalg.norm(v)
            if s=='s03':
                if not 8<=b<=46:continue
                spd=30
            if spd<4:continue
            for wx,wy in((.85,-1.5),(-.85,-1.5)) if s!='s08' else((.85,-1.5),(-.85,-1.5),(.85,1.4),(-.85,1.4)):
                for k in range(3):
                    a=(f-b+rs.rand())/FPS*sp;p=c[:3,:3]@np.array([wx+rs.randn()*.12,wy-.2,.12])+c[:3,3];vel=v*(.45 if s!='s03' else 0)+np.array([rs.randn()*1.3,rs.randn()*1.2,rs.rand()*2.6+.4])+(c[:3,:3]@np.array([0,-3.5,0]) if s=='s03' else 0)
                    q=p+vel*a*(1-.45*min(1,a));u=a/(L/FPS*sp);out.append((*q,.22+(1.9 if s!='s03' else 3)*u,.20*SPRAY[s]*min(1,spd/30)*max(0,1-u)**1.4*min(1,u*8),b*3+k))
    from_crack={'s11':(-24,35.5),'s12':(-11,32.6),'s13':(-10,32.)}
    if s in from_crack:
        a0,b0=from_crack[s]
        for b in range(f-34,f+1,1):
            rs=np.random.RandomState(b+9000)
            for k in range(3):
                a=(f-b)/FPS;y=a0+b0*b/FPS;q=np.array([rs.uniform(-8.5,8.5),y+rs.uniform(-3,3),.2])+np.array([rs.randn()*1.5,rs.randn()*1.5,rs.uniform(-3,3.5)])*a;u=a/1.45;out.append((*q,1.0+4.5*u,.30*max(0,1-u)**1.2*min(1,u*9),b*3+k+1000))
    if s=='s17':
        for k in range(26):
            rs=np.random.RandomState(k+77);a=(f-4)/FPS-rs.rand()*.2
            if 0<a<1.1:
                y=44*(4+rs.rand()*5)/FPS;q=np.array([rs.uniform(-1.3,1.3),y,.2])+np.array([rs.randn()*3,rs.uniform(5,30),rs.uniform(.5,3)])*a;u=a/1.1;out.append((*q,.5+3*u,.35*(1-u)**1.5,k))
    return out
def fx(c,z,s,f):
    m=meta(s)[f];ps=particles(s,f);h,w=z.shape
    if ps:
        P=np.array([p[:3] for p in ps]);q,fl=proj(m,P);zs=cv2.resize(z,(W2,H2),interpolation=cv2.INTER_NEAREST);lit=cv2.resize(cv2.GaussianBlur(np.minimum(cv2.resize(c,(W2,H2),interpolation=cv2.INTER_AREA),5),(0,0),16),(W2,H2));A=np.zeros((H2,W2),np.float32)
        for (x,y,d),p in zip(q,ps):
            if d<.5:continue
            r=p[3]*fl/d/2
            if r<1 or r>520:continue
            X,Y=x/2,y/2
            if X<-r or X>W2+r or Y<-r or Y>H2+r:continue
            al=p[4]*min(1,(d-.5)/2.5);t=puffs()[p[5]%6];an=p[5]*47%360;Mx=cv2.getRotationMatrix2D((48,48),an,r/48);Mx[:,2]+=(X-48,Y-48)
            x0,x1,y0,y1=int(max(0,X-r-1)),int(min(W2,X+r+2)),int(max(0,Y-r-1)),int(min(H2,Y+r+2))
            if x1<=x0 or y1<=y0:continue
            Mx[:,2]-=(x0,y0);st=cv2.warpAffine(t,Mx,(x1-x0,y1-y0));occ=np.clip((zs[y0:y1,x0:x1]-d+p[3]*.4)/(p[3]*.6+.05),0,1);a=st*al*occ;A[y0:y1,x0:x1]=1-(1-A[y0:y1,x0:x1])*(1-a)
        A=np.minimum(cv2.GaussianBlur(A,(0,0),1.2),.62);col=lit*.6+np.array([.05,.06,.075],np.float32);A=cv2.resize(A,(w,h),interpolation=cv2.INTER_LINEAR)[...,None];c=c*(1-A)+cv2.resize(col,(w,h),interpolation=cv2.INTER_LINEAR)*A
    if s in RAIN:
        M=meta(s);R=m['cam'];cv=(M[f+1]['cam'][:3,3]-M[f-1]['cam'][:3,3])*FPS/2;sp=SLOW.get(s,1);rs=np.random.RandomState(int(s[1:]));n=int(1500*RAIN[s]);B=np.array([14,14,14.]);base=rs.rand(n,3)*B;vr=np.array([1.6,-.8,-9.5])*sp;T=f/FPS
        ctr=R[:3,3]-R[:3,2]*6;p=(base+vr*T-ctr+B/2)%B+ctr-B/2;rel=vr-cv;sh=.55/FPS;a,fl=proj(m,p);b,_=proj(m,p-rel*sh)
        lay=np.zeros((h,w),np.float32);
        for (x0,y0,d0),(x1,y1,d1),br in zip(a,b,rs.rand(n)):
            if d0<.45 or d1<.45 or not(-60<x0<w+60 and -60<y0<h+60):continue
            ln=math.hypot(x1-x0,y1-y0)
            if ln>420:continue
            xi,yi=int(min(max(x0,0),w-1)),int(min(max(y0,0),h-1))
            if z[yi,xi]<d0:continue
            al=(.10+.25*br)*min(1.4,3.2/d0)*min(1,26/(ln+5));cv2.line(lay,(int(x0*8),int(y0*8)),(int(x1*8),int(y1*8)),al,1 if d0>1.6 else 2,cv2.LINE_AA,3)
        lay=cv2.GaussianBlur(lay,(0,0),.7)[...,None];amb=cv2.resize(cv2.GaussianBlur(np.minimum(cv2.resize(c,(67,120),interpolation=cv2.INTER_AREA),4),(0,0),7),(w,h),interpolation=cv2.INTER_LINEAR);c=c+lay*(amb*1.6+.10)
    return c
# ---------- titles
FB='/home/claude/film/fonts/'
def font(sz,which=0):
    for p in FONTS[which]:
        if os.path.exists(p):return ImageFont.truetype(p,sz)
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',sz)
import glob
_all=glob.glob(FB+'*.ttf')+glob.glob(FB+'*.otf')+glob.glob(FB+'**/*.ttf',recursive=True)
FONTS=[[p for p in _all if 'Anton' in p or 'Bebas' in p]+[p for p in _all if 'Black' in p or 'ExtraBold' in p],[p for p in _all if 'Mono' in p and 'Bold' in p]+['/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf']]
def layer(draw):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));draw(ImageDraw.Draw(im));return np.asarray(im).astype(np.float32)/255
def over(img,L,a=1.,glow=.0,gc=None):
    if glow:
        g=cv2.resize(cv2.GaussianBlur(cv2.resize(L[...,3],(270,480),interpolation=cv2.INTER_AREA),(0,0),7),(1080,1920));img=img+g[...,None]*np.array(gc or(1,.2,.15),np.float32)*glow*a
    al=L[...,3:]*a;return img*(1-al)+L[...,:3]*al
LINES=[] # (t0,t1,text) filled from vo.json
if os.path.exists(F+'vo.json'):LINES=json.load(open(F+'vo.json'))
def center(d,y,txt,f,fill,sp=0,stroke=0):
    w=sum(d.textlength(ch,font=f)+sp for ch in txt)-sp;x=540-w/2
    for ch in txt:d.text((x,y),ch,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0,200));x+=d.textlength(ch,font=f)+sp
def titles(img,g):
    t=g/FPS;left=max(1.0,60-t*59/57)
    dy=1230 if 53<=t<57 else 0  # clear of the EMERGENCY sign
    if t<58.15:
        sec=int(left);cs=int((left-sec)*100);col=(255,255,255,255) if left>20 else(255,190,60,255) if left>10 else(255,60,45,255)
        # clock lives top centre, inside the safe area
        def d(D):
            f=font(104,1);D.rounded_rectangle((372,236+dy,708,372+dy),18,fill=(4,7,12,205),outline=(*col[:3],110),width=3);s=f'{sec:02d}';D.text((392,242+dy),s,font=f,fill=col);D.text((532,276+dy),f':{cs:02d}',font=font(66,1),fill=(*col[:3],215))
        p=1+(.05*math.exp(-((left%1)-1)**2*60) if left<20 else 0);img=over(img,layer(d),1,.35 if left<20 else .12,tuple(c/255 for c in col[:3]))
    for a,b,tx in LINES:
        if a-.05<=t<b+.25:
            def d(D):
                ws=tx.upper().split();f=font(84,0);rows=[];cur=''
                for w in ws:
                    if D.textlength((cur+' '+w).strip(),font=f)>860:rows.append(cur);cur=w
                    else:cur=(cur+' '+w).strip()
                rows.append(cur);y=1400-(len(rows)-1)*50
                for r in rows:center(D,y,r,f,(255,255,255,255),2,5);y+=100
            img=over(img,layer(d),min(1,(t-a+.05)*8,(b+.25-t)*6))
    if t>=58.1:
        k=min(1,(t-58.1)*5)
        g0=np.clip((np.arange(1920)-1150)/260,0,1)[:,None,None].astype(np.float32);img=img*(1-.78*g0*k)
        def d(D):
            center(D,1270,'LAST MINUTE',font(176,0),(255,255,255,255),6);center(D,1482,'FOLLOW FOR THE NEXT ONE',font(62,0),(255,255,255,255),6);center(D,1572,'@defi_ring_master',font(42,1),(255,255,255,190),0)
        img=over(img,layer(d),k,.5,(.1,.6,.9))
    return img
CUTS=set(START.values())
def frame(g):
    s=[q for q,_ in ORDER if START[q]<=g][-1];f=g-START[s];p=f'{EX}{s}_{f:04d}.exr'
    if not os.path.exists(p):return None
    cv2.setNumThreads(1)
    _,z=load(p);c=hdr(p,s);c=fx(c,z,s,f)
    if f<3 and s in('s09','s17'):c=c+(.9-.3*f)
    x=look(c,s);h,w=x.shape[:2];y=cv2.resize(x,(1080,1920),interpolation=cv2.INTER_CUBIC);bl=cv2.GaussianBlur(y,(0,0),2.2);y=y+(y-bl)*.55
    # faint lens fringe and vignette
    M=lambda k:cv2.getRotationMatrix2D((540,960),0,k)
    y=np.dstack([cv2.warpAffine(y[...,0],M(1.0018),(1080,1920),borderMode=cv2.BORDER_REPLICATE),y[...,1],cv2.warpAffine(y[...,2],M(.9985),(1080,1920),borderMode=cv2.BORDER_REPLICATE)])
    global VG
    if 'VG' not in globals():
        yy,xx=np.mgrid[-1:1:1920j,-1:1:1080j];VG=(1-.34*np.clip((xx*xx*.7+yy*yy*.75),0,1.4)**1.5).astype(np.float32)[...,None]
    y=y*VG;rs=np.random.RandomState(g);gn=cv2.resize(rs.randn(1280,720).astype(np.float32),(1080,1920),interpolation=cv2.INTER_LINEAR)[...,None];y=y+gn*.020*(1-.5*np.clip(y,0,1))
    y=titles(np.clip(y,0,1),g);return (np.clip(y,0,1)*255+.5).astype(np.uint8)
def job(g):
    o=f'{OUT}{g:05d}.jpg'
    if os.path.exists(o):return 1
    im=frame(g)
    if im is None:return 0
    cv2.imwrite(o,im[...,::-1],[1,96]);return 1
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    if sys.argv[1]=='all':
        with Pool(2) as p:print(sum(p.imap_unordered(job,range(0,TOTAL,int(os.environ.get('STEP','1'))),8)),'of',TOTAL)
    else:
        for g in map(int,sys.argv[1:]):cv2.imwrite(f'{F}p_{g:05d}.jpg',frame(g)[...,::-1])
