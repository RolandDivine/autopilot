import cv2,numpy as np,sys,json,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
A=lambda s:ImageFont.truetype('anton.ttf',s)
class Clip:
    def __init__(s,n,t,sp=1.):
        s.c=cv2.VideoCapture(f'raw/{n}.mp4');s.f=s.c.get(5) or 30;s.c.set(cv2.CAP_PROP_POS_MSEC,t*1000);s.i=-1;s.sp=sp;s.im=None
    def at(s,u):
        k=int(u*s.sp*s.f)
        while s.i<k or s.im is None:
            ok,f=s.c.read();s.i+=1
            if ok:s.im=f
            elif s.im is not None:break
        return s.im
def fit(im,w,h,z=1.,cx=.5,cy=.5):
    a,b=im.shape[:2];k=max(w/b,h/a)*z;cw,ch=w/k,h/k;x=(b-cw)*cx;y=(a-ch)*cy
    M=np.float32([[k,0,-x*k],[0,k,-y*k]]);return cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);vig=(1-.42*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.25)*2,0,1))[...,None]
x=np.arange(256)/255.;lut=(np.clip(x+.13*np.sin(2*np.pi*(x-.5))*.9*x**.2*1.,0,1)*255).astype(np.uint8)
rng=np.random.default_rng(1);grain=[(rng.standard_normal((H//2,W//2,1))*4).astype(np.float32) for _ in range(6)];grain=[cv2.resize(g,(W,H))[...,None] for g in grain]
ez=lambda u:1-(1-min(1,max(0,u)))**4
def grade(f,t,w=1.):
    f=cv2.LUT(f,lut).astype(np.float32)*vig;f[...,2]*=1.03;f[...,0]*=.97;return f+grain[int(t*30)%6]
class Shot:
    """src: (clip,start[,speed[,cx[,zoom]]]) full frame, or a list of three for stacked bands that slam in"""
    def __init__(s,t0,t1,src,tr='cut',z=.08,tint=None,step=.0):
        s.t0,s.t1,s.src,s.tr,s.z,s.tint,s.step=t0,t1,src,tr,z,tint,step;s.c=None
    def draw(s,t):
        L=s.src if isinstance(s.src,list) else [s.src]
        if s.c is None:s.c=[Clip(q[0],q[1],q[2] if len(q)>2 else 1.) for q in L]
        u=t-s.t0;p=u/(s.t1-s.t0)
        g=lambda q,i:q[i] if len(q)>i else (.5 if i==3 else 1.)
        if len(L)==1:
            q=L[0];im=fit(s.c[0].at(u),W,H,g(q,4)*(1.02+s.z*(p if s.z>0 else p-1)+.10*np.exp(-u*9)),g(q,3))
        else:
            im=np.zeros((H,W,3),np.uint8);h=H//len(L)
            for i,q in enumerate(L):
                v=ez((u-i*s.step)/.22)
                if v<=0:continue
                b=fit(s.c[i].at(max(0,u-i*s.step)),W,h-6,g(q,4)*(1.03+.05*p),g(q,3));dx=int((1-v)*W*(1 if i%2 else -1))
                if abs(dx)>8:b=cv2.blur(b,(max(1,abs(dx)//5),1))
                im[i*h+3:i*h+h-3]=np.roll(b,dx,1) if dx==0 else cv2.warpAffine(b,np.float32([[1,0,dx],[0,1,0]]),(W,h-6))
        if s.tint is not None:im=cv2.addWeighted(im,1-s.tint[1],np.full_like(im,s.tint[0][::-1]),s.tint[1],0)
        return im
def whip(a,b,p,axis,sg):
    e=ez(p)if p>.5 else 8*p**4;e=min(1,max(0,.5-.5*np.cos(np.pi*p)));n=W if axis==0 else H;d=int(e*n)*sg;st=int(n*.16*np.sin(np.pi*p))+1
    M=lambda k:np.float32([[1,0,k if axis==0 else 0],[0,1,k if axis else 0]])
    o=cv2.warpAffine(a,M(-d),(W,H));o2=cv2.warpAffine(b,M(n*sg-d),(W,H));m=cv2.warpAffine(np.full((H,W),255,np.uint8),M(n*sg-d),(W,H))[...,None]>0
    return cv2.blur(np.where(m,o2,o),(st,1) if axis==0 else (1,st))
def text(lines,size,fill=(255,255,255),hot=(255,205,64)):
    """lines: list of list of (word,hot). returns RGBA np"""
    f=A(size);sp=int(size*.24);ims=ImageDraw.Draw(Image.new('L',(9,9)));lh=int(size*1.16)
    ws=[sum(ims.textlength(w,f) for w,_ in l)+sp*(len(l)-1) for l in lines];w=int(max(ws))+80;h=lh*len(lines)+80
    sh=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(sh);fg=Image.new('RGBA',(w,h),(0,0,0,0));e=ImageDraw.Draw(fg)
    for i,l in enumerate(lines):
        x=(w-ws[i])/2;y=30+i*lh
        for a,b in l:
            d.text((x,y+6),a,font=f,fill=(0,0,0,235),stroke_width=9,stroke_fill=(0,0,0,235));e.text((x,y),a,font=f,fill=(hot if b else fill)+(255,));x+=ims.textlength(a,f)+sp
    s=cv2.GaussianBlur(np.array(sh),(0,0),7);s[...,3]=np.clip(s[...,3]*1.1,0,255);return np.array(Image.alpha_composite(Image.fromarray(s),fg))
def paste(f,im,cy,sc=1.,al=1.,cx=W/2):
    if al<=0:return
    if sc!=1:im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)
    h,w=im.shape[:2];x,y=int(cx-w/2),int(cy-h/2);x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    s=im[y0-y:y1-y,x0-x:x1-x].astype(np.float32);a=s[...,3:]/255*al;f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-a)+s[...,2::-1]*a
def frame(t,S,over):
    i=max(k for k,s in enumerate(S) if s.t0<=t+1e-6);s=S[i];u=t-s.t0;D=.2
    im=s.draw(t)
    if i and u<D and s.tr[0]=='w':
        k=dict(wl=(0,1),wr=(0,-1),wu=(1,1),wd=(1,-1))[s.tr];im=whip(S[i-1].draw(t),im,u/D,*k)
    f=grade(im,t)
    if s.tr=='flash':f+=255*np.exp(-u*11)
    if s.tr=='fade':f*=min(1,u/.5)
    over(f,t);return np.clip(f,0,255).astype(np.uint8)
def render(S,over,D,out,wav,sheet=None):
    if sheet:
        n=len(sheet);o=np.zeros((-(-n//10)*340,1900,3),np.uint8)
        for i,t in enumerate(sheet):
            for s in S:s.c=None
            o[i//10*340:i//10*340+338,i%10*190:i%10*190+189]=cv2.resize(frame(t,S,over),(189,338),interpolation=cv2.INTER_AREA)
        cv2.imwrite(out,o);return
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -i {wav} -c:v libx264 -preset faster -crf 20 -maxrate 9M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -t {D} -movflags +faststart {out}'.split(),stdin=subprocess.PIPE)
    for k in range(int(D*FPS)):p.stdin.write(frame(k/FPS,S,over).tobytes())
    p.stdin.close();p.wait()
