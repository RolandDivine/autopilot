"""Plays scores with real recorded instruments (VSCO 2 Community Edition, CC0: free for any use).
Clone once: git clone --depth 1 https://github.com/sgossner/vsco-2-ce $VSCO"""
import os,re,glob,functools,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfiltfilt,resample_poly
SR=44100;V=os.environ.get('VSCO','/home/claude/sgossner/vsco-2-ce');rng=np.random.default_rng(11)
P=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
DIR=dict(cello='Strings/Cello Section/pizzT',cellosp='Strings/Cello Section/spic',cellosus='Strings/Cello Section/susvib',cellotr='Strings/Cello Section/trem',vla='Strings/Viola Section/pizz',vlasp='Strings/Viola Section/spic',vlasus='Strings/Viola Section/susvib',vlatr='Strings/Viola Section/trem',vln='Strings/Violin Section/Pizz',vlnsp='Strings/Violin Section/Spic',vlnsus='Strings/Violin Section/susVib',vlntr='Strings/Violin Section/Trem',bass='Strings/Solo Contrabass/Pizz',basssus='Strings/Solo Contrabass/SusVib',marimba='Percussion/Marimba',glock='Percussion/Glock',harp='Strings/Harp',horn='Brass/F Horn/sus',clar='Woodwinds/Clarinet/stac',flute='Woodwinds/Flute/susvib',piano='Keys/Upright Nr1')
DYN={'pp':1,'mp':2,'mf':2,'f':3}
def filt(x,lo=None,hi=None,o=2):
    if lo:x=sosfiltfilt(butter(o,lo/(SR/2),'high',output='sos'),x,axis=0)
    if hi:x=sosfiltfilt(butter(o,hi/(SR/2),'low',output='sos'),x,axis=0)
    return x
@functools.lru_cache(None)
def wav(p,thr=.03):
    x,s=sf.read(p,dtype='float64',always_2d=True)
    if s!=SR:x=resample_poly(x,SR,s,axis=0)
    if x.shape[1]==1:x=np.repeat(x,2,1)
    x=x[:,:2];e=np.abs(x).max(1);i=int(np.argmax(e>e.max()*thr));return x[max(0,i-90):]
def f0(x):
    y=x[int(.05*SR):int(.05*SR)+16384].mean(1);y=y-y.mean();a=np.fft.irfft(np.abs(np.fft.rfft(y*np.hanning(len(y)),65536))**2)[:3000];a/=a[0]
    lo=20;pk=[i for i in range(lo,2200) if a[i]>a[i-1] and a[i]>=a[i+1] and a[i]>.55*a[lo+int(np.argmax(a[lo+10:2200]))+10]];return SR/pk[0] if pk else 0
@functools.lru_cache(None)
def bank(k):
    L=[]
    for p in sorted(glob.glob(f'{V}/{DIR[k]}/*.wav')):
        b=os.path.basename(p);m=re.search(r'_([A-G]#?)(-?\d)_',b.replace('.wav','_'))
        if not m:continue
        v=re.search(r'_v(\d)',b);v=int(v.group(1)) if v else DYN.get((re.search(r'_(pp|mp|mf|f)_',b.replace('.wav','_')) or [0,'mf'])[1],2)
        L.append([12*(int(m[2])+1)+P[m[1][0]]+('#' in m[1]),v,p])
    if not L:raise SystemExit('no samples '+k)
    ns=sorted({l[0] for l in L});votes=[]
    for n in ns[len(ns)//4:3*len(ns)//4+1][:7]:
        p=[l for l in L if l[0]==n][-1][2];f=f0(wav(p))
        if f:votes.append(round((69+12*np.log2(f/440)-n)/12))
    o=12*max(set(votes),key=votes.count) if votes else 0
    return [(n+o,v,p) for n,v,p in L]
last={}
def note(k,m,vel=.6,dur=None,rel=.12):
    B=bank(k);n=min({b[0] for b in B},key=lambda q:(abs(q-m),q));C=[b for b in B if b[0]==n];vs=sorted({c[1] for c in C});v=vs[min(len(vs)-1,int(vel*len(vs)))];C=[c for c in C if c[1]==v]
    c=C[(last.get((k,n),-1)+1)%len(C)];last[(k,n)]=last.get((k,n),-1)+1;x=wav(c[2]);r=2**((m-n)/12)
    if abs(r-1)>1e-4:
        t=np.arange(0,len(x)-1,r);i=t.astype(int);f=(t-i)[:,None];x=x[i]*(1-f)+x[np.minimum(i+1,len(x)-1)]*f
    if dur:
        n_=min(len(x),int((dur+rel)*SR));x=x[:n_].copy();q=min(n_,int(rel*SR));x[-q:]*=np.cos(np.linspace(0,np.pi/2,q))[:,None]**2
    s=x[:int(.6*SR)];return x/(np.sqrt((s**2).mean())+1e-6)*.1*(.25+vel)
def hit(name,g=1,cut=None,i=0):
    p=sorted(glob.glob(f'{V}/{name}'));x=wav(p[i%len(p)]);x=x/np.abs(x).max()*.5*g
    if cut:x=x[:int(cut*SR)].copy();q=min(len(x),int(.25*SR));x[-q:]*=np.linspace(1,0,q)[:,None]**2
    return x
class Bus:
    def __init__(s,D):s.N=int(D*SR);s.b=np.zeros((s.N+SR*6,2))
    def put(s,x,at,g=1,pan=0):
        i=int(at*SR)
        if i<0:x=x[-i:];i=0
        x=x[:len(s.b)-i];s.b[i:i+len(x)]+=x*g*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414
def hall(x,wet=.2,rt=1.6):
    n=int(rt*1.3*SR);t=np.arange(n)/SR;ir=rng.standard_normal((n,2))*np.exp(-6.9*t/rt)[:,None];ir=filt(ir,220,5200,1);ir[:int(.018*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
    return x+wet*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
