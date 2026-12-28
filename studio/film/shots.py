from scene import *
import scene as S
SH=[]
def shot(n):
    def d(f):SH.append((f.__name__,n,f));return f
    return d
V=52. # m/s
def drive(car,n,y0=0,v=V,x=lambda t:0,z=lambda t:0,yaw=None,extra=None):
    for f in range(-1,n+2):
        t=f/FPS;xx=x(t);dx=(x(t+.02)-x(t-.02))/.04;yw=-math.atan2(dx,v) if yaw is None else yaw(t)
        ddx=(x(t+.08)-2*x(t)+x(t-.08))/.0064
        e=extra(t) if extra else {}
        k=dict(z=z(t),yaw=yw,roll=max(-.06,min(.06,ddx*.0022)),pitch=.006*noise.noise((f*.4,1,1)),steer=-max(-.3,min(.3,ddx*.01)));k.update(e)
        car.key(f,xx,y0+v*t,**k)
def interior(neon=True,n=72):
    # dark cockpit wall with passing city light
    world((.006,.009,.016))
    for i,c in enumerate([(1,.45,.12),(.1,.7,1),(1,.08,.35)]):
        l=light('AREA',(1.6*(-1)**i,0,1.4),1,c,.7)
        for k in range(0,n+20,4):
            u=((k+i*9)%26)/26;l.location=((-1)**i*1.5,-1.6+3.6*u,1.1);l.rotation_euler=(Vector((0,0,.1))-l.location).to_track_quat('-Z','Y').to_euler()
            l.data.energy=.02+22*math.sin(math.pi*u)**2;l.keyframe_insert('location',frame=k);l.keyframe_insert('rotation_euler',frame=k);l.data.keyframe_insert('energy',frame=k)
