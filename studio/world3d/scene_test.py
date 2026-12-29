# original style test: a giant phone cut open into layers, standing in fields at dusk
import bpy,math,random,time,sys
from mathutils import Vector
random.seed(4);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,c,r=.5,m=0,e=0,ec=None,a=1):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if e:b.inputs['Emission Color'].default_value=(*(ec or c),1);b.inputs['Emission Strength'].default_value=e
    return M
cube=bpy.data.meshes.new('c');import bmesh
bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bm.to_mesh(cube)
def box(x,y,z,sx,sy,sz,M,bev=0,par=None):
    me=cube.copy() ;me.materials.clear();me.materials.append(M);o=bpy.data.objects.new('b',me);S.collection.objects.link(o);o.location=(x,y,z);o.scale=(sx,sy,sz)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
fields=[mat(f'f{i}',c,1) for i,c in enumerate([(.03,.06,.02),(.05,.075,.02),(.02,.045,.018),(.07,.06,.025),(.035,.05,.03)])]
for i in range(-16,17):
    for j in range(-6,34):
        box(i*9,j*8,-.5+random.uniform(-.04,.04),9.02,8.02,1,random.choice(fields))
warm=mat('w',(1,.5,.18),.5,0,6,(1,.42,.10));cool=mat('cl',(.4,.9,1),.5,0,4,(.2,.75,1))
for i in range(700):
    x,y=random.uniform(-140,140),random.uniform(30,260);box(x,y,.4,.22,.22,.25,warm)
steel=mat('st',(.42,.47,.52),.28,.9);dark=mat('d',(.02,.025,.03),.35,.4);glass=mat('g',(.05,.09,.13),.06,.2);gold=mat('go',(1,.62,.22),.25,1);green=mat('gr',(.02,.16,.10),.45,.2);red=mat('re',(1,.2,.12),.4,0,5,(1,.18,.08));white=mat('wh',(.85,.85,.82),.5)
sand=mat('sa',(.32,.2,.12),1);box(0,6,.15,20,30,.3,sand)
for k in range(34):
    for q in(-1,1):box(q*9.7,-8.4+k*.87,.45,.12,.12,.4,warm)
W,L=11,20
def layer(z,M,rim):
    box(0,6,z,W,L,.35,M,.12)
    for q in(-1,1):box(q*W/2,6,z,.10,L,.12,rim);box(0,6+q*L/2,z,W,.10,.12,rim)
zs=[1.2,5.2,9.2,13.2,17]
layer(zs[0],steel,warm);layer(zs[1],dark,warm);layer(zs[2],green,cool);layer(zs[3],dark,warm);layer(zs[4],glass,cool)
for q in(-2.4,2.4):box(q,6,zs[1]+.7,4,15,1.1,mat('bat',(.9,.42,.10),.35,.1,.25,(1,.25,.04)),.2)
for i in range(120):
    x,y=random.uniform(-4.8,4.8),random.uniform(-3,15);h=random.choice([.3,.5,.9]);box(x,y,zs[2]+.18+h/2,random.uniform(.3,1.3),random.uniform(.3,1.3),h,random.choice([dark,steel,gold,white,dark]),.03)
box(0,7,zs[2]+.8,3.2,3.2,1.2,gold,.1);box(0,7,zs[2]+1.45,2.2,2.2,.12,cool)
for i in range(3):box(-3.6,12-i*2.2,zs[3]+.8,1.8,1.8,1.3,steel,.25);box(-3.6,12-i*2.2,zs[3]+1.5,1.1,1.1,.1,cool)
for i in range(4):
    for j in range(6):box(-3.9+i*2.6,-1.8+j*3,zs[4]+.25,1.7,1.7,.12,mat('ap',random.choice([(.9,.2,.2),(.2,.6,1),(1,.75,.1),(.2,.85,.45),(.8,.3,.9)]),.4,0,1.1),.25)
for x in(-W/2,W/2):
    for y in(6-L/2,6+L/2):box(x,y,9,.05,.05,17,white)
for i in range(60):box(random.uniform(-7,7),random.uniform(-6,10),19+random.random()*9,.35,.35,.05,random.choice([gold,green,red])).rotation_euler=[random.random()*6 for _ in'abc']
people=mat('p',(.9,.5,.2),.6,0,1)
for i in range(26):box(random.uniform(-9,9),-7-random.random()*2,.65,.16,.12,.6,people)
hill=mat('h',(.006,.012,.016),1)
for i in range(40):
    a=box(-300+i*15+random.uniform(-5,5),285,random.uniform(-6,-1),34,20,20,hill);a.rotation_euler[1]=.78
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;N=nt.nodes;bg=N['Background'];tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');cr=N.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1
e=cr.color_ramp.elements;e[0].position=0;e[0].color=(.62,.13,.02,1);e[1].position=.30;e[1].color=(.004,.012,.022,1)
for p,c in((.035,(.34,.07,.014,1)),(.085,(.02,.045,.055,1))):q=e.new(p);q.color=c
def area(x,y,z,s,p,c,t):
    l=bpy.data.lights.new('a','AREA');l.size=s;l.energy=p;l.color=c;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
area(-26,-16,30,12,9000,(.55,.8,1),(0,6,9));area(24,30,20,10,14000,(1,.5,.22),(0,6,9));area(4,-22,8,8,2200,(1,.75,.5),(0,4,8))
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.lens=32;co.location=(23,-42,25);co.rotation_euler=(Vector((0,7,13.5))-co.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';S.cycles.samples=40;S.cycles.use_denoising=True;S.cycles.max_bounces=4;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.5
S.render.resolution_x,S.render.resolution_y=720,1280;S.render.filepath='/home/claude/world3d/test.png';S.render.use_persistent_data=True
t=time.time();bpy.ops.render.render(write_still=True);print('FIRST',time.time()-t)
