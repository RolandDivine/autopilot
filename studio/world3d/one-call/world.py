# ONE CALL: a road with 80 lamps, one per year of life. Original scene, toy-like characters. usage: python3 world.py OUT W H SPP frames|a:b:step [k n]
import bpy,bmesh,math,random,sys,json,os
from mathutils import Vector,Matrix
random.seed(11);J=json.load(open('/home/claude/call/tl.json'));D=J['D'];ENV=J['env'];SEG=J['seg'];FPS=24
cl=lambda x:max(0,min(1,x));sm=lambda x:(lambda u:u*u*(3-2*u))(cl(x));mix=lambda a,b,u:a+(b-a)*u;S_=math.sin
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;col=S.collection
def mat(n,c,r=.55,m=0,e=0,ec=None):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Emission Color'].default_value=(*(ec or c),1);b.inputs['Emission Strength'].default_value=e;return M
_m={}
def emis(M,v):
    v=round(v,2)
    if _m.get(M.name)==v:return
    _m[M.name]=v;M.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
def mk(fn):
    bm=bmesh.new();fn(bm);me=bpy.data.meshes.new('m');bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=True
    return me
SPH=mk(lambda b:bmesh.ops.create_uvsphere(b,u_segments=44,v_segments=26,radius=1));CYL=mk(lambda b:bmesh.ops.create_cone(b,cap_ends=True,segments=24,radius1=1,radius2=1,depth=1));CON=mk(lambda b:bmesh.ops.create_cone(b,cap_ends=True,segments=28,radius1=1,radius2=.45,depth=1));CUB=mk(lambda b:bmesh.ops.create_cube(b,size=1))
for p in CUB.polygons:p.use_smooth=False
def ob(me,M,loc=(0,0,0),sc=(1,1,1),par=None,rot=(0,0,0),bev=0):
    o=bpy.data.objects.new('o',me);col.objects.link(o)
    if M:
        if len(o.material_slots)==0:me.materials.append(None)
        o.material_slots[0].link='OBJECT';o.material_slots[0].material=M
    o.location=loc;o.scale=sc;o.rotation_euler=rot;o.parent=par
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
def emp(loc=(0,0,0),par=None,sc=1):
    o=bpy.data.objects.new('e',None);col.objects.link(o);o.location=loc;o.parent=par;o.scale=(sc,)*3;return o
def limb(a,b,r,M,par):  # capsule between points
    a,b=Vector(a),Vector(b);d=b-a;o=ob(CYL,M,(a+b)/2,(r,r,d.length),par);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');ob(SPH,M,a,(r,)*3,par);ob(SPH,M,b,(r,)*3,par);return o
