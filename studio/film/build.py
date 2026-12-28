"""The car assembling itself, step by step. build.py OUT SPP W H STEP(all|eN|f1,f2)"""
import sys,os,time,random,math
sys.path.insert(0,'/home/claude/film')
import scene as S
from scene import *
N_=960
STEPS=[(0,'BATTERY & FLOOR'),(3,'BRAKES, WHEELS, TYRES'),(7,'FOUR LIFT FANS'),(10.5,'THE CABIN'),(17,'THE BODY'),(20.5,'LIGHTS, GRILLES, VENTS'),(24.5,'GLASS & SOLAR ROOF'),(29,'THRUSTERS & DETAILS'),(33,'POWER ON'),(36,'')]
EV=[]  # (arrival time, weight) for the sound
def ease(u):u=max(0,min(1,u));return 1-(1-u)**3.2
def fly(o,t0,off,d=.75,rot=(0,0,0),w=.5,snd=True):
    """bring o in from an offset; hidden before t0"""
    L=o.location.copy();R=o.rotation_euler.copy();f0=t0*FPS
    if snd:EV.append((t0+d*.78,w))
    if t0>0:
        S_=o.scale.copy();o.scale=(0,0,0);o.keyframe_insert('scale',frame=f0-1);o.scale=S_;o.keyframe_insert('scale',frame=f0)
    n=max(4,int(d*FPS))
    for k in range(n+1):
        u=ease(k/n);o.location=L+Vector(off)*(1-u);o.rotation_euler=Euler([R[i]+rot[i]*(1-u) for i in range(3)]);o.keyframe_insert('location',frame=f0+k);o.keyframe_insert('rotation_euler',frame=f0+k)
def stage():
    world((.010,.013,.020));fl=mat('floor',(.012,.014,.018),.16,0,coat=.4)
    box((0,0,-.05),(60,60,.1),fl)
    ln=mat('gridl',(.05,.35,.5),.4,emit=.55,ecol=(.05,.5,.75))
    for k in range(-5,6):box((k*1.6,0,.001),(.012,18,.002),ln);box((0,k*1.6,.001),(18,.012,.002),ln)
    tube=mat('tube',(1,1,1),.3,emit=7,ecol=(.86,.93,1))
    for x in(-2.6,0,2.6):box((x,0,4.4),(.34,8,.05),tube)
    for sx in(1,-1):box((sx*7,0,2.0),(.06,.18,4),mat('tubeb',(1,1,1),.3,emit=8,ecol=(.1,.55,1) if sx>0 else (1,.12,.1)));
    for y in(-9,9):
        for x in(-6,-3,3,6):box((x,y,2),(.07,.07,4),mat('tubec',(1,1,1),.3,emit=4,ecol=(.2,.5,1)))
    light('AREA',(0,.5,4.2),210,(.92,.96,1),4.5,rot=(0,0,0));light('AREA',(-5,3.5,2.6),130,(.6,.78,1),2.5,look=(0,0,.5));light('AREA',(5,-3,2.4),110,(1,.72,.55),2.5,look=(0,0,.5));light('AREA',(2.5,6,2),90,(1,1,1),2,look=(0,1,.5))
    light('AREA',(-1.5,-6.5,2.2),150,(.85,.92,1),3,look=(0,-1,.6))
    for o in D.objects:
        if o.type=='LIGHT':o.visible_glossy=False;o.data.energy*=1.75
