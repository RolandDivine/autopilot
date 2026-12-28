import OpenEXR,numpy as np,cv2
FOG={'s03':(.010,(.05,.07,.12)),'s04':(.012,(.06,.07,.13)),'s05':(.012,(.06,.07,.13)),'s06':(.011,(.06,.07,.13)),'s07':(.010,(.07,.08,.12)),'s08':(.012,(.05,.08,.13)),'s09':(.0024,(.07,.11,.18)),'s10':(.006,(.06,.10,.16)),'s11':(.005,(.07,.11,.18)),'s12':(.005,(.07,.11,.18)),'s13':(.004,(.06,.10,.17)),'s15':(.0035,(.07,.11,.18)),'s16':(.003,(.07,.115,.19)),'s17':(.0045,(.07,.11,.18)),'s18':(.010,(.06,.09,.14)),'s19':(.012,(.07,.10,.14))}
EXPO={'s01':1.25,'s02':1.5}
def load(p):
    for q in OpenEXR.File(p).parts:
        for k,v in q.channels.items():
            if 'Combined' in k:rgb=v.pixels
            if 'Depth' in k:z=v.pixels
    if z.shape[0]<960:rgb=cv2.resize(rgb.astype(np.float32),(540,960),interpolation=cv2.INTER_CUBIC);z=cv2.resize(z.astype(np.float32),(540,960),interpolation=cv2.INTER_NEAREST)
    return np.nan_to_num(rgb[...,:3].astype(np.float32),posinf=60),np.nan_to_num(z.astype(np.float32),posinf=1e5)
def aces(x):return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
def hdr(p,shot):
    c,z=load(p);h,w=z.shape
    if shot in FOG:
        d,col=FOG[shot];a=(1-np.exp(-np.minimum(z,900)*d))*np.where(z>1500,.30,1);a=cv2.GaussianBlur(cv2.medianBlur(a.astype(np.float32),5),(0,0),1.3)[...,None];lum=cv2.GaussianBlur(np.minimum(c,6),(0,0),w*.05)
        c=c*(1-a*.8)+a*(np.array(col,np.float32)*.55+lum*.35)
    b=np.minimum(np.maximum(c-.9,0),14);sm=cv2.resize(b,(w//2,h//2),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(sm,(0,0),w*.006)*.22+cv2.GaussianBlur(sm,(0,0),w*.022)*.13+cv2.GaussianBlur(sm,(0,0),w*.07)*.09
    st=cv2.GaussianBlur(sm,(0,0),sigmaX=w*.09,sigmaY=.6)*.10*np.array([.35,.7,1.3],np.float32)
    return c+cv2.resize(bl+st,(w,h),interpolation=cv2.INTER_LINEAR)
def look(c,shot):
    x=aces(c*EXPO.get(shot,1.35))
    x=np.power(x,1/2.2);l=x.mean(2,keepdims=True)
    sh=np.array([-.012,.006,.022],np.float32);hi=np.array([.03,.008,-.03],np.float32)
    x=x+sh*(1-l)**2+hi*l**1.5;x=l+(x-l)*1.12;x=np.clip(x,0,1);return x*x*(3-2*x)*.45+x*.55
if __name__=='__main__':
    import sys,glob,os
    d=sys.argv[1];fs=sorted(glob.glob(d+'/s*.exr'));ims=[]
    for f in fs:
        s=os.path.basename(f)[:3];im=(look(hdr(f,s),s)*255).astype(np.uint8)[...,::-1].copy();im=cv2.resize(im,(230,409),interpolation=cv2.INTER_AREA);cv2.putText(im,os.path.basename(f)[:-4],(5,14),0,.42,(255,255,255),1);ims.append(im)
    n=int(sys.argv[3]) if len(sys.argv)>3 else 10
    while len(ims)%n:ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]))