SK=mat('skin',(.36,.17,.085),.5);HR=mat('hair',(.018,.012,.012),.8);WH=mat('white',(.86,.86,.84),.45);GH=mat('grey',(.72,.73,.76),.85);BK=mat('black',(.008,.008,.012),.2);YE=mat('yellow',(.95,.52,.03),.6);RD=mat('red',(.72,.03,.025),.6);NV=mat('navy',(.03,.05,.16),.7);TG=mat('tongue',(.75,.12,.13),.5);LIP=mat('mouth',(.09,.01,.015),.6);TIN=mat('tin',(.62,.64,.68),.25,.9);GL=mat('gold',(1,.62,.15),.25,1);ST=mat('star',(1,.8,.3),.4,0,.35)
# ---------- person ----------
def person(loc,rz,s,kind):
    P=emp(loc,None,s);P.rotation_euler[2]=rz;B=emp((0,0,0),P);kid=kind=='kid'
    top=YE if kind!='old' else mat('cardi',(.72,.36,.04),.8)
    if kind=='old':  # sitting
        for q in(-1,1):limb((q*.13,0,.55),(q*.15,-.46,.55),.095,NV,B);limb((q*.15,-.46,.55),(q*.15,-.48,.08),.08,NV,B);ob(SPH,BK,(q*.15,-.54,.06),(.09,.17,.07),B)
        ob(CUB,mat('wood',(.25,.10,.04),.6),(0,.12,.40),(1.7,.55,.09),P,bev=.03);ob(CUB,mat('wood2',(.25,.10,.04),.6),(0,.38,.85),(1.7,.07,.5),P,bev=.03)
        for q in(-.7,.7):ob(CUB,BK,(q,.1,.2),(.08,.45,.4),P)
    else:
        for q in(-1,1):limb((q*.12,0,.5),(q*.13,0,.1),.09,NV,B);ob(SPH,RD if kid else WH,(q*.13,-.06,.06),(.10,.17,.08),B)
    tz=.55 if kind!='old' else .6
    ob(CON,top,(0,0,tz+.24),(.25,.21,.56),B);ob(SPH,top,(0,0,tz+.48),(.20,.18,.14),B);ob(SPH,top,(0,0,tz+.0),(.25,.21,.12),B)
    if kid:
        for i,(x,z) in enumerate([(-.1,.75),(.09,.86),(.02,.66),(-.05,.95)]):ob(SPH,ST,(x,-.2+.03*abs(x)*3-(.95-z)*.05,z),(.028,.012,.028),B)
    # scarf / cape
    t=bpy.data.meshes.new('tor');bm=bmesh.new()
    n,mn=28,12;vs=[[bm.verts.new(((.19+.065*math.cos(b))*math.cos(a),(.17+.065*math.cos(b))*math.sin(a),.065*math.sin(b))) for b in[j*2*math.pi/mn for j in range(mn)]] for a in[i*2*math.pi/n for i in range(n)]]
    for i in range(n):
        for j in range(mn):bm.faces.new((vs[i][j],vs[(i+1)%n][j],vs[(i+1)%n][(j+1)%mn],vs[i][(j+1)%mn]))
    bm.to_mesh(t);bm.free()
    for p in t.polygons:p.use_smooth=True
    ob(t,RD,(0,0,tz+.56),(1,1,1),B)
    cape=None
    if kid:
        cp=bpy.data.meshes.new('cape');bm=bmesh.new();g=[[bm.verts.new((mix(-1,1,i/10)*mix(.17,.40,j/12),.17+.13*(j/12)+.03*math.cos(i*1.9),-.78*j/12)) for i in range(11)] for j in range(13)]
        for j in range(12):
            for i in range(10):bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
        bm.to_mesh(cp);bm.free()
        for p in cp.polygons:p.use_smooth=True
        cape=ob(cp,RD,(0,0,tz+.55),(1,1,1),B)
    H=emp((0,0,tz+.60),B);hs=.40 if kid else .30;C=(0,0,hs*.86)
    if kind=='you':
        ob(SPH,top,(0,.02,C[2]+.02),(hs*1.08,hs*1.12,hs*1.12),H);ob(SPH,BK,(0,-.10,C[2]-.02),(hs*.82,hs*.98,hs*.86),H)
        F=dict()
    else:
        ob(SPH,SK,C,(hs,hs*.94,hs*.98),H)
        for q in(-1,1):ob(SPH,SK,(q*hs*.98,0,C[2]-.02),(hs*.16,hs*.12,hs*.2),H)
        hm=HR if kid else GH
        if kid:
            for i in range(95):
                a=random.uniform(0,2*math.pi);v=random.uniform(.12,1);r=math.sqrt(1-v*v);x,y=r*math.cos(a),r*math.sin(a)
                if y<-.30 and v<.74:continue
                ob(SPH,hm,(x*hs*1.02,y*hs*.98+.02,C[2]+v*hs*1.0),(hs*.20,)*3,H)
        else:
            for i in range(80):
                a=random.uniform(0,2*math.pi);v=random.uniform(-.25,.95);r=math.sqrt(1-v*v);x,y=r*math.cos(a),r*math.sin(a)
                if y<-.12 or v>.72:continue
                ob(SPH,hm,(x*hs*1.02,y*hs*.98,C[2]+v*hs*.95),(hs*.17,)*3,H)
            for i in range(26):a=math.pi*(1.12+.76*i/25);ob(SPH,hm,(math.cos(a)*hs*.80,math.sin(a)*hs*.80,C[2]-hs*.62-.05*S_((i/25)*math.pi)),(hs*.17,hs*.14,hs*.20),H)
        F={'eye':[],'pup':[],'brow':[],'lid':[]};es=hs*(.215 if kid else .17)
        for q in(-1,1):
            e=emp((q*hs*.36,-hs*.84,C[2]+hs*.06),H);ob(SPH,WH,(0,0,0),(es,es*.55,es*1.15),e);p=ob(SPH,BK,(0,-es*.42,0),(es*.56,es*.28,es*.62),e);ob(SPH,WH,(es*.18,-es*.68,es*.24),(es*.16,es*.1,es*.16),e);F['eye'].append(e);F['pup'].append(p)
            b=ob(SPH,hm,(q*hs*.36,-hs*.90,C[2]+hs*.06+es*1.45),(es*.92,.035,es*.21),H);F['brow'].append(b)
        ob(SPH,SK,(0,-hs*.98,C[2]-hs*.12),(hs*.13,hs*.12,hs*.11),H)
        if not kid:
            for q in(-1,1):
                t=bpy.data.meshes.new('g');bm=bmesh.new();vs=[[bm.verts.new((.095*math.cos(a)*(1+.10*math.cos(b)),.012*math.sin(b),.095*math.sin(a)*(1+.10*math.cos(b)))) for b in[j*2*math.pi/8 for j in range(8)]] for a in[i*2*math.pi/28 for i in range(28)]]
                for i in range(28):
                    for j in range(8):bm.faces.new((vs[i][j],vs[(i+1)%28][j],vs[(i+1)%28][(j+1)%8],vs[i][(j+1)%8]))
                bm.to_mesh(t);bm.free();ob(t,GL,(q*hs*.36,-hs*1.02,C[2]+hs*.05),(1,1,1),H)
        F['m']=ob(SPH,LIP,(0,-hs*.875,C[2]-hs*.44),(hs*.3,hs*.12,hs*.1),H);F['t']=ob(SPH,TG,(0,-hs*.90,C[2]-hs*.52),(hs*.18,hs*.05,hs*.05),H)
        lc=bpy.data.curves.new('lip','CURVE');lc.dimensions='3D';lc.bevel_depth=hs*.026;z_=lc.splines.new('POLY');z_.points.add(12);lo=bpy.data.objects.new('lip',lc);col.objects.link(lo);lo.parent=H;lc.materials.append(LIP);F['lip']=z_
        if kid:
            for q in(-1,1):ob(SPH,mat('ch',(.55,.16,.09),.6),(q*hs*.62,-hs*.66,C[2]-hs*.22),(hs*.15,hs*.035,hs*.10),H)
    # arms: shoulder empties, arm points -Z
    A=[]
    for q in(-1,1):
        a=emp((q*.21,0,tz+.45),B);L=.42;limb((0,0,0),(0,0,-L*.5),.075,top,a);f=emp((0,0,-L*.5),a);limb((0,0,0),(0,0,-L*.45),.065,top,f);h=emp((0,0,-L*.55),f);ob(SPH,SK,(0,0,-.03),(.085,.05,.09),h)
        for k in range(4):ob(SPH,SK,((k-1.5)*.043,0,-.135),(.024,.026,.062),h)
        ob(SPH,SK,(-q*.09,-.0,-.03),(.055,.028,.028),h);A.append((a,f,h))
    return dict(P=P,B=B,H=H,F=F,A=A,hs=hs,C=C,cape=cape,kind=kind,base=Vector(loc))