def pulse(H,n,base,rate=1.6,amt=.07):
    m=S._m['heartm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for f in range(0,n+2):
        ph=(f/FPS*rate)%1;b=math.exp(-((ph-.1)/.05)**2)+.6*math.exp(-((ph-.3)/.06)**2)
        s=base*(1+amt*b);H.scale=(s,s,s*(1-.03*b));H.keyframe_insert('scale',frame=f);m.default_value=.05+.28*b;m.keyframe_insert('default_value',frame=f)
@shot(72)
def s01(n):
    interior(n=n);p=empty();H=organ_box(p,detail=True);pulse(H,n,1.25)
    box((0,.1,-.22),(2,1.4,.12),mat('seat',(.02,.02,.024),.5,coat=.2),bevel=.05);box((0,.75,.3),(2,.2,1.3),mat('seat',(.02,.02,.024),.5),rot=(-.2,0,0),bevel=.08)
    box((0,-.02,.0),(.05,.33,.33),mat('strap',(.5,.03,.02),.7),p,bevel=.004).location=(.16,0,0)
    c=Cam(50,.85,2.2)
    for f in range(0,n+1,3):t=f/n;c.key(f,Vector((-.32+.18*t,-1.15+.35*t,.14))+shake(f,.006),(0,0,.005),.03)
@shot(48)
def s02(n):
    interior(n=n);r=courier(box_=False);r.location=(0,0,-1.72);r.rotation_euler=(0,0,math.pi)
    box((0,.5,-.1),(.6,.18,1.0),mat('seat',(.02,.02,.024),.5),bevel=.08);box((0,2,.0),(5,.1,4),mat('dark',(.01,.012,.016),.6))
    light('AREA',(-.9,-.7,.35),16,(.35,.75,1),.5,look=(0,0,0));light('AREA',(.8,.3,.3),22,(1,.08,.05),.4,look=(0,0,0));light('AREA',(-.55,-1.5,.1),15,(.55,.8,1),.7,look=(0,0,0));light('AREA',(-.5,.6,.7),14,(.2,.7,1),.3,look=(0,0,.05))
    c=Cam(58,.9,2.4)
    for f in range(0,n+1,3):t=f/n;c.key(f,Vector((.34-.22*t,-1.05+.08*t,.06))+shake(f,.01),(0,0,.03),-.04)
    for f in range(0,n+1,4):keyo(r,f,rot=(0,0,math.pi+.55-.62*min(1,f/22)))
def smoke(x,y,n,seed,car=None):pass
@shot(72)
def s03(n):
    world();city(-60,260,3);car=Car()
    def ypos(t):return 0 if t<.9 else 9*(t-.9)**2
    for f in range(-1,n+2):
        t=f/FPS;w=0 if t<.35 else (t-.35)*75;y=ypos(t);car.key(f,.25*math.sin(max(0,t-.4)*7)*max(0,1-t/2.6),y,yaw=.05*math.sin(max(0,t-.4)*7)*max(0,1-t/2.8),pitch=.022*min(1,max(0,t-.8)*4),spin=w+y/.35)
    b=car.tl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for f,v in((0,2),(7,2),(8,45),(20,45),(23,14)):b.default_value=v;b.keyframe_insert('default_value',frame=f)
    sparks(lambda f:(random.choice((-.9,.9)),ypos(f/FPS)-1.5,.05),60,2,12,60,8,.4,(0,-1,.3),(1,.6,.25))
    c=Cam(30)
    for f in range(0,n+1,2):t=f/n;c.key(f,Vector((1.55-.5*t,-5.2-.6*t,.42+.1*t))+shake(f,.03+.04*(t>.3)),(0,ypos(f/FPS)*.75,.62+.2*t),.05*t)
@shot(72)
def s04(n):
    world();city(-40,260,11);car=Car();x=lambda t:1.2;drive(car,n,0,x=x)
    a=traffic(-4.4,40,(.4,.42,.45));b=traffic(-4.6,95,(.05,.08,.3),kind=1)
    for f in(0,n):
        for o,y in((a,40),(b,95)):keyo(o,f,(o.location.x,y+18*f/FPS,0))
    c=Cam(25)
    for f in range(0,n+1,2):t=f/n;y=V*f/FPS;c.key(f,Vector((5.2-1.2*t,y+4.6-6.6*t,.6+.35*t))+shake(f,.05),(1.2,y+.1-.5*t,.6),.08-.12*t)
weave=lambda t:3.2*math.sin(t*2.5+.4)
@shot(60)
def s05(n):
    world();city(-60,260,21);car=Car();drive(car,n,0,x=weave)
    for i,(x,y,k) in enumerate(((-3.4,28,0),(3.8,58,1),(-3.6,92,0),(4.2,14,0),(3.6,118,0))):
        o=traffic(x,y,[(.35,.36,.4),(.03,.05,.12),(.4,.25,.02)][i%3],kind=k)
        for f in(0,n):keyo(o,f,(x,y+14*f/FPS,0))
    c=Cam(38)
    for f in range(0,n+1,2):t=f/n;y=V*f/FPS;c.key(f,Vector((weave(f/FPS)*.35+.8,y+8.5-1.6*t,.62))+shake(f,.07),(weave(f/FPS)*.85,y,.75),.05*math.sin(t*6))
@shot(60)
def s06(n):
    world();city(-30,330,33);car=Car();wx=lambda t:2.3*math.sin(t*2.9+1.6);drive(car,n,0,x=wx)
    for i in range(9):
        x=(-5.2,5.2)[i%2];y=20+i*15
        o=traffic(x,y,[(.35,.36,.4),(.03,.05,.12),(.4,.25,.02)][i%3],kind=i%2)
        for f in(0,n):keyo(o,f,(x,y+16*f/FPS,0))
    c=Cam(28)
    for f in range(0,n+1,2):t=f/n;y=V*f/FPS;c.key(f,Vector((wx(f/FPS-.12)*.8,y-6.6,1.75))+shake(f,.07),(wx(f/FPS+.1)*.9,y+6,.9),-.02*wx(f/FPS+.2))
def jack(o,n,y0,v=17,a0=0,a1=1.45,T=2.0):
    for f in range(0,n+1,2):
        t=f/FPS;u=min(1,t/T);u=u*u*(3-2*u);keyo(o,f,(-1.5+1.5*u,y0+v*t*(1-.35*u),0),(0,-.10*math.sin(u*3.1),a0+(a1-a0)*u))
@shot(72)
def s07(n):
    world();city(-30,330,41);car=Car();x=lambda t:1.4*(1-min(1,t/2));drive(car,n,0,32,x=x);tr=truck();jack(tr,n,66,T=2.4)
    sparks(lambda f:(random.uniform(-5,5),66+15*f/FPS+random.uniform(-2,2),.1),150,5,10,72,8,.5,(0,-.3,.5))
    c=Cam(30)
    for f in range(0,n+1,2):t=f/n;y=32*f/FPS;c.key(f,Vector((.3,y-6.6+1.4*t,1.35-.35*t))+shake(f,.05+.08*t),(.9-.7*t,y+12,1.2+.6*t),.06*t)
@shot(72)
def s08(n):
    # slow motion slide beneath the trailer
    world((.016,.026,.045));city(-50,110,47);car=Car();tr=truck();tr.location=(0,6,.42);tr.rotation_euler=(0,.03,math.pi/2);v=8.5
    for f in range(-1,n+2):t=f/FPS;y=-6.5+v*t;car.key(f,.6,y,z=-.0,yaw=1.05-.25*t/3,roll=-.03,steer=-.4,spin=y*1.2)
    sparks(lambda f:(.6+random.uniform(-1.6,1.6),-6.5+v*f/FPS-.7,.06),170,8,0,70,3.2,1.0,(0,-1,.45))
    light('AREA',(-6,6,.6),160,(.2,.65,1),3,look=(0,6,.8));light('AREA',(5,14,2),320,(1,.4,.12),3,look=(0,5,.6))
    c=Cam(30)
    for f in range(0,n+1,2):t=f/n;c.key(f,Vector((-5.9+1.2*t,-2.8+13.5*t,.42))+shake(f,.015),(.5,-6.1+25.0*t,.85),-.05)
def flash(b,frames,base,hi):
    b.inputs[1].default_value=base;b.inputs[1].keyframe_insert('default_value',frame=0)
    for f0 in frames:
        for d,v in((-1,base),(0,hi),(2,hi*.25),(3,hi*.8),(7,base)):b.inputs[1].default_value=v;b.inputs[1].keyframe_insert('default_value',frame=f0+d)
@shot(72)
def s09(n):
    bridge_light()
    w=world(storm=True);flash(w,(22,52),1.6,9);bridge(-60,400,(60,260));sea();skyline(560,5,46,520);skyline(-160,6,30,420)
    car=Car();drive(car,n,-30,V*1.1);sun=light('SUN',(0,0,100),.01,(.7,.82,1),.05,rot=(.7,-.5,.3))
    for f0 in(22,52):
        for d,v in((-1,.01),(0,5),(2,1),(3,4),(7,.01)):sun.data.energy=v;sun.data.keyframe_insert('energy',frame=f0+d)
    c=Cam(24)
    for f in range(0,n+1,3):t=f/n;y=-30+V*1.1*f/FPS;c.key(f,Vector((30-9*t,-72+66*t,11+15*t))+shake(f,.1),(0,20+90*t,17+4*t),.05)
@shot(48)
def s10(n):
    world(storm=True);bridge_light();bridge(-20,190,(400,600));car=Car();drive(car,n,0,V)
    sparks(lambda f:(1.02,V*f/FPS-1.5,.06),40,9,0,48,12,.25,(.25,-1,.25),(.7,.85,1))
    light('AREA',(2.4,-.4,.9),60,(.5,.75,1),.8,car.root,rot=(0,math.radians(65),0))
    c=Cam(40)
    for f in range(0,n+1,1):t=f/n;y=V*f/FPS;c.key(f,Vector((2.15,y-3.0+.7*t,.34))+shake(f,.03),(.88,y-.6,.42),.07)
def collapse(segs,a,b,n):
    """the crack runs at y=a+b*t; a segment drops once it is passed"""
    rnd=random.Random(3)
    for s in segs:
        y=s.location.y;t0=(y-a)/b;rx,ry,sg=rnd.uniform(-.7,.25),rnd.uniform(-.6,.6),rnd.uniform(-1.2,1.2)
        for f in range(0,n+3,2):
            t=f/FPS-t0
            if t<0:
                sh=.05*max(0,1+t*3)*noise.noise((f*.9,y,0));keyo(s,f,(0,y,sh),(0,sh*.06,0));continue
            keyo(s,f,(sg*t,y,-9*t-26*t*t),(rx*t*1.3,ry*t*1.3,.05*sg*t))
def bridge_light():
    light('SUN',(0,0,100),1.5,(.45,.65,1),.12,rot=(.75,.55,.2))
VC=31.
CRACK={'s11':(-24,VC+4.5),'s12':(-11,VC+1.6),'s13':(-10,VC+1.0)}
def deb(a,b,n,seed,cnt,step=10):
    k=0
    while a+k*step<a+b*n/FPS:
        debris(0,a+k*step,.5,cnt,seed+k,max(1,int(k*step/b*FPS)),6.5,7,.85,min(n+3,int(k*step/b*FPS)+44));k+=1
@shot(72)
def s11(n):
    w=world(storm=True);flash(w,(4,),1.6,9);seg=bridge(-110,170,(-60,300));sea();skyline(-420,6,40,480);bridge_light()
    car=Car();drive(car,n,0,VC);collapse(seg,*CRACK['s11'],n);deb(*CRACK['s11'],n,0,15)
    c=Cam(27)
    for f in range(0,n+1,2):t=f/n;y=VC*f/FPS;c.key(f,Vector((-2.8,y+8.6,2.6+2.6*t))+shake(f,.10),(.6,y-7,-.6),.05)
@shot(96)
def s12(n):
    w=world(storm=True);flash(w,(50,),1.6,9);seg=bridge(-90,220,(-30,150));sea();skyline(-420,6,40,480);bridge_light()
    wx=lambda t:2.4*math.sin(t*1.9);car=Car();drive(car,n,0,VC,x=wx);collapse(seg,*CRACK['s12'],n);deb(*CRACK['s12'],n,20,16)
    c=Cam(24)
    for f in range(0,n+1,2):t=f/n;y=VC*f/FPS;c.key(f,Vector((wx(f/FPS)*.5+4.2-7*t,y+8.0-.8*t,5.6-2.4*t))+shake(f,.12),(wx(f/FPS)*.7,y-6,-1.0+.6*t),.10-.2*t)
@shot(72)
def s13(n):
    w=world(storm=True);flash(w,(30,),1.6,9);seg=bridge(-80,190,(-60,120));sea();skyline(-420,6,40,480);skyline(60,14,26,300,-330);bridge_light()
    car=Car();drive(car,n,0,VC);collapse(seg,*CRACK['s13'],n);deb(*CRACK['s13'],n,40,16)
    c=Cam(25)
    for f in range(0,n+1,2):t=f/n;y=VC*f/FPS;c.key(f,Vector((19-4*t,y+8-3*t,9.0-2.5*t))+shake(f,.14),(0,y-4.6,1.2),-.08+.10*t)
@shot(48)
def s14(n):
    interior(n=n);p=empty();H=organ_box(p,detail=True);pulse(H,n,1.25,2.6,.1)
    box((0,.1,-.22),(2,1.4,.12),mat('seat',(.02,.02,.024),.5,coat=.2),bevel=.05);box((0,.75,.3),(2,.2,1.3),mat('seat',(.02,.02,.024),.5),rot=(-.2,0,0),bevel=.08)
    for f in range(0,n+1,1):keyo(p,f,shake(f*2.2,.02),tuple(shake(f*2,.06,4)))
    c=Cam(75,.8,2)
    for f in range(0,n+1,1):t=f/n;c.key(f,Vector((.12,-.95+.22*t,.05))+shake(f*2,.022,3),(0,0,0),.06)
RAMP=(150,14,1.7)
def ramp(segs,y0,zmax,ang):
    for s in segs:
        if s.location.y>y0:s.location.z=-900
@shot(72)
def s15(n):
    w=world(storm=True);flash(w,(40,),1.6,9);seg=bridge(-40,300,(230,420));sea();skyline(560,5,46,520);bridge_light()
    for s in seg:
        if 140<s.location.y<188:s.location.z=-300
        if 128<s.location.y<140:s.rotation_euler=(.13,0,0);s.location.z=.62
    debris(0,142,.2,30,60,4,5,6,1.0,n+30)
    car=Car();drive(car,n,-20,46);c=Cam(26)
    for f in range(0,n+1,2):t=f/n;y=-20+46*f/FPS;c.key(f,Vector((-1.5+.7*t,y-7.0-.6*t,1.7+3.4*t))+shake(f,.09),(.1,y+9,.7),-.04)
@shot(144)
def s16(n):
    w=world(storm=True);flash(w,(46,100),1.6,9);seg=bridge(-60,120,(90,280));sea();skyline(560,5,46,520);bridge_light()
    for s in seg:
        if -1<s.location.y<34:s.location.z=-300
        if -12<s.location.y<0:s.rotation_euler=(.13,0,0);s.location.z=.62
    T=n/FPS;pos=lambda t:(-5+44*t/T, 1.25+13.2*(t/T)-14.2*(t/T)**2)
    car=Car();deploy(car,6,30,n=n+2,rate=16);th=S._m['thr'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for f,v in((0,14),(10,14),(16,70),(60,40)):th.default_value=v;th.keyframe_insert('default_value',frame=f)
    for f in range(-1,n+2):
        t=f/FPS;y,z=pos(t);car.key(f,0,y,z=z,yaw=.05*math.sin(t),pitch=.14-.26*t/T,roll=.05*math.sin(t*.8),spin=t*16)
    debris(0,1,-.5,26,71,0,2.4,6,.9,n+20);debris(0,34,-.5,18,72,30,2,6,.8,n+20)
    light('AREA',(-10,16,1),1500,(.35,.65,1),6,look=(0,16,3));light('AREA',(8,28,9),1300,(1,.42,.14),5,look=(0,16,3))
    c=Cam(28)
    for f in range(0,n+1,3):t=f/n;y,z=pos(f/FPS);c.key(f,Vector((-9.3+1.6*t,y+6.0-8.6*t,z+1.5-3.4*math.sin(math.pi*min(1,t*1.25)**.8)+.6*t))+shake(f,.02),(0,y+.2,z+.55),.12-.18*t)
@shot(48)
def s17(n):
    w=world(storm=True);flash(w,(3,),1.6,8);bridge(-40,240,(120,300));sea();skyline(560,5,46,520);bridge_light();car=Car();deploy(car,-40,-20,10,26,n=n+2,rate=16);v=44
    for f in range(-1,n+2):
        t=f/FPS;h=max(0,1.5-9*t) if t<.17 else .28*math.exp(-(t-.17)*5)*abs(math.sin((t-.17)*11));car.key(f,.25*math.sin(t*5),v*t,z=h,yaw=.10*math.sin(t*7)*math.exp(-t),pitch=-.09*math.exp(-t*5)*math.cos(t*16),roll=.03*math.sin(t*11),spin=v*t/.35)
    sparks(lambda f:(random.uniform(-.9,.9),v*f/FPS+random.uniform(-2,2),.08),260,17,4,30,11,.5,(0,-.9,.45))
    c=Cam(30)
    for f in range(0,n+1,1):t=f/n;y=v*f/FPS;c.key(f,Vector((2.4-.6*t,y+6.4,.5))+shake(f,.05+.22*math.exp(-abs(f-4)*.25)),(0,y,.8),-.07)
def hospital(y=0):
    skyline(y+150,9,30,360);skyline(y+60,12,14,300)
    lit=mat('hall',(.8,.95,1),.4,emit=1.5,ecol=(.75,.93,1));wall=mat('hwall',(.13,.15,.17),.5);white=mat('sgn',(1,1,1),.4,emit=9);blue=mat('hb',(.05,.35,1),.4,emit=8)
    box((0,y,-.05),(60,90,.1),wet());box((-14,y+16,9),(20,8,18),windows('win2',(.6,.75,1),.45,2));box((14,y+16,9),(20,8,18),windows('win2',(.6,.75,1),.45,2));box((0,y+16.6,11),(9,8,14),windows('win0',(.25,.55,1),.5,0))
    box((0,y+13.2,2),(7.4,.2,4),lit);box((0,y+10.6,4.4),(13,6.5,.5),wall,bevel=.06);box((0,y+7.32,4.4),(12.6,.08,.12),blue)
    for sx in(1,-1):box((sx*6,y+7.8,2.1),(.35,.35,4.2),wall)
    for x in(-3.7,-1.25,1.25,3.7):box((x,y+13.05,2),(.12,.1,4),wall)
    text('EMERGENCY',(0,y+7.25,5.35),1.35,mat('red',(1,.06,.04),.4,emit=14));text('H',(0,y+12.4,12.5),4,blue)
    light('AREA',(0,y+12.6,2.2),420,(.8,.94,1),5,rot=(math.radians(-90),0,0));light('AREA',(0,y+9.5,4.1),260,(.85,.95,1),5,rot=(0,0,0))
    for sx in(1,-1):
        for yy in(-18,-4):box((sx*13,y+yy,3.5),(.14,.14,7),wall);box((sx*12,y+yy,7),(1.8,.3,.1),mat('lampm',(1,.7,.35),.4,emit=45,ecol=(1,.66,.32)))
@shot(72)
def s18(n):
    world((.02,.032,.055));hospital(0);car=Car()
    for f in range(-1,n+2):
        t=f/FPS;u=min(1,t/2.7);e=1-(1-u)**2.2;a=1.45*math.sin(min(1,u*1.15)*math.pi/2);car.key(f,-15+15*e,-24+25.5*e,yaw=-.55*(1-u)+a*1.0,roll=-.05*(1-u),steer=-.5*(1-u),spin=e*50)
    P=lambda f:(-15+15*(1-(1-min(1,f/FPS/2.7))**2.2),-24+25.5*(1-(1-min(1,f/FPS/2.7))**2.2))
    sparks(lambda f:(P(f)[0]+random.uniform(-1,1),P(f)[1]-1,.05),90,18,0,50,5,.5,(-.4,-.8,.3),(.8,.9,1))
    c=Cam(26)
    for f in range(0,n+1,2):t=f/n;p=P(f);c.key(f,Vector((6.5-2.5*t,-14+2*t,.55+.3*t))+shake(f,.04),(p[0]*.92,p[1]*.9+.6*t,1.0+.5*t),-.06+.06*t,lens=48-22*min(1,t*1.5))
@shot(96)
def s19(n):
    world((.02,.032,.055));hospital(0);car=Car();car.key(0,3.1,.4,yaw=1.45,spin=0)
    N_=8;runs=[courier(pose='run',phase=2*math.pi*k/N_) for k in range(N_)]
    for f in range(0,n+1):
        k=int(f/2.2)%N_;y=-2.6+3.35*f/FPS*1.05
        for i,r in enumerate(runs):
            r.location=(-1.1+.25*min(1,f/60),y,.05*abs(math.sin(math.pi*f/8.8))) ;r.keyframe_insert('location',frame=f)
            r.hide_render=(i!=k)
            for ch in r.children_recursive:ch.hide_render=(i!=k);ch.keyframe_insert('hide_render',frame=f)
    for x in(-1.7,.5):
        md=courier(pose='stand',box_=False,medic=True);md.location=(x,12,0);md.rotation_euler=(0,0,math.pi)
        for f in(0,n):keyo(md,f,(x,12.4-1.2*f/n,0))
    c=Cam(40)
    for f in range(0,n+1,2):t=f/n;c.key(f,Vector((-2.6+.9*t,-8.6+5.2*t,1.0+.3*t))+shake(f,.05),(-.6,6,1.75),.02)
@shot(72)
def s20(n):
    world((.02,.03,.04));p=empty();H=organ_box(p,detail=True)
    m=S._m['heartm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for f in range(0,n+2):
        b=sum(math.exp(-((f-q)/1.6)**2)+.6*math.exp(-((f-q-5)/2)**2) for q in(30,50));s=1.25*(1+.1*b);H.scale=(s,s,s);H.keyframe_insert('scale',frame=f);m.default_value=.02+.32*b;m.keyframe_insert('default_value',frame=f)
    box((0,0,-.2),(3,1.6,.1),mat('table',(.45,.5,.52),.25,.8));box((0,2.2,.6),(6,.1,4),mat('thw',(.05,.12,.14),.6))
    light('AREA',(0,-.3,1.5),42,(.85,.97,1),.8,rot=(0,0,0));light('AREA',(-1.5,.9,.6),35,(.1,.7,.9),.6,look=(0,0,0))
    c=Cam(55,.9,2.4)
    for f in range(0,n+1,3):t=f/n;c.key(f,Vector((.22-.2*t,-1.25+.42*t,.16-.1*t)),(0,0,0.0),0)