def build():
    stage();car=Car();car.root.keyframe_insert('location',frame=0);G={}
    for o in D.objects:
        if o.type=='MESH':G.setdefault(o.name.split('.')[0],[]).append(o)
    def g(n):return G.get(n,[])
    # flip space: nose is -y, up is z
    for o in g('battery'):fly(o,.15,(0,0,-0.0),.1,snd=False)
    fly(g('battery')[0],.0,(0,3.4,0),.9,w=.6);fly(g('aero')[0],1.1,(0,0,2.6),1.1,w=1)
    t=3.0
    for i,(st,sp,ax,sd) in enumerate(car.wheels):
        out=1 if True else 0
        for c in sp.children:pass
        fly(st,t+i*.42,(sd*2.6,0,0),.7,w=.55)
        for k in range(0,20):sp.rotation_euler=(sd*(1-ease(k/19))*7,0,0);sp.keyframe_insert('rotation_euler',frame=(t+i*.42)*FPS+k)
    # discs from the design, drawn at each hub
    B=stl('brake_front_right',mat('disc',(.3,.3,.32),.35,1));bb=[Vector(b) for b in B.bound_box]
    q=Matrix.Rotation(math.pi/2,4,'Y') if max(b.x for b in bb)-min(b.x for b in bb)>.2 else Matrix.Identity(4);B.data.transform(q)
    for i,(st,sp,ax,sd) in enumerate(car.wheels):
        d=B.copy();C.scene.collection.objects.link(d);d.parent=car.flip;d.location=((.85 if ax=='front' else .835)*sd,(-1.42 if ax=='front' else 1.38),.345 if ax=='front' else .355)
        if sd<0:d.rotation_euler=(0,0,math.pi)
        fly(d,2.35+i*.12,(sd*1.2,0,0),.5,w=.25)
    D.objects.remove(B)
    # hub material stays; trays with their rotors
    for i,(e,sd) in enumerate(car.trays):fly(e,7.1+i*.9,(sd*3.2,0,0),1.0,w=.8)
    for i,(r,q) in enumerate(car.rotors):fly(r,8.7+i*.28,(0,0,1.8),.6,(0,0,8*q),w=.4)
    fly(g('cabin_trim')[0],10.6,(0,-.6,2.2),.9,w=.7)
    for i,o in enumerate(g('shells')):fly(o,11.6+i*.35,(0,0,2.4),.7,(0,0,.8*(-1)**i),w=.55)
    for i,o in enumerate(g('pads')):fly(o,12.7+i*.3,(0,-.5,1.8),.6,w=.35)
    for i,o in enumerate(g('belts')):fly(o,13.5+i*.25,(0,-.3,1.4),.5,w=.25)
    fly(g('yoke')[0],14.1,(0,.9,1.0),.6,(0,0,0),w=.35);fly(g('controls')[0],14.6,(0,0,1.4),.5,w=.25)
    fly(g('displays')[0],15.0,(0,.7,1.0),.6,w=.3);fly(g('graphics')[0],15.7,(0,0,.0),.1,w=.2)
    fly(g('door_cards')[0],15.4,(0,0,1.8),.6,w=.35);fly(g('roll_bar')[0],16.1,(0,0,1.9),.65,w=.6)
    fly(g('body')[0],17.2,(0,0,3.0),1.6,w=1.6);fly(g('rear_trim')[0],19.2,(0,1.6,0),.6,w=.4)
    fly(g('headlights')[0],20.6,(0,-1.7,0),.6,w=.35);fly(g('lamp_light')[0],21.1,(0,-1.7,0),.6,w=.3);fly(g('lamp_cover')[0],21.7,(0,-1.6,.2),.6,w=.35)
    fly(g('grille')[0],22.2,(0,-1.8,0),.6,w=.45);fly(g('vents')[0],22.9,(0,0,1.6),.65,w=.45);fly(g('solar_bonnet')[0],23.6,(0,-.4,1.4),.6,w=.3)
    fly(g('canopy')[0],24.7,(0,0,2.4),1.1,w=.9);fly(g('cabin_frame')[0],26.0,(0,0,2.0),.8,w=.6);fly(g('solar_deck')[0],27.0,(0,1.2,1.5),.7,w=.45);fly(g('wiper')[0],27.8,(0,-1.0,.8),.5,w=.2);fly(g('mirrors')[0],28.2,(0,0,1.3),.55,w=.35)
    fly(g('thrusters')[0],29.2,(0,2.2,0),.8,w=.7);fly(g('thruster_glow')[0],29.3,(0,2.2,0),.8,snd=False);fly(g('taillight')[0],30.4,(0,1.6,0),.6,w=.4);fly(g('badge')[0],31.1,(0,1.3,0),.5,w=.3);fly(g('handles')[0],31.8,(0,0,.9),.5,w=.3)
    # power: lights off until 33 s
    def em(name,ks):
        i=S._m[name].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        for t_,v in ks:i.default_value=v;i.keyframe_insert('default_value',frame=t_*FPS)
    em('hl',[(0,.05),(33.0,.05),(33.1,20),(33.2,.5),(33.35,34),(40,34)]);em('tl',[(0,.05),(33.3,.05),(33.5,14),(40,14)]);em('thr',[(0,.05),(33.7,.05),(34.4,14),(36,20),(37.2,55),(40,60)])
    em('sill',[(0,.1),(33.5,.1),(33.8,9),(40,9)]);em('disp',[(0,.02),(15.7,.02),(15.9,1.6),(40,1.6)]);em('gfx',[(0,.05),(15.7,.05),(15.9,7),(40,7)])
    for l,e in[(b,b.data.energy) for b in car.beams]+[(car.glow,car.glow.data.energy),(car.under,car.under.data.energy)]:
        for t_,v in((0,.01),(33.2,.01),(33.6,e),(40,e)):l.data.energy=v;l.data.keyframe_insert('energy',frame=t_*FPS)
    # deploy the fans and lift off
    for e,sd in car.trays:
        x=sd*.63
        for t_,u in((34.2,0),(34.7,.8),(35.1,1)):e.location.x=x+sd*.60*u;e.keyframe_insert('location',frame=t_*FPS)
    for r,q in car.rotors:
        for f in range(int(34.8*FPS),N_+2,2):t_=f/FPS-34.8;r.rotation_euler=(0,0,q*26*(t_-min(t_,1.2)*.5));r.keyframe_insert('rotation_euler',frame=f)
    for f in range(int(35.4*FPS),N_+2,2):
        t_=f/FPS-35.4;u=min(1,t_/3.6);u=u*u*(3-2*u);car.root.location=(0,0,1.25*u+.03*math.sin(t_*2.6)*u);car.root.rotation_euler=(0,0,0);car.body.rotation_euler=(.05*u,.02*math.sin(t_*1.7)*u,0);car.root.keyframe_insert('location',frame=f);car.body.keyframe_insert('rotation_euler',frame=f)
    # camera: one move per step, polar round the car. (t0,t1,az0,az1,r0,r1,z0,z1,look0,look1,lens)
    c=Cam(30)
    CAMS=[(0,3,35,60,8.8,8.2,3.4,3.0,(0,0,.3),(0,0,.4),30),(3,7,62,100,8.0,7.4,1.5,1.3,(0,0,.45),(0,0,.45),30),(7,10.5,118,140,8.4,7.6,3.2,2.8,(0,0,.3),(0,0,.3),30),
      (10.5,17,150,205,6.4,4.9,3.3,2.9,(0,-.1,.65),(0,0,.6),32),(17,20.5,215,250,9.2,8.6,2.2,2.0,(0,0,1.0),(0,0,.65),30),(20.5,24.5,405,432,6.6,5.9,1.7,1.5,(0,1.0,.6),(0,1.0,.6),33),
      (24.5,29,440,480,8.4,7.6,2.9,2.6,(0,-.1,.85),(0,-.1,.8),30),(29,33,292,262,6.6,5.9,1.5,1.3,(0,-1.0,.6),(0,-1.0,.6),33),(33,35.4,412,420,7.6,7.4,1.1,1.0,(0,.2,.6),(0,.2,.6),30),(35.4,40,420,472,8.0,9.4,.9,1.0,(0,0,.6),(0,0,1.75),30)]
    for a in CAMS:
        t0,t1,az0,az1,r0,r1,z0,z1,l0,l1,ln=a;f0,f1=int(t0*FPS),int(t1*FPS)
        for f in range(f0,f1):
            u=(f-f0)/(f1-f0);az=math.radians(az0+(az1-az0)*u);r=r0+(r1-r0)*u;c.key(f,(r*math.cos(az),r*math.sin(az),z0+(z1-z0)*u),Vector(l0).lerp(Vector(l1),u),0,lens=ln*1.17)
    return car
if __name__=='__main__':
    out,spp,W,H,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];os.makedirs(out,exist_ok=True)
    S.reset();S._m.clear();build();S.linear();S.setup(spp,W,H,.4)
    import json;json.dump(sorted(EV),open('/home/claude/film/build_ev.json','w'))
    fr=range(N_) if st=='all' else range(0,N_,int(st[1:])) if st[0]=='e' else map(int,st.split(','))
    for f in fr:
        p=f'{out}/b_{f:04d}.exr'
        if os.path.exists(p):continue
        t=time.time();s=C.scene if False else bpy.context.scene;s.frame_set(f);s.render.filepath=f'{out}/tmp.exr';bpy.ops.render.render(write_still=True);os.replace(f'{out}/tmp.exr',p);print('b',f,round(time.time()-t,1),flush=True)