def can(par,loc,rot=(0,0,0)):
    c=emp(loc,par);c.rotation_euler=rot;ob(CYL,TIN,(0,0,0),(.075,.075,.16),c);ob(CYL,RD,(0,0,0),(.077,.077,.09),c);return c
# ---------- world ----------
road=mat('road',(.012,.014,.022),.22);ob(CUB,road,(0,300,-.5),(9,1500,1),None);gr=mat('grass',(.006,.022,.020),.95);ob(CUB,gr,(0,300,-.56),(900,1500,1))
dash=mat('dash',(.8,.75,.6),.6,0,.25)
for i in range(150):ob(CUB,dash,(0,-60+i*4.5,.005),(.13,1.7,.012))
GAP=6;NOW=30;X=-3.2;pole=mat('pole',(.02,.025,.04),.4,.6);LM=[];LL=[];LO=[]
for i in range(1,81):
    y=i*GAP;ob(CYL,pole,(X,y,1.75),(.05,.05,3.5));ob(CUB,pole,(X+.35,y,3.5),(.8,.05,.05));m=mat(f'l{i}',(1,.72,.36),.5,0,1,(1,.55,.18));LM.append(m);ob(SPH,m,(X+.72,y,3.33),(.17,.17,.20));ob(CON,pole,(X+.72,y,3.56),(.26,.26,.16))
    l=bpy.data.lights.new('p','POINT');l.color=(1,.58,.24);l.shadow_soft_size=.3;l.energy=.01;o=bpy.data.objects.new('p',l);col.objects.link(o);o.location=(X+.72,y,3.0);LL.append(l);LO.append(o)
F=bpy.data.fonts.load('/home/claude/cut/anton.ttf')
def text(s,loc,size,M,rot=(math.pi/2,0,0),ext=.02):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=F;c.size=size;c.align_x='CENTER';c.align_y='CENTER';c.extrude=ext;o=bpy.data.objects.new('t',c);col.objects.link(o);c.materials.append(M);o.location=loc;o.rotation_euler=rot;return o
pm=mat('plate',(.012,.014,.03),.5);pt=mat('pt',(1,.85,.6),.5,0,1.6,(1,.8,.5))
for i,s in((7,'7'),(NOW,'NOW'),(80,'80')):
    ob(CUB,pm,(X,i*GAP-.09,2.35),(.95 if i==NOW else .62,.06,.52),bev=.03);text(s,(X,i*GAP-.13,2.35),.38,pt)
