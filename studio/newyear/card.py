import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
W,H=1080,1350;K=2;rng=np.random.default_rng(4)
def F(s,w):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',int(s*K));f.set_variation_by_axes([w]);return f
m=np.array(Image.open('me.png').convert('RGB').crop((330,0,1402,945))).astype(float);a=np.load('a.npy')
a=np.clip((a-.25)/.6,0,1);l,n=nd.label(a>.3);a*=nd.binary_dilation(l==np.argmax(np.bincount(l.ravel())[1:])+1,iterations=3)
# hair rim: pull the light fringe of the old background towards the hair colour just inside
Y,X=np.mgrid[0:m.shape[0],0:m.shape[1]];hair=((Y<236)|((X<240)&(Y<306)))
sol=nd.binary_erosion(a>.5,iterations=11);rim=hair&~sol
lum=m@[.3,.59,.11];soft=np.clip((118-nd.gaussian_filter(lum,.7))/62,0,1)
wide=nd.binary_dilation(a>.5,iterations=5)&rim
b=np.where(wide,soft*np.clip(nd.gaussian_filter((a>.5).astype(float),3)*1.7,0,1),a);b=np.where(hair&~wide&~sol,0,b)
cor=np.minimum(m,np.array([44,40,42.]));t=np.clip(nd.gaussian_filter(rim.astype(float),1.5),0,1)[...,None]*hair[...,None];m=m*(1-t)+cor*t;a=nd.gaussian_filter(b,.45)*rim+b*~rim
S=.98;px,py=int(318*K),int(345*K)
P=Image.fromarray(np.dstack([m,a*255]).clip(0,255).astype('uint8'),'RGBA');P=P.resize((int(P.width*S*K),int(P.height*S*K)),Image.LANCZOS)
yy,xx=np.mgrid[0:H*K,0:W*K]/K
g=np.exp(-(((xx-690)/520)**2+((yy-560)/520)**2));c0,c1=np.array([8,17,15.]),np.array([34,78,64.])
cl=lambda s:(lambda z:(z-z.mean())/z.std())(np.kron(nd.gaussian_filter(rng.standard_normal((H//2+1,W//2+1)),s),np.ones((4,4)))[:H*K,:W*K])
tex=nd.gaussian_filter(cl(26)*.6+cl(9)*.25,3)
bg=c0+(c1-c0)*(g*(1+.13*tex))[...,None]+tex[...,None]*1.2
im=Image.fromarray(bg.clip(0,255).astype('uint8')).convert('RGBA')
GOLD=(244,196,72)
d=ImageDraw.Draw(im);f=F(262,800)
def row(t,y):
    x=62*K
    for ch in t:
        b=d.textbbox((0,0),ch,font=f);d.text((x-b[0],y*K-b[1]),ch,font=f,fill=GOLD);x+=b[2]-b[0]+14*K
    return x
r=max(row('20',430),row('27',716));
f2=F(33,400);t='THE YEAR WE BUILD';tw=d.textlength(t,f2);sz=33*(r-14*K-62*K)/tw;f2=F(sz,400);d.text((62*K,665*K),t,font=f2,fill=(240,244,240),anchor='lm')
sh=Image.new('L',im.size,0);sh.paste(P.getchannel('A'),(px-14*K,py+16*K));sh=sh.filter(ImageFilter.GaussianBlur(30*K));im.paste((3,8,7),(0,0),sh.point(lambda v:int(v*.5)))
im.paste(P,(px,py),P)
fade=np.clip((yy-1010)/250,0,1)**1.25;k=np.array(im.convert('RGB')).astype(float);k=k*(1-fade[...,None])+np.array([5,10,9.])*fade[...,None]
k+=nd.zoom(rng.standard_normal((H,W)),K,order=0)[...,None]*2.0
base=Image.fromarray(k.clip(0,255).astype('uint8'))
for n,h in(('ig','@defi_ring_master'),('x','@RolandDivine2'),('li','Roland Divine')):
    i=base.copy();d=ImageDraw.Draw(i)
    for j,t in enumerate(('HAPPY','NEW','YEAR')):d.text((990*K,(92+j*40)*K),t,font=F(31,350),fill=(240,244,240),anchor='rm')
    d.text((62*K,1282*K),h,font=F(26,500),fill=(225,232,226),anchor='lm')
    i.resize((W,H),Image.LANCZOS).save(f'hny-{n}.jpg',quality=95,subsampling=0)
