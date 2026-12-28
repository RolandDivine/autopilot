import sys,os,glob,numpy as np,cv2
from multiprocessing import Pool
import post
from post import layer,over,center,font
from grade import *
from build import STEPS
SRC=sys.argv[1] if len(sys.argv)>1 else 'ex_b';STEP=int(sys.argv[2]) if len(sys.argv)>2 else 1
VG=None
def job(f):
    global VG
    p=f'{SRC}/b_{f:04d}.exr'
    if not os.path.exists(p):return 0
    x=look(hdr(p,'s02'),'s02');y=cv2.resize(x,(1080,1920),interpolation=cv2.INTER_CUBIC);y=y+(y-cv2.GaussianBlur(y,(0,0),2.2))*.6
    if VG is None:
        yy,xx=np.mgrid[-1:1:1920j,-1:1:1080j];VG=(1-.28*np.clip(xx*xx*.7+yy*yy*.75,0,1.4)**1.5).astype(np.float32)[...,None]
    y=y*VG+cv2.resize(np.random.RandomState(f).randn(1280,720).astype(np.float32),(1080,1920))[...,None]*.014;y=np.clip(y,0,1)
    sv=lambda d,im:(os.makedirs(d,exist_ok=True),cv2.imwrite(f'{d}/{f//STEP:05d}.jpg',(np.clip(im,0,1)[...,::-1]*255+.5).astype(np.uint8),[1,96]))
    sv(SRC+'_clean',y)
    y=y*(1-.62*np.clip(1-np.abs(np.arange(1920)-400)/330,0,1)[:,None,None].astype(np.float32));t=f/24;i=max(k for k,s in enumerate(STEPS) if s[0]<=t);t0,name=STEPS[i];a=min(1,(t-t0)*6)
    n=max(1,min(i+1,9))
    if name:
        def d(D):
            D.text((90,300),f'{n:02d}',font=font(150,0),fill=(255,255,255,255));D.text((262,318),'STEP',font=font(44,0),fill=(150,215,240,255));D.text((262,372),name,font=font(62,0),fill=(255,255,255,255),stroke_width=2,stroke_fill=(0,0,0,150))
            D.rectangle((90,492,990,497),fill=(255,255,255,60));D.rectangle((90,492,90+900*min(1,t/36),497),fill=(90,215,255,255))
        y=over(y,layer(d),a)
    if t>=37.2:y=over(y,layer(lambda D:center(D,330,'BUILT FOR 2040',font(120,0),(255,255,255,255),5,3)),min(1,(t-37.2)*3),.4,(.1,.6,.9))
    sv(SRC+'_steps',y);return 1
if __name__=='__main__':
    with Pool(2) as p:print(sum(p.imap_unordered(job,range(0,960,STEP),8)))