for i in range(420):  # village lights
    x=random.choice([-1,1])*random.uniform(16,220);y=random.uniform(-40,760);ob(CUB,ST if i%3 else pt,(x,y,random.uniform(.3,1.6)),(.22,.22,.22))
for i in range(70):  # trees
    x=random.choice([-1,1])*random.uniform(8,40);y=random.uniform(-20,520);h=random.uniform(2,4.6);ob(CYL,BK,(x,y,h*.2),(.12,.12,h*.4));ob(SPH,mat('tr',(.006,.03,.03),.9),(x,y,h*.7),(h*.32,h*.32,h*.45))
hl=mat('hill',(.008,.012,.035),1)
for i in range(26):ob(SPH,hl,(-520+i*42,900+random.uniform(-40,40),-20),(70,30,random.uniform(38,82)))
SUN=mat('sun',(1,.6,.2),.5,0,.01,(1,.42,.10));sun=ob(SPH,SUN,(0,1000,-190),(150,150,150))
Y27=mat('y27',(1,.9,.6),.4,0,.01,(1,.72,.30));y27=text('2027',(0,NOW*6+100,-20),29,Y27,ext=.8)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;N=nt.nodes;bg=N['Background'];tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');cr=N.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0])
R=cr.color_ramp.elements;R[0].position=0;R[1].position=.62;r2=R.new(.10);r3=R.new(.28)
NIGHT=[(.075,.055,.16),(.045,.05,.15),(.014,.022,.085),(.004,.006,.03)];DAWN=[(1.0,.42,.12),(.85,.25,.20),(.30,.13,.32),(.05,.05,.20)]
def area(loc,to,size,e,c):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);col.objects.link(o);o.visible_glossy=False;o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return l
KY,NY,OY=7*GAP,NOW*GAP,80*GAP
for y in(KY,NY,OY):
    f=-1;area((2.8,y-3.2,2.6),(0,y,1),1.6,190,(1,.80,.60));area((-2.6,y+2.8,2.8),(0,y,1),1.2,170,(.35,.55,1));area((2.6,y+2.6,2.2),(0,y,1),1.0,90,(1,.35,.55))
kid=person((0,KY,0),0,1.0,'kid');you=person((0,NY,0),math.pi,1.22,'you');old=person((0,OY,0),0,1.22,'old')
kid2=person((-1.05,NY+.1,0),0,1.0,'kid');old2=person((1.62,NY+.25,0),0,1.22,'old')
canK=can(kid['A'][1][2],(0,-.10,-.06),(math.pi/2,0,0));canO=can(old['A'][1][2],(0,-.10,-.06),(math.pi/2,0,0));can(kid2['A'][1][2],(0,-.10,-.06),(math.pi/2,0,0));can(old2['A'][1][2],(0,-.10,-.06),(math.pi/2,0,0))
# phone in your hands
ph=emp((0,-.50,1.02),you['P']);ph.rotation_euler=(-.55,0,0);ob(CUB,BK,(0,0,0),(.19,.025,.36),ph,bev=.02);SCR=mat('scr',(.5,.8,1),.5,0,5,(.45,.75,1));ob(CUB,SCR,(0,.016,0),(.165,.012,.32),ph);pl=bpy.data.lights.new('ph','POINT');pl.energy=14;pl.color=(.5,.78,1);pl.shadow_soft_size=.15;po=bpy.data.objects.new('ph',pl);col.objects.link(po);po.parent=ph;po.location=(0,.22,.12)
# the string
STR=mat('string',(1,.85,.5),.5,0,2.2,(1,.7,.3));cv=bpy.data.curves.new('s','CURVE');cv.dimensions='3D';cv.bevel_depth=.011;sp_=cv.splines.new('POLY');pts=[]
def sag(a,b,n,d):
    return[(mix(a[0],b[0],i/n),mix(a[1],b[1],i/n),mix(a[2],b[2],i/n)-d*4*(i/n)*(1-i/n)) for i in range(n+1)]
for a,b in(((.45,KY+.1,1.0),(.6,NY-.5,1.1)),((.6,NY-.5,1.1),(.55,OY-.3,1.2))):
    n=12;q=[a]+[(3.7,mix(a[1]+1.3,b[1]-1.3,i/10),1.0) for i in range(11)]+[b]
    for i in range(n):pts+=sag(q[i],q[i+1],10,.35)
