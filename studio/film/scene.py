import bpy, math, random, sys, os, addon_utils
from mathutils import Vector, Matrix, Euler, noise
addon_utils.enable('cycles')
D=bpy.data; C=bpy.context
FPS=24
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles')
    global D,C; D=bpy.data; C=bpy.context
# ---------- materials
_m={}
def mat(name,col=(.5,.5,.5),rough=.5,metal=0,emit=0,ecol=None,coat=0,trans=0,ior=1.45):
    if name in _m: return _m[name]
    m=D.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.03
    b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=ior
    if emit: b.inputs['Emission Color'].default_value=(*(ecol or col),1); b.inputs['Emission Strength'].default_value=emit
    _m[name]=m; return m
def N(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,v in k.items():
        if a in n.inputs: n.inputs[a].default_value=v
        else: setattr(n,a,v)
    return n
def link(m,a,b): m.node_tree.links.new(a,b)
def wet(name='wet',base=(.018,.02,.024),lines=False):
    if name in _m: return _m[name]
    m=mat(name,base,.3); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value=.8
    g=N(m,'ShaderNodeNewGeometry')
    n=N(m,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.35; n.inputs['Detail'].default_value=4
    r=N(m,'ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.42; r.color_ramp.elements[1].position=.62
    r.color_ramp.elements[0].color=(.045,)*3+(1,); r.color_ramp.elements[1].color=(.38,)*3+(1,)
    link(m,g.outputs['Position'],n.inputs['Vector']); link(m,n.outputs[0],r.inputs[0]); link(m,r.outputs[0],b.inputs['Roughness'])
    n2=N(m,'ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=28; bu=N(m,'ShaderNodeBump'); bu.inputs['Strength'].default_value=.12; bu.inputs['Distance'].default_value=.02
    link(m,g.outputs['Position'],n2.inputs['Vector']); link(m,n2.outputs[0],bu.inputs['Height']); link(m,bu.outputs[0],b.inputs['Normal'])
    return m
def windows(name,tint,density=.55,seed=0):
    if name in _m: return _m[name]
    m=mat(name,(.02,.022,.03),.35); b=m.node_tree.nodes['Principled BSDF']; nt=m.node_tree
    tc=N(m,'ShaderNodeNewGeometry'); sep=N(m,'ShaderNodeSeparateXYZ'); link(m,tc.outputs['Position'],sep.inputs[0])
    def M(op,a,bv=None,c=None):
        x=N(m,'ShaderNodeMath',operation=op)
        for i,v in enumerate((a,bv,c)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: link(m,v,x.inputs[i])
        return x.outputs[0]
    u=M('ADD',M('MULTIPLY',sep.outputs[0],.62),M('MULTIPLY',sep.outputs[1],.55)); v=M('MULTIPLY',sep.outputs[2],.31)
    fu,fv=M('FRACT',u),M('FRACT',v)
    mask=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',fu,.16),M('LESS_THAN',fu,.84)),M('MULTIPLY',M('GREATER_THAN',fv,.3),M('LESS_THAN',fv,.82)))
    cv=N(m,'ShaderNodeCombineXYZ'); link(m,M('FLOOR',u),cv.inputs[0]); link(m,M('FLOOR',v),cv.inputs[1]); cv.inputs[2].default_value=seed
    wn=N(m,'ShaderNodeTexWhiteNoise'); link(m,cv.outputs[0],wn.inputs['Vector'])
    on=M('GREATER_THAN',wn.outputs['Value'],density)
    st=M('MULTIPLY',M('MULTIPLY',mask,on),M('MULTIPLY',wn.outputs['Value'],2.6))
    mix=N(m,'ShaderNodeMix',data_type='RGBA'); mix.inputs[6].default_value=(*tint,1); mix.inputs[7].default_value=(1,.62,.28,1)
    link(m,wn.outputs['Color'],mix.inputs[0]); link(m,mix.outputs[2],b.inputs['Emission Color']); link(m,st,b.inputs['Emission Strength'])
    return m
# ---------- geometry
def mesh(name,v,f,m=None,par=None,smooth=False):
    me=D.meshes.new(name); me.from_pydata(v,[],f); me.update(); o=D.objects.new(name,me); C.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    if par: o.parent=par
    if smooth: me.shade_smooth()
    return o
_cube=None
def box(c,s,m,par=None,rot=(0,0,0),bevel=0,name='box'):
    x,y,z=[a/2 for a in s]
    o=mesh(name,[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,par)
    o.location=c;o.rotation_euler=rot
    if bevel: b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=3;o.data.shade_smooth()
    return o
def sphere(c,s,m,par=None,rot=(0,0,0),seg=40):
    v=[];f=[];R=seg//2
    for i in range(R+1):
        for j in range(seg):
            t=math.pi*i/R;p=2*math.pi*j/seg;v.append((math.sin(t)*math.cos(p),math.sin(t)*math.sin(p),math.cos(t)))
    for i in range(R):
        for j in range(seg):f.append((i*seg+j,(i+1)*seg+j,(i+1)*seg+(j+1)%seg,i*seg+(j+1)%seg))
    o=mesh('sph',v,f,m,par,True);o.location=c;o.scale=s if hasattr(s,'__len__') else (s,)*3;o.rotation_euler=rot;return o
def limb(a,b,r1,r2,m,par=None,seg=20):
    a,b=Vector(a),Vector(b);d=b-a;L=d.length;q=d.to_track_quat('Z','Y');v=[];f=[];prof=[]
    for k in range(7):t=math.pi/2*k/6;prof.append((r1*math.sin(t),-r1*math.cos(t)))
    for k in range(7):t=math.pi/2*k/6;prof.append((r2*math.cos(t),L+r2*math.sin(t)))
    for r,z in prof:
        for j in range(seg):p=2*math.pi*j/seg;v.append(a+q@Vector((r*math.cos(p),r*math.sin(p),z)))
    for i in range(len(prof)-1):
        for j in range(seg):f.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    return mesh('limb',v,f,m,par,True)
def empty(loc=(0,0,0),par=None,name='e'):
    o=D.objects.new(name,None);C.scene.collection.objects.link(o);o.location=loc
    if par:o.parent=par
    return o
def text(s,c,size,m,rot=(math.pi/2,0,0),par=None,ext=.03):
    cu=D.curves.new('t','FONT');cu.body=s;cu.size=size;cu.extrude=ext;cu.align_x='CENTER';cu.align_y='CENTER'
    try:cu.font=D.fonts.load('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
    except Exception:pass
    o=D.objects.new('t',cu);C.scene.collection.objects.link(o);cu.materials.append(m);o.location=c;o.rotation_euler=rot
    if par:o.parent=par
    return o
def light(kind,loc,e,col=(1,1,1),size=1,par=None,rot=None,spot=1.0,look=None,blend=.5):
    l=D.lights.new('l',kind);l.energy=e;l.color=col
    if kind=='AREA':l.size=size
    else:l.shadow_soft_size=size
    if kind=='SPOT':l.spot_size=spot;l.spot_blend=blend
    o=D.objects.new('l',l);C.scene.collection.objects.link(o);o.location=loc
    if look is not None:o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if rot:o.rotation_euler=rot
    if par:o.parent=par
    o.visible_camera=False
    if kind in('SPOT','POINT'):o.visible_glossy=False
    return o
def stl(n,m):
    bpy.ops.wm.stl_import(filepath=f'/home/claude/film/stl/{n}.stl',global_scale=.001)
    o=C.object or C.selected_objects[0];o.data.materials.clear();o.data.materials.append(m)
    import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5);bm.to_mesh(o.data);bm.free()
    o.data.shade_smooth()
    try:o.data.set_sharp_from_angle(angle=math.radians(32))
    except Exception as e:print(e)
    return o
# ---------- hero car: root empty, nose looks along +Y of root
def candy():
    if 'paint' in _m:return _m['paint']
    m=mat('paint',(.42,.006,.006),.30,.75,coat=1);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Coat Roughness'].default_value=.015;b.inputs['Coat IOR'].default_value=1.6
    # deep candy red: brighter where it faces you, almost black-cherry at the edges, with fine metal flake
    lw=N(m,'ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.35;r=N(m,'ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.05;e[1].position=.85;e[0].color=(.72,.022,.012,1);e[1].color=(.10,.001,.006,1)
    link(m,lw.outputs['Facing'],r.inputs[0]);link(m,r.outputs[0],b.inputs['Base Color'])
    tc=N(m,'ShaderNodeTexCoord');v=N(m,'ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=900;nm=N(m,'ShaderNodeMix',data_type='RGBA');nm.inputs[0].default_value=.10;nm.inputs[6].default_value=(.5,.5,1,1)
    n=N(m,'ShaderNodeNormalMap');n.inputs['Strength'].default_value=.55;link(m,tc.outputs['Object'],v.inputs['Vector']);link(m,v.outputs['Color'],nm.inputs[7]);link(m,nm.outputs[2],n.inputs['Color']);link(m,n.outputs[0],b.inputs['Normal'])
    return m
def tint():
    if 'tintg' in _m:return _m['tintg']
    m=mat('tintg',(0,0,0),.02);nt=m.node_tree;out=nt.nodes['Material Output'];tr=N(m,'ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.80,.87,.90,1);gl=N(m,'ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;gl.inputs[0].default_value=(1,1,1,1)
    fr=N(m,'ShaderNodeFresnel');fr.inputs[0].default_value=1.55;mx=N(m,'ShaderNodeMixShader');link(m,fr.outputs[0],mx.inputs[0]);link(m,tr.outputs[0],mx.inputs[1]);link(m,gl.outputs[0],mx.inputs[2]);link(m,mx.outputs[0],out.inputs[0]);return m
class Car:
    def __init__(s,brake=0,head=1):
        s.root=empty(name='car');s.body=empty(par=s.root);s.flip=empty(par=s.body);s.flip.rotation_euler=(0,0,math.pi)
        paint=candy();carbon=mat('carbon',(.010,.011,.013),.30,.25,coat=.7);glass=tint()
        rub=mat('rubber',(.012,.012,.013),.55);rim=mat('rim',(.5,.52,.56),.22,1);disc=mat('disc',(.3,.3,.32),.35,1);ti=mat('ti',(.42,.44,.47),.22,1)
        s.hl=mat('hl',(1,1,1),.2,emit=38*head,ecol=(.75,.88,1));s.tl=mat('tl',(1,.02,.01),.3,emit=14,ecol=(1,.03,.012));s.th=mat('thr',(.1,.5,1),.3,emit=16,ecol=(.12,.5,1))
        lens=mat('lenscover',(.95,.98,1),.0,trans=1,ior=1.12,coat=.6);hou=mat('housing',(.035,.038,.045),.25,.85);gr=mat('grille',(.05,.052,.058),.35,.8)
        lea=mat('leather',(.42,.13,.035),.5);dk=mat('leather2',(.022,.023,.026),.5);sol=mat('solar',(.006,.03,.12),.12,.3,coat=1);cy=mat('sill',(.05,.7,1),.3,emit=9,ecol=(.08,.65,1))
        L=[('body',paint),('canopy',glass),('cabin_frame',carbon),('aero',carbon),('vents',carbon),('grille',gr),('mirrors',paint),('wiper',gr),('headlights',hou),('lamp_light',s.hl),('lamp_cover',lens),('taillight',s.tl),
           ('solar_deck',sol),('solar_bonnet',sol),('thrusters',ti),('thruster_glow',s.th),('rear_trim',carbon),('badge',mat('chrome',(.8,.82,.85),.1,1)),('handles',ti),('battery',disc),('cabin_trim',dk),('door_cards',lea),('yoke',mat('yoke',(.6,.56,.5),.45)),('controls',ti),
           ('displays',mat('disp',(.01,.1,.16),.2,emit=1.6,ecol=(.03,.35,.6))),('graphics',mat('gfx',(.6,.95,1),.3,emit=7,ecol=(.6,.95,1))),('roll_bar',ti)]
        for n,m in L:stl(n,m).parent=s.flip
        for n,m in(('shells',carbon),('pads',lea),('belts',mat('belt',(.5,.9,.05),.6))):
            o=stl(n,m);o.parent=s.flip;o.location=(.34,.04,0);d=o.copy();C.scene.collection.objects.link(d);d.parent=s.flip;d.location=(-.34,.04,0)
        light('AREA',(0,-.1,1.06),7,(.75,.9,1),.6,s.flip,rot=(0,0,0))
        # lift fans: trays slide out of the sills
        T=stl('tray_right',carbon);SL=stl('sill_right',cy);RO=stl('rotor_a',mat('blade',(.55,.6,.65),.3,.5));s.trays=[];s.rotors=[]
        for sd in(1,-1):
            e=empty((sd*.63,0,.218),s.flip);e.rotation_euler=(0,0,0 if sd>0 else math.pi);s.trays.append((e,sd))
            for o in(T,SL):d=o.copy();C.scene.collection.objects.link(d);d.parent=e
            for k,yy in enumerate((-.47,.47)):d=RO.copy();C.scene.collection.objects.link(d);d.parent=e;d.location=(0,yy,-.012);s.rotors.append((d,1 if (k==0)==(sd>0) else -1))
        for o in(T,SL,RO):D.objects.remove(o)
        s.wheels=[]
        for ax,x,y,z in(('front',.85,-1.42,.345),('rear',.835,1.38,.355)):
            T=stl(f'tyre_{ax}_right',rub);R=stl(f'rim_{ax}_right',rim)
            for o in(T,R):  # recentre to the hub, axis along x
                bb=[Vector(b) for b in o.bound_box];c=sum(bb,Vector())/8;ext=[max(b[i] for b in bb)-min(b[i] for b in bb) for i in range(3)]
                ax_i=min(range(3),key=lambda i:ext[i])
                q=Matrix.Rotation(math.pi/2,4,'Y') if ax_i==2 else Matrix.Identity(4)
                if o is T:o.data.transform(q@Matrix.Translation(-c))
                else:o.data.transform(q)
            for sd in(1,-1):
                st=empty((x*sd,y,z),s.flip);sp=empty(par=st)
                if sd<0:st.rotation_euler=(0,0,math.pi)
                for o in(T,R):
                    d=o.copy();C.scene.collection.objects.link(d);d.parent=sp
                s.wheels.append((st,sp,ax,sd))
            for o in(T,R):D.objects.remove(o)
        s.beams=[light('SPOT',(sx*.68,2.35,.56),900*head,(.78,.89,1),.06,s.body,spot=1.0,blend=.8,rot=(math.radians(82),0,sx*-.03)) for sx in(1,-1)] if head else []
        s.glow=light('AREA',(0,-2.6,.65),55,(1,.04,.02),1.2,s.body,rot=(math.radians(-80),0,0))
        s.under=light('AREA',(0,0,.09),22,(.1,.75,1),1.4,s.body,rot=(0,0,0))
        # glowing organ box seen through the glass
        s.cargo=light('POINT',(.35,.1,1.0),.5,(.2,.9,1),.1,s.body)
    def key(s,f,x,y,z=0,yaw=0,pitch=0,roll=0,steer=0,spin=None):
        s.root.location=(x,y,z);s.root.rotation_euler=(0,0,yaw);s.body.rotation_euler=(pitch,roll,0)
        for o in(s.root,s.body):
            o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
        for st,sp,ax,sd in s.wheels:
            if ax=='front':st.rotation_euler=(0,0,(math.pi if sd<0 else 0)+steer);st.keyframe_insert('rotation_euler',frame=f)
            a=(spin if spin is not None else y/.35);sp.rotation_euler=(a*sd,0,0);sp.keyframe_insert('rotation_euler',frame=f)
def deploy(car,f0,f1,f2=None,f3=None,n=200,rate=30):
    for e,sd in car.trays:
        for f,u in((f0-1,0),(f0,0),((f0+f1)/2,.75),(f1,1))+(((f2,1),(f3,0)) if f2 else ()):e.location.x=sd*(.63+.60*u);e.keyframe_insert('location',frame=f)
    for d,q in car.rotors:
        for f in range(0,n+1,2):d.rotation_euler=(0,0,q*rate*max(0,f-f0)/FPS*min(1,max(0,f-f0)/20));d.keyframe_insert('rotation_euler',frame=f)
def linear():
    for a in D.actions:
        try:fcs=[fc for l in a.layers for s in l.strips for b in s.channelbags for fc in b.fcurves]
        except Exception:fcs=a.fcurves
        for fc in fcs:
            for k in fc.keyframe_points:k.interpolation='LINEAR'
# ---------- sets
NEON=[(1,.08,.35),(.05,.75,1),(1,.35,.03),(.45,.12,1),(.1,1,.55)]
def city(y0,y1,seed=1,half=9):
    rnd=random.Random(seed)
    box((0,(y0+y1)/2,-.05),(half*2,y1-y0,.1),wet())
    pave=mat('pave',(.05,.052,.058),.35);white=mat('line',(.7,.7,.66),.4);
    for sx in(1,-1):
        box((sx*(half+3),(y0+y1)/2,.05),(6,y1-y0,.3),pave)
    y=y0
    dash=box((0,-999,.004),(.16,3,.008),white)
    while y<y1:
        for x in(-3.1,3.1):
            d=dash.copy();d.location=(x,y,.004);C.scene.collection.objects.link(d)
        y+=8
    tints=[(.25,.55,1),(1,.55,.2),(.6,.75,1),(1,.7,.4)]
    for sx in(1,-1):
        y=y0
        while y<y1:
            w=rnd.uniform(14,26);h=rnd.uniform(28,95);d=22;i=rnd.randrange(4)
            box((sx*(half+6+d/2+rnd.uniform(0,2)),y+w/2,h/2),(d,w-1.2,h),windows(f'win{i}',tints[i],[.5,.62,.45,.7][i],i))
            # shop front glow and hanging neon
            c=rnd.choice(NEON);k=NEON.index(c)
            box((sx*(half+5.95),y+w/2,2.3),(.25,w*.7,2.6),mat(f'shop{k}',c,.4,emit=2.2,ecol=tuple(.55*a+.3 for a in c)))
            for _ in range(2):
                c2=rnd.choice(NEON);k=NEON.index(c2)
                if rnd.random()<.6:box((sx*(half+4.6),y+rnd.uniform(2,w-2),rnd.uniform(6,16)),(1.9,.25,rnd.uniform(3,8)),mat(f'neon{k}',c2,.4,emit=9))
                else:box((sx*(half+5.8),y+w/2,rnd.uniform(5,22)),(.2,w*.55,.3),mat(f'neon{k}',c2,.4,emit=9))
            y+=w
    lamp=mat('lampm',(1,.7,.35),.4,emit=45,ecol=(1,.66,.32));pole=mat('pole',(.03,.03,.035),.4,.8)
    y=y0+5
    while y<y1:
        for sx in(1,-1):
            box((sx*(half+.6),y,4),(.16,.16,8),pole);box((sx*(half-.9),y,8),(3.2,.14,.14),pole);box((sx*(half-2.2),y,7.9),(1,.35,.08),lamp)
        y+=24
def traffic(x,y,col=(.05,.06,.08),away=True,kind=0):
    r=empty((x,y,0));m=mat('tr%d'%(int(sum(col)*1000)),col,.25,.5,coat=.8);g=mat('glass',(.004,.005,.008),.04);t=mat('rubber',(.012,.012,.013),.55)
    prof=[(-2.2,.35),(-2.25,.85),(-1.6,.98),(-1.0,1.42),(.55,1.45),(1.25,1.0),(2.1,.85),(2.25,.55),(2.2,.32)] if kind==0 else [(-2.3,.35),(-2.35,1.2),(-2.1,1.85),(.7,1.88),(1.4,1.2),(2.25,1.05),(2.35,.6),(2.3,.35)]
    n=len(prof);v=[(sx*(.9 if z<1.05 else .74),yy,z) for sx in(-1,1) for yy,z in prof];f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    o=mesh('tc',v,f,m,r);b=o.modifiers.new('b','BEVEL');b.width=.09;b.segments=3;o.data.shade_smooth()
    box((0,-.25,1.22 if kind==0 else 1.5),(1.62,2.0 if kind==0 else 2.9,.34),g,r,bevel=.05)
    for sx in(1,-1):
        for yy in(-1.4,1.4):
            w=limb((sx*.72,yy,.33),(sx*.86,yy,.33),.33,.33,t,r)
        box((sx*.68,-2.26,.78),(.42,.06,.13),mat('ttl',(1,.02,.01),.3,emit=16),r);box((sx*.66,2.26,.7),(.4,.06,.14),mat('thl',(1,.95,.85),.3,emit=45,ecol=(1,.93,.8)),r)
    light('SPOT',(0,2.4,.7),350,(1,.93,.8),.1,r,spot=1.2,rot=(math.radians(80),0,0))
    if not away:r.rotation_euler=(0,0,math.pi)
    return r
def keyo(o,f,loc=None,rot=None):
    if loc is not None:o.location=loc;o.keyframe_insert('location',frame=f)
    if rot is not None:o.rotation_euler=rot;o.keyframe_insert('rotation_euler',frame=f)
def truck():
    r=empty();cab=mat('cab',(.02,.09,.22),.3,.4,coat=.8);bx=mat('trailer',(.32,.33,.35),.45,.3);t=mat('rubber',(.012,.012,.013),.55);ch=mat('rim',(.5,.52,.56),.22,1)
    box((0,0,2.75),(2.6,13,2.7),bx,r,bevel=.06);box((0,0,1.32),(1.0,13,.16),mat('pole',(.03,.03,.035),.4,.8),r)
    box((0,8.4,2.0),(2.5,2.6,2.9),cab,r,bevel=.18);box((0,9.72,2.6),(2.2,.12,.95),mat('glass',(.004,.005,.008),.04),r)
    for sx in(1,-1):
        for yy in(-5.4,-4.2,6.9,9.1):limb((sx*.95,yy,.52),(sx*1.2,yy,.52),.52,.52,t,r)
        box((sx*.9,9.75,1.15),(.45,.1,.22),mat('thl',(1,.95,.85),.3,emit=45,ecol=(1,.93,.8)),r)
        for k in range(9):box((sx*1.32,-6+k*1.5,1.5),(.04,.18,.09),mat('amber',(1,.35,.02),.3,emit=22),r)
        box((sx*1.32,0,2.5),(.02,12.4,.22),mat('strip',(.1,.6,1),.3,emit=2.5),r)
    return r
def bridge(y0,y1,tow=(60,220),segs=None,lamps=True):
    conc=mat('conc',(.10,.105,.115),.6);steel=mat('steel',(.16,.035,.025),.45,.3);cab=mat('cable',(.05,.05,.055),.4,.7);white=mat('line',(.7,.7,.66),.4)
    lamp=mat('lampm',(1,.7,.35),.4,emit=45,ecol=(1,.66,.32));L=10;out=[]
    y=y0
    while y<y1:
        r=empty((0,y+L/2,0));out.append(r)
        box((0,0,-.55),(17,L-.04,1.1),conc,r);box((0,0,.006),(15.6,L-.04,.012),wet(),r)
        for sx in(1,-1):
            box((sx*8.2,0,.45),(.35,L-.05,.9),conc,r);box((sx*6.5,0,-1.7),(.7,L-.04,1.4),steel,r);box((sx*8.2,0,1.25),(.09,L-.05,.09),cab,r)
            for x in(-3.1,3.1):box((x,0,.02),(.15,4,.012),white,r)
        if lamps and len(out)%2:
            for sx in(1,-1):box((sx*8.2,0,3.6),(.14,.14,5.6),cab,r);box((sx*7.2,0,6.4),(1.3,.34,.09),lamp,r)
        y+=L
    H=62
    for ty in tow:
        for sx in(1,-1):
            box((sx*9.6,ty,H/2-12),(2.0,3.0,H+24),steel,bevel=.12)
            box((sx*9.6,ty,H+.8),(.5,.5,1.2),mat('beacon',(1,.03,.02),.3,emit=60))
        for z in(16,34,52):box((0,ty,z),(18,1.8,2.4),steel,bevel=.1)
    # main cables and hangers
    for sx in(1,-1):
        ts=sorted(tow);pts=[]
        rng=[(ts[i],ts[i+1]) for i in range(len(ts)-1)]
        for a,b in rng+[(ts[0]-(150),ts[0]),(ts[-1],ts[-1]+150)]:
            prev=None
            for k in range(25):
                t=k/24;yy=a+(b-a)*t
                if (a,b) in rng:z=9+(H-9)*(2*t-1)**2
                elif b==ts[0]:z=2+(H-2)*t**1.6
                else:z=2+(H-2)*(1-t)**1.6
                p=(sx*9.6,yy,z)
                if prev:limb(prev,p,.2,.2,cab,seg=8)
                prev=p
                if k%2==0 and y0<yy<y1:limb((sx*8.9,yy,.2),(sx*9.6,yy,z),.045,.045,cab,seg=6)
    return out
def sea(z=-34,size=1400):
    m=mat('sea',(.006,.014,.02),.13);b=m.node_tree.nodes['Principled BSDF'];g=N(m,'ShaderNodeNewGeometry')
    n=N(m,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=.07;n.inputs['Detail'].default_value=8;bu=N(m,'ShaderNodeBump');bu.inputs['Distance'].default_value=3;bu.inputs['Strength'].default_value=.9
    link(m,g.outputs['Position'],n.inputs['Vector']);link(m,n.outputs[0],bu.inputs['Height']);link(m,bu.outputs[0],b.inputs['Normal'])
    s=size/2;o=mesh('sea',[(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[(0,1,2,3)],m);o.location=(0,200,z)
def skyline(y,seed=5,n=46,spread=420,x0=0):
    rnd=random.Random(seed);tints=[(.25,.55,1),(1,.55,.2),(.6,.75,1),(1,.7,.4)]
    for i in range(n):
        h=rnd.uniform(30,150)*(1-.55*abs(i/n*2-1));w=rnd.uniform(12,24);k=rnd.randrange(4)
        box((x0+(i/n-.5)*spread,y+rnd.uniform(-30,50),h/2-30),(w,w,h+10),windows(f'win{k}',tints[k],[.5,.62,.45,.7][k],k))
def debris(cx,cy,cz,n,seed,f0,vel,spread=4,size=.5,fend=100):
    rnd=random.Random(seed);m=mat('conc',(.10,.105,.115),.6)
    for i in range(n):
        s=size*rnd.uniform(.25,1.2);p=Vector((cx+rnd.uniform(-spread,spread),cy+rnd.uniform(-spread*.6,spread*.6),cz));o=box(p,(s,s*rnd.uniform(.5,1.4),s*rnd.uniform(.4,1)),m)
        v=Vector((rnd.uniform(-1,1)*vel*.5,rnd.uniform(-.4,.6)*vel,rnd.uniform(.3,1.1)*vel));w=Vector([rnd.uniform(-5,5) for _ in range(3)])
        for f in range(int(f0),fend,2):
            t=(f-f0)/FPS;keyo(o,f,p+v*t+Vector((0,0,-4.9*t*t)),tuple(w*t))
        o.scale=(0,0,0);o.keyframe_insert('scale',frame=f0-1);o.scale=(1,1,1);o.keyframe_insert('scale',frame=f0)
def sparks(fn,n,seed,f0,f1,vel=9,life=.45,dirv=(0,-1,.35),col=(1,.5,.12)):
    """fn(frame)->point. each spark is a small bright streak with its own flight"""
    rnd=random.Random(seed);m=mat('spark',col,.5,emit=160,ecol=col)
    for i in range(n):
        b=rnd.uniform(f0,f1);p=Vector(fn(b));dv=Vector(dirv)+Vector((rnd.uniform(-.6,.6),rnd.uniform(-.35,.35),rnd.uniform(-.1,.6)));v=dv*vel*rnd.uniform(.5,1.3);L=life*rnd.uniform(.5,1.4)*FPS
        o=box(p,(.018,.16,.018),m);o.rotation_euler=v.to_track_quat('Y','Z').to_euler()
        for k in range(5):
            f=b+L*k/4;t=(f-b)/FPS;q=p+v*t+Vector((0,0,-4.9*t*t));q.z=max(q.z,.02);keyo(o,f,q)
            s=(1-k/4);o.scale=(s,s,s);o.keyframe_insert('scale',frame=f)
        o.scale=(0,0,0);o.keyframe_insert('scale',frame=b-1)
# ---------- people
def helmet(e,hm,suit,acc):
    vis=mat('visor',(.10,.16,.34),.06,1,coat=1);trim=mat('trim',(.05,.8,1),.3,emit=5,ecol=(.05,.75,1));U,Vn=96,64
    def P(a,t,g=0):  # a from the front, t polar
        x=math.sin(t)*math.sin(a);y=math.sin(t)*math.cos(a);z=math.cos(t);front=max(0,math.cos(a))*math.sin(t)
        s=Vector((.136*x,(.158+.030*front*math.exp(-((t-2.05)/.30)**2))*y,.152*z if z>0 else .165*z));s.x*=1-.13*max(0,-z)
        return s*(1+g)
    hole=lambda a,t:abs(a)<1.22-.10*abs((t-1.42)/.3)**2 and 1.13<t<1.74+.10*abs(a)
    v=[];f=[];fv=[]
    for i in range(Vn+1):
        for j in range(U):v.append(P(2*math.pi*j/U-math.pi,2.62*i/Vn))
    for i in range(Vn):
        for j in range(U):
            a=2*math.pi*(j+.5)/U-math.pi;t=2.62*(i+.5)/Vn;q=(i*U+j,(i+1)*U+j,(i+1)*U+(j+1)%U,i*U+(j+1)%U);(fv if hole(a,t) else f).append(q)
    o=mesh('shell',v,f,hm,e,True);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.010;so.offset=1
    mesh('visor',v,fv,vis,e,True)
    pts=[P(a,1.12+.0*a,.055) for a in[-1.15+2.3*k/24 for k in range(25)]]
    for k in range(24):limb(pts[k],pts[k+1],.0028,.0028,trim,e,8)
    for sx in(1,-1):
        limb((sx*.130,-.005,-.004),(sx*.139,-.005,-.004),.026,.022,suit,e);limb((sx*.139,-.005,-.004),(sx*.142,-.005,-.004),.012,.012,acc,e)
        for k in range(3):limb((sx*.020,.186-.004*k,-.088-.014*k),(sx*.058,.166-.004*k,-.088-.014*k),.0035,.0035,suit,e,8)
    pb=[P(a,1.76+.06*abs(a),.03) for a in[-1.0+2.0*k/20 for k in range(21)]]
    for k in range(20):limb(pb[k],pb[k+1],.0022,.0022,acc,e,8)
    limb((0,-.03,-.23),(0,-.02,-.14),.115,.092,suit,e)
def courier(par=None,pose='stand',box_=True,phase=0,medic=False,up=0):
    r=empty(par=par);suit=mat('suit',(.012,.013,.017),.32,.1,coat=.3) if not medic else mat('scrub',(.03,.22,.25),.7);acc=mat('accent',(1,.03,.02),.4,emit=2.4) if not medic else suit
    skin=mat('skin',(.32,.17,.1),.5);hm=mat('helm',(.55,.56,.58),.22,.1,coat=1)
    s=math.sin(phase);lean=.28 if pose=='run' else 0;hip=Vector((0,0,.95));ch=hip+Vector((0,lean*.5,.48));hd=ch+Vector((0,.1*lean+.03,.33))
    limb(hip,ch,.155,.185,suit,r);limb(ch+Vector((-.17,0,.02)),ch+Vector((.17,0,.02)),.1,.1,suit,r)
    limb(ch,hd,.07,.07,suit if not medic else skin,r)
    for sd in(1,-1):
        a=(s*sd*.75 if pose=='run' else .04*sd);kn=hip+Vector((sd*.1,math.sin(a)*.46,-math.cos(a)*.46));back=max(0,-a)*1.5+(.25 if pose=='run' else .03);ft=kn+Vector((0,math.sin(a-back)*.46,-math.cos(a-back)*.46))
        limb(hip+Vector((sd*.1,0,0)),kn,.1,.075,suit,r);limb(kn,ft,.07,.05,suit,r);limb(ft,ft+Vector((0,.17,-.02)),.055,.045,suit,r)
        sh=ch+Vector((sd*.21,0,.04));el=sh+Vector((sd*.07,.1,-.27));hn=Vector((sd*.17,.42+lean*.4,1.12))
        if not box_ and pose!='run':el=sh+Vector((sd*.05,-.02,-.29));hn=el+Vector((0,.06,-.27))
        limb(sh,el,.06,.05,suit,r);limb(el,hn,.047,.04,suit,r);sphere(hn,.05,suit if not medic else skin,r)
        limb(sh+Vector((0,-.045,.04)),el+Vector((sd*.045,-.0,.05)),.012,.012,acc,r,8)
    if medic:sphere(hd+Vector((0,.01,.09)),(.1,.115,.13),skin,r);sphere(hd+Vector((0,-.005,.13)),(.108,.12,.11),mat('cap',(.02,.16,.18),.8),r)
    else:
        helmet(empty(hd+Vector((0,.01,.09)),r),hm,suit,acc)
    if box_:organ_box(empty((0,.5+lean*.4,1.13),r),beat=0)
    return r
def heart(par,scale=1,name='heartm'):
    m=mat(name,(.36,.012,.014),.3,coat=.55);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Subsurface Weight'].default_value=.35;b.inputs['Subsurface Radius'].default_value=(.012,.003,.002);b.inputs['Emission Color'].default_value=(1,.05,.03,1);b.inputs['Emission Strength'].default_value=.2
    tc=N(m,'ShaderNodeTexCoord');n=N(m,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=38;n.inputs['Detail'].default_value=5;r=N(m,'ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=(.20,.006,.008,1);r.color_ramp.elements[1].color=(.62,.10,.06,1)
    link(m,tc.outputs['Object'],n.inputs[0]);link(m,n.outputs[0],r.inputs[0]);link(m,r.outputs[0],b.inputs['Base Color'])
    bu=N(m,'ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.004;link(m,n.outputs[0],bu.inputs['Height']);link(m,bu.outputs[0],b.inputs['Normal'])
    art=mat('artery',(.75,.03,.02),.25,coat=.6,emit=.25);vein=mat('vein',(.10,.09,.30),.3,coat=.5);aor=mat('aorta',(.72,.10,.07),.3,coat=.6)
    root=empty(par=par);root.scale=(scale,)*3
    v=[];f=[];U,Vn=56,44
    def P(a,t):  # t 0 top .. 1 tip
        r=.060*math.sin(math.pi*min(1,t*1.0))**.55*(1-.42*t**1.7)+.0005
        x=r*1.02*math.cos(a);y=r*.80*math.sin(a);z=.052-.128*t
        cx=.026*t**1.6; groove=.0065*math.exp(-((a+math.pi/2-.45+1.1*t)/.22)**2)*math.sin(math.pi*t)
        k=1-groove/max(r,.01)
        if t<.42:x+=.012*math.cos(a)*(1-t/.42)
        return (x*k+cx,y*k,z+(.012*abs(math.cos(a)) if t<.3 else .012*abs(math.cos(a))*max(0,1-(t-.3)/.2)))
    for i in range(Vn+1):
        for j in range(U):v.append(P(2*math.pi*j/U-math.pi,i/Vn))
    for i in range(Vn):
        for j in range(U):f.append((i*U+j,(i+1)*U+j,(i+1)*U+(j+1)%U,i*U+(j+1)%U))
    o=mesh('heart',v,f,m,root,True);o.data.validate()
    def pipe(pts,r1,r2,mm):
        for k in range(len(pts)-1):
            q=lambda i:r1+(r2-r1)*i/(len(pts)-1)
            limb(pts[k],pts[k+1],q(k),q(k+1),mm,root,12)
    pipe([(-.006+.0+.030*math.cos(math.pi*(1-k/12)),.004,.055+.012+.034*math.sin(math.pi*k/12)) for k in range(12)]+[(.026,.012,.045)],.0165,.0145,aor)
    for x0 in(-.012,.003,.016):pipe([(x0,.004,.095),(x0*1.35,.004,.125)],.0065,.0058,aor)
    pipe([(-.040,.006,.02),(-.043,.006,.06),(-.044,.006,.105)],.0135,.012,vein)
    pipe([(.006,-.026,.03),(.018,-.026,.056),(.040,-.014,.068),(.064,-.006,.070)],.0145,.0115,vein)
    def on(a,t):p=Vector(P(a,t));return p*1.0+Vector((math.cos(a),math.sin(a),0))*.0012
    A=lambda t:-math.pi/2+.45-1.1*t
    pipe([on(A(t)+.05,t) for t in[.16+.78*k/14 for k in range(15)]],.0032,.0010,art);pipe([on(A(t)+.17,t) for t in[.2+.7*k/12 for k in range(13)]],.0022,.0008,vein)
    for t0,da,mm in((.28,-1.1,art),(.42,-.9,vein),(.55,-.75,art),(.34,1.15,art),(.5,.9,vein),(.62,.7,art)):
        pipe([on(A(t0)+da*k/7,t0+.17*k/7+.018*math.sin(k*1.7)) for k in range(8)],.0020,.0006,mm)
    return root
def organ_box(par,beat=0,detail=False):
    met=mat('case',(.55,.57,.6),.25,.9);gl=mat('boxglass',(.85,.97,1),.02,trans=1,ior=1.12);led=mat('led',(.1,.85,1),.3,emit=7,ecol=(.08,.75,1))
    w,d,h=.40,.28,.26
    for z in(-h/2,h/2):box((0,0,z),(w,d,.035),met,par,bevel=.01);
    for sx in(1,-1):
        for sy in(1,-1):box((sx*(w/2-.012),sy*(d/2-.012),0),(.022,.022,h),met,par,bevel=.004)
    for z,s in((-h/2+.022,1),(h/2-.022,1)):
        for sy in(1,-1):box((0,sy*(d/2-.03),z),(w-.07,.008,.008),led,par)
    if detail:
        box((0,0,0),(w-.03,d-.03,h-.05),gl,par)
    box((0,0,h/2+.045),(.16,.03,.02),met,par,bevel=.008);
    for sx in(1,-1):box((sx*.07,0,h/2+.03),(.02,.025,.04),met,par)
    H=heart(par,1.12 if detail else 1.0);H.location=(-.008,0,-.012)
    light('AREA',(0,-.09,.105),.55 if detail else 4,(.75,.93,1),.12,par,look=None,rot=(math.radians(35),0,0))
    light('POINT',(.0,.10,.02),.5,(1,.15,.08),.04,par)
    return H
# ---------- camera and render
class Cam:
    def __init__(s,lens=35,dof=None,f=2.8):
        c=D.cameras.new('c');s.o=D.objects.new('c',c);C.scene.collection.objects.link(s.o);C.scene.camera=s.o;c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_end=2500;c.clip_start=.02;s.c=c
        if dof:c.dof.use_dof=True;c.dof.focus_distance=dof;c.dof.aperture_fstop=f
    def key(s,f,p,look,roll=0,lens=None):
        s.o.location=p;d=Vector(look)-Vector(p);q=d.to_track_quat('-Z','Y');q=q@Euler((0,0,roll)).to_quaternion();e=q.to_euler('XYZ',s.o.rotation_euler);s.o.rotation_euler=e
        s.o.keyframe_insert('location',frame=f);s.o.keyframe_insert('rotation_euler',frame=f)
        if lens:s.c.lens=lens;s.c.keyframe_insert('lens',frame=f)
def shake(f,a,s=0):
    return Vector((noise.noise((f*.31,s,0)),noise.noise((f*.29,s,7)),noise.noise((f*.33,s,13))))*a
def world(col=(.012,.02,.036),st=1,storm=False):
    w=D.worlds.new('w');C.scene.world=w;w.use_nodes=True;nt=w.node_tree;b=nt.nodes.get('Background')
    b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=st
    if storm:
        class W:node_tree=nt
        g=N(W,'ShaderNodeTexCoord');mp=N(W,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.2);n=N(W,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.3;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.62;n.inputs['Distortion'].default_value=.6
        r=N(W,'ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[1].position=.70;e[0].color=(.006,.010,.02,1);e[1].color=(.075,.115,.18,1)
        sp=N(W,'ShaderNodeSeparateXYZ');hr=N(W,'ShaderNodeValToRGB');h=hr.color_ramp.elements;h[0].position=.0;h[1].position=.34;h[0].color=(.16,.13,.13,1);h[1].color=(0,0,0,1)
        ad=N(W,'ShaderNodeMix',data_type='RGBA',blend_type='ADD');ad.inputs[0].default_value=1
        link(W,g.outputs['Generated'],mp.inputs[0]);link(W,mp.outputs[0],n.inputs[0]);link(W,n.outputs[0],r.inputs[0]);link(W,g.outputs['Generated'],sp.inputs[0]);link(W,sp.outputs[2],hr.inputs[0])
        link(W,r.outputs[0],ad.inputs[6]);link(W,hr.outputs[0],ad.inputs[7]);link(W,ad.outputs[2],b.inputs[0])
    return b
def setup(spp=12,W=540,H=960,blur=.5):
    s=C.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=spp;s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.06;s.cycles.max_bounces=5;s.cycles.diffuse_bounces=1;s.cycles.glossy_bounces=3;s.cycles.transmission_bounces=4;s.cycles.transparent_max_bounces=6;s.cycles.volume_bounces=0
    s.cycles.caustics_reflective=False;s.cycles.caustics_refractive=False;s.cycles.sample_clamp_indirect=4;s.cycles.use_light_tree=True
    s.render.resolution_x=W;s.render.resolution_y=H;s.render.resolution_percentage=100;s.render.fps=FPS;s.render.use_persistent_data=os.environ.get('PD','0')=='1';s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('TH','2'))
    if blur:s.render.use_motion_blur=True;s.render.motion_blur_shutter=blur
    vl=s.view_layers[0];vl.use_pass_z=True
    im=s.render.image_settings
    try:im.media_type='MULTI_LAYER_IMAGE'
    except Exception:pass
    im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='16';im.exr_codec='DWAA'