sp_.points.add(len(pts)-1)
for i,p in enumerate(pts):sp_.points[i].co=(*p,1)
so=bpy.data.objects.new('s',cv);col.objects.link(so);cv.materials.append(STR)
PU=mat('pulse',(1,.95,.7),.4,0,30,(1,.8,.4));pulse=[ob(SPH,PU,(0,0,-5),(.06,.06,.06)) for _ in range(3)]
# the planner
bk=emp((0,NY-1.5,-3));ob(CUB,RD,(0,0,0),(.62,.09,.86),bk,bev=.02);ob(CUB,WH,(.012,0,0),(.60,.075,.83),bk);text('2027',(0,-.056,.12),.24,pt,ext=.004).parent=bk;text('MY PLAN',(0,-.056,-.10),.12,pt,ext=.004).parent=bk
STA=[(random.uniform(-4,4),NY+random.uniform(.5,14),random.uniform(1,5),random.random()) for _ in range(50)];sparks=[ob(SPH,ST,(0,0,-9),(.03,.03,.03)) for _ in STA]
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);col.objects.link(co);S.camera=co;cam.clip_end=2500;cam.sensor_fit='HORIZONTAL'
G=[s[1] for s in SEG]+[D];E=[s[2] for s in SEG]
T=dict(b=G[3],quiet=G[6]-.55,o1=G[8]-.55,who=G[10]-.12,o2=G[11]-.1,eighty=G[13]-.1,o3=G[14]-.1,back=G[16]-.25,yr=G[17]-.1,callx=G[18]-.1,can=G[19]-.1,ask=G[20]-.15,them=G[21]-.1,pl=G[22]-.1,book=G[23]-.1,free=G[24]-.05,go=G[25]-.1,end=D)
# camera: time, position, target, lens(mm, 36 sensor width), ease seconds
SH=[(0,(-.06,KY-1.02,1.36),(-.05,KY,1.22),23,0),(T['b']-.25,(1.15,KY-2.7,1.35),(.05,KY,1.02),30,.7),(T['b']+2.6,(.5,KY-1.75,1.32),(0,KY,1.18),32,1.6),
(T['quiet'],(1.35,NY-3.6,1.75),(.05,NY,1.15),30,1.05),(G[7]-.1,(1.18,NY-.16,1.82),(.04,NY+.60,1.27),25,1.2),
(T['o1'],(-1.25,OY-3.1,1.5),(0,OY,1.18),29,1.25),(G[9]-.05,(-.55,OY-1.95,1.42),(0,OY,1.32),31,1.0),(T['who'],(.55,KY-1.6,1.25),(0,KY,1.2),32,.75),(T['o2'],(.9,OY-2.3,1.45),(0,OY,1.30),32,.8),(T['eighty'],(-.35,KY-1.35,1.12),(0,KY,1.25),30,.6),
(T['o3'],(-.85,OY-1.75,1.40),(.0,OY,1.36),33,.75),(G[15]-.05,(.75,OY+2.5,2.35),(-.35,OY-9,1.0),25,1.7),(T['back'],(.35,KY-1.55,1.30),(0,KY,1.2),32,.95),
(T['yr'],(.75,NY-3.3,1.05),(-.15,NY+8,3.3),23,1.0),(T['callx'],(1.08,NY-.08,1.78),(.04,NY+.60,1.27),26,1.1),(T['callx']+3.55/1.07,(.25,NY-4.4,2.1),(.12,NY+20,3.6),22,1.2),
(T['can'],(-1.55,NY-2.35,1.15),(-1.0,NY+.1,1.15),30,.9),(T['ask'],(1.1,NY-2.3,1.5),(1.55,NY+.25,1.36),31,.7),(T['them'],(.1,NY-4.4,1.45),(.05,NY,1.25),29,.8),
(T['pl'],(-.95,NY-1.75,1.2),(-1.02,NY+.1,1.2),29,.6),(T['book'],(.12,NY-3.7,1.25),(.15,NY,1.18),27,.7),(T['go'],(-.98,NY-1.20,1.18),(-1.05,NY+.1,1.2),23,.8)]
def camat(t):
    i=max(k for k,s in enumerate(SH) if t>=s[0]);s=SH[i];p,q,l=Vector(s[1]),Vector(s[2]),s[3]
    e=SH[i+1][0] if i+1<len(SH) else D;dr=.06*cl((t-s[0])/max(1.5,e-s[0]));p=p.lerp(q,dr if i else dr*.5);sp=0
    if i and s[4]:
        u=cl((t-s[0])/s[4]);k=u*u*u*(u*(6*u-15)+10);a=SH[i-1];a_p=Vector(a[1]).lerp(Vector(a[2]),.06);far=(p-a_p).length;p0=p.copy();p=a_p.lerp(p0,k)
        if far>25:p.z+=S_(k*math.pi)*(1.6+far*.004)
        q0=Vector(a[2]);
        if far>25:  # look down the road while flying
            d=1 if p0.y>a_p.y else -1;q1=q0.lerp(q,k);fw=Vector((-.6,p.y+d*30,p.z-2.2));m=S_(k*math.pi);q=q1.lerp(fw,min(1,m*1.6)) if d>0 else q1
        else:q=q0.lerp(q,k)
        
        if a_p.y<OY<p0.y and far<9:p.x+=S_(k*math.pi)*2.4
        l=mix(a[3],l,k)-(5 if far>25 else 0)*S_(k*math.pi);sp=far*(30*u*u*(1-u)**2)/s[4]
    p=p+Vector((S_(t*1.3)*.018,0,S_(t*1.7)*.014));return p,q,l,sp
def talk(who,t):
    for w,a,b in SEG:
        if w==who and a-.02<=t<=b+.03:return min(1,ENV[min(len(ENV)-1,max(0,int(t*FPS)))]*5.5)
    return 0
def arm(p,i,ax,ay,az,el,wr=0):
    a,f,h=p['A'][i];a.rotation_euler=(ax,ay,az);f.rotation_euler=(el,0,0);h.rotation_euler=(wr,0,0)
def face(p,m,t,brow=0,look=(0,0),wide=1,smile=0,curve=None):
    curve=(smile*1.6-.15 if brow<.45 else -.9) if curve is None else curve
    F_=p['F'];hs=p['hs'];bl=1 if (t*0.37+hs)%1>.045 else .08
    for e in F_['eye']:e.scale=(wide,1,wide*bl)
    es=hs*(.215 if p['kind']=='kid' else .17)
    for q in F_['pup']:q.location=(look[0]*es*.35,-es*.42,look[1]*es*.35)
    for k,b in enumerate(F_['brow']):s=(-1,1)[k];b.rotation_euler=(0,s*brow*.38,0);b.location.z=p['C'][2]+hs*.06+es*(1.42+(wide-1)*1.3)
    F_['m'].scale=(hs*(.20+.10*smile+.06*m),hs*(.05+.035*m),hs*(.05+.26*m));F_['t'].scale=(hs*.17,hs*.05,hs*(.001+.085*m));F_['t'].location.z=p['C'][2]-hs*(.44+.15*m)
    op=m>.10
    if not op:F_['m'].scale=(.0001,)*3;F_['t'].scale=(.0001,)*3
    for i,pt_ in enumerate(F_['lip'].points):
        u=i/6-1;x=u*hs*.27;z=-hs*.47+hs*.13*curve*(u*u-.5);y=-math.sqrt(max(.01,1-(x/hs)**2-((z)/hs)**2))*hs*.965;pt_.co=(x,y-(.0 if not op else -.2),p['C'][2]+z,1)
def update(t):
    p,q,l,sp=camat(t);co.location=p;co.rotation_euler=(q-p).to_track_quat('-Z','Y').to_euler();cam.lens=l;cam.dof.use_dof=False
    dn=sm((t-T['yr'])/7);ld=sm((t-T['yr'])/2.2)
    for k,e in enumerate((R[0],r2,r3,R[1])) if False else enumerate(sorted(R,key=lambda z:z.position)):e.color=(*[mix(a,b,dn) for a,b in zip(NIGHT[k],DAWN[k])],1)
    bg.inputs[1].default_value=mix(.9,1.0,dn);sun.location.z=mix(-190,-62,sm((t-T['yr'])/7));emis(SUN,mix(.01,3.2,sm((t-T['yr'])/3)));y27.location.z=mix(-18,25,sm((t-T['yr']-.35)/1.5));emis(Y27,mix(.01,5,sm((t-T['yr'])/1.2)))
    wave=NOW+(t-T['callx']-3.2)*22  # lamps ahead switch on
    for i in range(1,81):
        on=1 if i<=NOW else cl(wave-i) if i<80 else max(cl(wave-i),cl((t-T['o1']-.3)*3))
        if i in(78,79):on=max(on,.0)
        fl=1 if i!=NOW else .85+.15*S_(t*9)*S_(t*23);emis(LM[i-1],1.0+12*on*fl);
        v=round(.01+95*on*fl,2)
        if abs(LL[i-1].energy-v)>.02:LL[i-1].energy=v
        if LO[i-1].hide_render!=(v<.1):LO[i-1].hide_render=v<.1
    # kid A (at lamp 7)
    m=talk('k',t);arr=0;yell=m
    hook=1-sm((t-1.35)/.5);b=kid['B'];b.location.z=abs(S_(t*7))*.05*(1 if m>.05 else .2);kid['H'].rotation_euler=(.10*hook+.05*S_(t*3),.10*S_(t*2.1),.12*S_(t*1.6)*(1-hook))
    qk=cl((t-T['b'])*3)*(1-cl((t-T['o1'])*3));face(kid,m,t,brow=-.5*hook+(.55 if T['b']+2.2<t<T['o1'] else 0)+(.6 if t>T['back']-.5 else 0),wide=1.12+.1*hook+(.16 if T['eighty']-.1<t<T['o3'] else 0),look=(mix(S_(t*.9)*.4,0,hook),-.36*hook),smile=.7 if T['b']<t<T['b']+2.1 else .15)
    arm(kid,0,mix(-.25,-1.50-.08*S_(t*22)*cl(1-t*2),hook),mix(.22,.0,hook),mix(0,-.12,hook),mix(-.5,-.05,hook),mix(0,-1.4,hook));arm(kid,1,1.15,.35,-.75,1.75);kid['A'][0][2].scale=(1+.55*hook,)*3;kid['A'][0][0].location.y=-.12*hook
    for c in(kid,kid2):
        me=c['cape'].data
        for j in range(13):
            for i in range(11):v=me.vertices[j*11+i];u=j/12;v.co=(mix(-1,1,i/10)*mix(.17,.42,u),.17+.20*u+.09*u*S_(t*5-j*.5+i*.4)+.03*math.cos(i*1.9),-.76*u+.05*u*S_(t*4+i))
        me.update()
    # you
    lift=sm((t-T['callx']-.5)/1.2);you['H'].rotation_euler=(mix(.55,-.05,lift)*1,0,.04*S_(t*.8))
    for i in(0,1):arm(you,i,mix(-.62,-.78,lift),0,(-1,1)[i]*-.30,mix(-1.05,-1.1,lift))
    ph.rotation_euler=(-.55,0,0);cg=sm((t-T['callx'])/.3);bc=SCR.node_tree.nodes['Principled BSDF'].inputs['Emission Color'];sc=.75+.25*S_(t*6.0+S_(t*2.3)*3);bc.default_value=(mix(.45*sc,.15,cg),mix(.72*sc,1,cg),mix(1.0,.35,cg),1);emis(SCR,mix(4+2*sc,8+4*S_(t*14),cg));pl.color=(mix(.5,.2,cg),mix(.78,1,cg),mix(1,.4,cg))
    # old
    mo=talk('o',t);face(old,mo,t,brow=.35,look=(.1,0),wide=.92,smile=.8 if t<T['o3'] else .35);old['H'].rotation_euler=(.05+.03*S_(t*1.3),.05*S_(t*.9),mix(.0,.0,0)+.10*S_(t*.6));arm(old,0,-.45,.1,0,-.75);arm(old,1,1.1,.30,-.6,1.7)
    # together at NOW
    sh=t>T['callx']+4.6;so.location.z=-40 if sh else 0
    for c,sg in((kid2,1),(old2,1)):
        c['P'].hide_viewport=False;c['P'].location.z=0 if sh else -30
    go=sm((t-T['go']-.2)/.5);k2t=m
    face(kid2,m,t,brow=.5 if t<T['them'] else .1,wide=1.14,look=(.5 if t<T['ask'] else 0,.25 if t<T['ask'] else 0),smile=.9 if t>T['book'] else .3);kid2['B'].location.z=abs(S_(t*(9 if t>T['pl'] else 3)))*(.07 if t>T['book'] else .02);kid2['H'].rotation_euler=(0,.08*S_(t*2),-.35*(1-sm((t-T['ask'])/.4)) if t<T['pl'] else .06*S_(t*4))
    pn=sm((t-T['book']-.1)/.5)*(1-go);arm(kid2,0,mix(mix(-.3,-1.35,pn),-1.52,go),.1,mix(0,-.25,pn),mix(-.5,-.15,max(pn,go)),-1.4*go);arm(kid2,1,1.15,.35,-.75,1.75);kid2['A'][0][2].scale=(1+.5*go,)*3
    face(old2,mo,t,brow=.35,wide=.92,look=(-.5 if t<T['them'] else 0,-.15 if t<T['them'] else 0),smile=.9);old2['H'].rotation_euler=(.10 if t<T['them'] else 0,0,-.40 if t<T['them']-.1 else .0);arm(old2,0,-.45,.1,0,-.75);arm(old2,1,1.1,.30,-.6,1.7)
    bu=sm((t-T['book']-.05)/.55);bk.location=(.04,NY-1.25,mix(4.6,.86,bu)+.03*S_(t*3)) if t>T['book'] and t<T['go']+.1 else (0,0,-30);bk.rotation_euler=(0,.05*S_(t*2),mix(5.5,.0,bu)+.12*S_(t*1.7))
    # voice pulses along the string
    sg=[z for z in SEG if z[1]-.1<=t<=z[2]+.35]
    for k,o in enumerate(pulse):
        o.location.z=-20
        if sg:
            z=sg[-1];u=((t-z[1])*.9+k/3)%1;n=len(pts)//2;i=int(u*(n-1));i=i if z[0]=='k' else len(pts)-1-i;o.location=pts[max(0,min(len(pts)-1,i))]
    emis(STR,2.0+5*max(m,mo));K=cl((t-T['book'])*2)
    for o,(x,y,z,r) in zip(sparks,STA):o.location=(x+S_(t+r*9)*.2,y,(z+t*.5*(.4+r))%5) if t>T['yr'] else (0,0,-9)
    return sp
bpy.context.view_layer.update()
dyn=set()
def tag(o):
    dyn.add(o.name)
    for c in o.children:tag(c)
for p in(kid,you,old,kid2,old2):tag(p['P'])
for o in(bk,sun,y27,co,so,*pulse,*sparks):tag(o)
grp={}
for o in list(col.objects):
    if o.type=='MESH' and o.name not in dyn and o.parent is None and not o.modifiers:grp.setdefault(o.material_slots[0].material.name,[]).append(o)
for n,L in grp.items():
    if len(L)<3:continue
    bm=bmesh.new()
    for o in L:
        k=len(bm.verts);bm.from_mesh(o.data);bm.verts.ensure_lookup_table()
        for v in bm.verts[k:]:v.co=o.matrix_world@v.co
    me=bpy.data.meshes.new('J'+n);bm.to_mesh(me);bm.free();me.materials.clear();me.materials.append(bpy.data.materials[n]);col.objects.link(bpy.data.objects.new('J'+n,me))
    for o in L:bpy.data.objects.remove(o)
# hair curls: join per head
for p in(kid,old,kid2,old2):
    L=[o for o in p['H'].children if o.type=='MESH' and o.material_slots and o.material_slots[0].material.name in('hair','grey') and o not in p['F'].get('brow',[])]
    bm=bmesh.new()
    for o in L:
        k=len(bm.verts);bm.from_mesh(o.data);bm.verts.ensure_lookup_table();M=o.matrix_basis
        for v in bm.verts[k:]:v.co=M@v.co
    me=bpy.data.meshes.new('hair');bm.to_mesh(me);bm.free();m_=L[0].material_slots[0].material;me.materials.clear();me.materials.append(m_)
    q_=bpy.data.objects.new('hair',me);col.objects.link(q_);q_.parent=p['H']
    for o in L:bpy.data.objects.remove(o)
print('objects',len(col.objects))
S.render.engine='CYCLES';C_=S.cycles;C_.use_denoising=True;C_.denoising_prefilter='FAST';C_.denoising_quality='BALANCED';C_.max_bounces=3;C_.diffuse_bounces=2;C_.glossy_bounces=2;C_.transmission_bounces=0;C_.use_adaptive_sampling=True;C_.adaptive_threshold=.05;C_.sample_clamp_indirect=3;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.55;S.render.use_persistent_data=True
if __name__=='__main__':
    out,Wd,Hd,spp,fr=sys.argv[1:6];os.makedirs(out,exist_ok=True);S.render.resolution_x,S.render.resolution_y=int(Wd),int(Hd);C_.samples=int(spp);S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
    N_=int(D*FPS);fs=[int(float(x)*FPS) for x in fr[1:].split(',')] if fr[0]=='t' else list(range(*[int(x) for x in fr.split(':')])) if ':' in fr else list(range(N_))
    if len(sys.argv)>7:k,n=int(sys.argv[6]),int(sys.argv[7]);fs=fs[k::n];S.render.threads_mode='FIXED';S.render.threads=1
    import time
    for f in fs:
        fn=f'{out}/{f:05d}.jpg'
        if out=='fr' and f%2 and f>72 and max(camat((f+q)/FPS)[3] for q in(-1,0,1))<.35:continue
        if os.path.exists(fn):continue
        t0=time.time();sp=update(f/FPS);S.render.filepath=fn;bpy.ops.render.render(write_still=True);open(f'{out}/speed.txt','a').write(f'{f} {sp:.2f}\n');print('FR',f,round(time.time()-t0,1),flush=True)
