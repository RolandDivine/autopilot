import numpy as np,json,re
exec(open('gencar.py').read().split("open(P+'body.part.txt'")[0])
g=lambda y,c,s:float(np.exp(-((y-c)/s)**2))
CR=(7,9,12)      # creases: shoulder line, wing crest, bonnet dome
def body(y,ins=0,dbl=True):
    w,b,s,t=W(y),B(y),S(y),T(y);h=s-b
    f=1/(1+np.exp((y+1000)/90));dome=20*g(y,-1500,420);tr=16*g(y,-1560,430)
    r=[(0,b),(.45*w,b),(.80*w,b+2),(.93*w,b+.07*h),(.972*w,b+.24*h),(.950*w-6*g(y,-150,620),b+.42*h),(.968*w,b+.60*h),(1.0*w,b+.775*h),(.978*w,b+.90*h),(.90*w,s+5*f),(.76*w,s-.12*(s-t)-7-tr),(.56*w,t+.12*(s-t)-tr*.7),(.35*w,t+4+dome*.9),(.17*w,t+9+dome)]
    full=r+[(0,t+10+dome)]
    p=np.array(full+[(-x,z) for x,z in r[:0:-1]])
    if ins:
        n=len(p);tg=np.roll(p,-1,0)-np.roll(p,1,0);nr=np.c_[tg[:,1],-tg[:,0]];nr/=np.linalg.norm(nr,axis=1)[:,None];p=p-nr*ins
    N_=len(r);idx=set(CR)|{2*N_-i for i in CR};o=[]
    for i,(x,z) in enumerate(p):
        o.append((x,y,z))
        if dbl and i in idx:o.append((x,y,z))
    o.append((p[0][0],y,p[0][1]));return o
ys=np.unique(np.concatenate([np.linspace(-2320,-2050,8),np.linspace(-2050,2050,25),np.linspace(2050,2300,6)]))
SEW=lambda secs:'[[\n    '+',\n    '.join(fmt(s) for s in secs)+'\n  ]]'
def cabs(y,out=0):
    w,t=CW(y),CT(y);b=700;h=t-b
    r=[(0,b),(.6*w,b),(w,b),(1.0*w,b+.30*h),(.955*w,b+.52*h),(.87*w,b+.72*h),(.74*w,b+.88*h),(.54*w,b+.965*h),(.28*w,b+.995*h)]
    p=np.array(r+[(0,t)]+[(-x,z) for x,z in r[:0:-1]])
    if out:
        tg=np.roll(p,-1,0)-np.roll(p,1,0);nr=np.c_[tg[:,1],-tg[:,0]];nr/=np.linalg.norm(nr,axis=1)[:,None];p=p+nr*out
    return [(x,y,z) for x,z in p]+[(p[0][0],y,p[0][1])]
LAMP='polygon([[398 mm, 492 mm], [470 mm, 474 mm], [790 mm, 520 mm], [905 mm, 640 mm], [860 mm, 668 mm], [640 mm, 604 mm], [420 mm, 548 mm]], corner: 9 mm)'
LAMPM='mirror(right_lamp, across: y)'
open(P+'body.part.txt','w').write('''partdown 3
part "Body shell" {
  material "Metallic gloss paint on carbon fiber" (density: 1600 kg/m3)
  color "#b80f0a"
  made by layup then coat
  or made by "clay milling" as "Clay model"
  param arch_front = 392 mm in 380..410 mm "Front wheel arch radius"
  param arch_rear = 402 mm in 390..420 mm "Rear wheel arch radius"
  param gap = 5 mm in 3..8 mm "Panel gap"
  // The flowing shell, with crisp creases along the shoulder, the wings and the bonnet dome.
  // rough: a solid styling model, not a hollow shell with a cabin inside.
  shell_form = sew('''+SEW([body(y) for y in ys])+''')
  // Wheel arches, open at the sides.
  sketch arch_plan on yz { arches = circle(r: arch_front, center: [-1420 mm, 345 mm]) + circle(r: arch_rear, center: [1380 mm, 355 mm]) }
  right_arches = cut(arch_plan, depth: 400 mm, from: -1050 mm)
  left_arches = mirror(right_arches, across: yz)
  // Deep pockets for the headlights.
  sketch lamp_plan on xz(2400 mm) { right_lamp = '''+LAMP+'''
    lamps = right_lamp + '''+LAMPM+''' }
  lamp_pockets = cut(lamp_plan, depth: 450 mm)
  // Three air intakes in the nose.
  sketch nose_plan on xz(2400 mm) { right_intake = polygon([[330 mm, 232 mm], [700 mm, 250 mm], [745 mm, 420 mm], [600 mm, 440 mm], [400 mm, 372 mm]], corner: 16 mm)
    intakes = right_intake + mirror(right_intake, across: y) + polygon([[-262 mm, 232 mm], [262 mm, 232 mm], [330 mm, 372 mm], [180 mm, 398 mm], [-180 mm, 398 mm], [-330 mm, 372 mm]], corner: 16 mm) }
  nose_intakes = cut(nose_plan, depth: 470 mm)
  // Bonnet air outlets, which let the radiator air out over the windscreen.
  sketch outlet_plan on xy(1000 mm) { right_outlet = polygon([[95 mm, -1890 mm], [345 mm, -1800 mm], [430 mm, -1500 mm], [385 mm, -1440 mm], [130 mm, -1530 mm]], corner: 22 mm)
    outlets = right_outlet + mirror(right_outlet, across: y) }
  bonnet_outlets = cut(outlet_plan, depth: 440 mm)
  // Louvre openings over the front wheels.
  sketch louvre_plan on xy(1000 mm) { right_louvre = polygon([[640 mm, -1640 mm], [815 mm, -1610 mm], [835 mm, -1220 mm], [690 mm, -1190 mm]], corner: 18 mm)
    louvres = right_louvre + mirror(right_louvre, across: y) }
  wing_louvres = cut(louvre_plan, depth: 400 mm)
  // Bonnet shut line.
  sketch bonnet_plan on xy(1000 mm) { half_line = stroke([[0, -2135 mm], [330 mm, -2085 mm], [560 mm, -1900 mm], [600 mm, -1500 mm], [610 mm, -1080 mm], [560 mm, -985 mm]], width: gap)
    bonnet_line = half_line + mirror(half_line, across: y) }
  bonnet_gap = cut(bonnet_plan, depth: 415 mm)
  // Side intakes that feed the engine, ahead of the rear wheels.
  sketch scoop_plan on yz(1100 mm) { scoop = polygon([[430 mm, 400 mm], [900 mm, 300 mm], [930 mm, 640 mm], [780 mm, 690 mm]], corner: 30 mm) }
  right_scoop = cut(scoop_plan, depth: 330 mm)
  left_scoop = mirror(right_scoop, across: yz)
  // Outlet behind the front wheel, and the door shut lines with a flush handle slot.
  sketch side_plan on yz(1100 mm) { outlet = polygon([[-985 mm, 300 mm], [-880 mm, 280 mm], [-850 mm, 560 mm], [-930 mm, 600 mm]], corner: 14 mm)
    door = stroke([[-760 mm, 780 mm], [-790 mm, 440 mm], [-730 mm, 296 mm], [310 mm, 296 mm], [395 mm, 420 mm], [470 mm, 780 mm]], width: gap)
    handle = slot(from: [150 mm, 575 mm], to: [320 mm, 590 mm], width: 26 mm) }
  right_side = cut(side_plan, depth: 230 mm)
  left_side = mirror(right_side, across: yz)
  // The cabin: a tub under the glass, down to the floor.
  sketch cabin_plan on xy(1000 mm) { half = polygon([[0, -820 mm], [380 mm, -820 mm], [560 mm, -640 mm], [640 mm, -380 mm], [690 mm, 0], [690 mm, 350 mm], [650 mm, 640 mm], [560 mm, 860 mm], [0, 860 mm]])
    tub = half + mirror(half, across: y) }
  cabin = cut(cabin_plan, depth: 700 mm)
  // Bays in the sills, where the lift fans slide home for the road.
  sketch bay_plan on yz(1100 mm) { bay = rect(1900 mm, 134 mm, center: [0, 218 mm], corner: 8 mm) }
  right_bay = cut(bay_plan, depth: 790 mm)
  left_bay = mirror(right_bay, across: yz)
  // The recess that the tail light sits in.
  sketch tail_plan on xz(-2115 mm) { recess = rect(1560 mm, 74 mm, center: [0, 700 mm], corner: 30 mm) + rect(1300 mm, 150 mm, center: [0, 545 mm], corner: 30 mm) }
  tail_recess = cut(tail_plan, depth: 300 mm)
  // Round ports for the two rear thrusters.
  sketch port_plan on xz(-1990 mm) { ports = circle(d: 240 mm, center: [330 mm, 540 mm]) + circle(d: 240 mm, center: [-330 mm, 540 mm]) }
  thruster_ports = cut(port_plan, depth: 420 mm)
  // Dark linings inside every opening, so only the outside is painted.
  color cabin.walls + cabin.floor "#202327"
  color right_arches.walls + left_arches.right_arches.walls "#17191c"
  color nose_intakes.walls + bonnet_outlets.walls + bonnet_outlets.floor + wing_louvres.walls + wing_louvres.floor "#17191c"
  color tail_recess.walls + tail_recess.start + thruster_ports.walls + thruster_ports.start "#17191c"
  color right_scoop.floor + left_scoop.right_scoop.floor + right_bay.walls + left_bay.right_bay.walls "#17191c"
  color lamp_pockets.walls + lamp_pockets.floor "#17191c"
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
  frame right_bay_end = place(origin: [630 mm, 0, 218 mm], z: [1, 0, 0], x: [0, 0, 1])
  frame left_bay_end = place(origin: [-630 mm, 0, 218 mm], z: [-1, 0, 0], x: [0, 0, 1])
}
''')
open(P+'canopy.part.txt','w').write('''partdown 3
part "Glass canopy" {
  material "Clear polycarbonate" (density: 1200 kg/m3)
  color "#8fa9b5"
  made by thermoform then coat
  or made by mold
  // One wraparound screen, from the cowl to the engine deck.
  canopy = sew('''+SEW([cabs(y) for y in cs])+''')
  // Hollow, so you can see the cabin.
  inside = cut(sew: '''+SEW([cabs(y,-6) for y in cs])+''')
  sketch base_plan on xy(712 mm) { all = rect(3000 mm, 4000 mm) }
  open_base = cut(base_plan, depth: 80 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
open(P+'cabin_frame.part.txt','w').write('''partdown 3
part "Cabin frame" {
  material "Carbon fiber" (density: 1600 kg/m3)
  color "#1d2023"
  made by layup then coat
  or made by print(process: "SLS"), material "PA12"
  // A skin a little proud of the glass, cut down to the pillars, roof spine and window seals.
  skin_form = sew('''+SEW([cabs(y,7) for y in cs])+''')
  sketch frame_plan on xy { half = stroke([[640 mm, -700 mm], [585 mm, -420 mm], [505 mm, -80 mm], [470 mm, 260 mm], [430 mm, 700 mm], [330 mm, 1250 mm], [220 mm, 1700 mm]], width: 46 mm) + stroke([[470 mm, 260 mm], [560 mm, 330 mm], [760 mm, 420 mm]], width: 60 mm)
    roof = polygon([[-70 mm, 330 mm], [70 mm, 330 mm], [70 mm, 900 mm], [-70 mm, 900 mm]]) + rect(980 mm, 40 mm, center: [0, 330 mm]) + rect(1500 mm, 900 mm, center: [0, 1330 mm])
    cowl = rect(1500 mm, 60 mm, center: [0, -940 mm])
    frame_shape = half + mirror(half, across: y) + roof + cowl }
  frame_only = cut(frame_plan, outside: true)
  hollow = cut(sew: '''+SEW([cabs(y,-6) for y in np.linspace(-990,1730,24).clip(-960,1700)] if False else [cabs(y,-6) for y in cs])+''')
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
inn=[body(y,7) for y in ys]
open(P+'lamp_cover.part.txt','w').write('''partdown 3
part "Headlight glass" {
  material "Clear polycarbonate" (density: 1200 kg/m3)
  color "#dcebf3"
  made by injection_mold then coat
  or made by thermoform
  // Takes the body's own surface, so the lens sits flush in the wing.
  outer = sew('''+SEW([body(y) for y in ys if y<-1500])+''')
  sketch lamp_plan on xz(2400 mm) { right_lamp = '''+LAMP+'''
    lamps = offset(right_lamp, -3 mm) + offset('''+LAMPM+''', -3 mm) }
  lens_only = cut(lamp_plan, outside: true)
  hollow = cut(sew: '''+SEW([body(y,7) for y in ys if y<-1500])+''')
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
# projector centres (x,z,y front)
PR=[(505,524,-2150,30),(612,549,-2105,31),(722,582,-2055,32)]
circ=lambda d:' + '.join(f'circle(d: {2*r+d} mm, center: [{x} mm, {z} mm])' for x,z,y,r in PR)
open(P+'headlight.part.txt','w').write('''partdown 3
part "Headlight housing" {
  material "ABS"
  color "#22262b"
  made by injection_mold
  or made by print, material "ABS"
  // The dark tray at the back of each pocket.
  sketch tray_plan on xz(1960 mm) { right_lamp = '''+LAMP+'''
    trays = offset(right_lamp, -4 mm) + offset('''+LAMPM+''', -4 mm) }
  tray = extrude(tray_plan, 14 mm)
'''+''.join(f'''  sketch barrel_plan_{i} on xz({1960} mm) {{ ring_{i} = circle(d: {2*r+16} mm, center: [{x} mm, {z} mm]) - circle(d: {2*r+2} mm, center: [{x} mm, {z} mm])
    fins_{i} = circle(d: {2*r+26} mm, center: [{x} mm, {z} mm]) - circle(d: {2*r+2} mm, center: [{x} mm, {z} mm]) }}
  barrel_{i} = extrude(barrel_plan_{i}, {-y-1960} mm)
  left_barrel_{i} = mirror(barrel_{i}, across: yz)
''' for i,(x,z,y,r) in enumerate(PR)).replace('fins_','rib_')+'''  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
open(P+'lamp_light.part.txt','w').write('''partdown 3
part "Headlight LEDs" {
  material "LED polycarbonate" (density: 1200 kg/m3)
  color "#f2fbff"
  made by injection_mold
  or made by print(process: "SLA"), material "Resin" (density: 1150 kg/m3)
'''+''.join(f'''  // Projector lens {i+1}, a dome in its barrel.
  sketch lens_plan_{i} on xz({-y-34} mm) {{ lens_{i} = circle(d: {2*r} mm, center: [{x} mm, {z} mm]) }}
  lens_body_{i} = extrude(lens_plan_{i}, 14 mm)
  lens_edge_{i} = fillet(edges(lens_body_{i}.end), 12 mm)
''' for i,(x,z,y,r) in enumerate(PR))+'''  // The daytime running light: a thin blade along the top edge, with a hooked end.
  sketch blade_plan on xz(1974 mm) { blade = stroke([[430 mm, 534 mm], [640 mm, 588 mm], [858 mm, 652 mm]], width: 9 mm) + stroke([[790 mm, 536 mm], [880 mm, 634 mm]], width: 7 mm) }
  blade = extrude(blade_plan, 60 mm)
  left_side = mirror(lens_body_0 + lens_edge_0 + lens_body_1 + lens_edge_1 + lens_body_2 + lens_edge_2 + blade, across: yz)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
sl='';k=0
def surf(x,y):
    s=np.array(body(y,0,False));m=(s[:,2]>S(y)-120)&(s[:,0]>=-1);q=s[m];q=q[np.argsort(q[:,0])];return float(np.interp(x,q[:,0],q[:,2]))
blades=[]
for y,x0,x1 in((-1820,110,350),(-1745,112,372),(-1670,116,392),(-1595,120,410),(-1520,128,425)):
    z=surf((x0+x1)/2,y);blades.append((x0-20,x1+20,y,z-6))
for y in np.linspace(-1580,-1240,6):
    z=surf(745,y);blades.append((655,835,y,z-6))
for x0,x1,y,z in blades:
    sl+=f'''  sketch slat_plan_{k} on yz({x0:.0f} mm) {{ slat_{k} = polygon([[{y-34:.0f} mm, {z-40:.0f} mm], [{y+30:.0f} mm, {z:.0f} mm], [{y+36:.0f} mm, {z-7:.0f} mm], [{y-28:.0f} mm, {z-48:.0f} mm]], corner: 2 mm) }}
  slat_{k} = extrude(slat_plan_{k}, {x1-x0:.0f} mm)
''';k+=1
open(P+'vents.part.txt','w').write('''partdown 3
part "Vent blades" {
  material "Carbon fiber" (density: 1600 kg/m3)
  color "#1d2023"
  made by layup then coat
  or made by print(process: "SLS"), material "PA12"
  // Angled blades in the bonnet outlets and over the front wheels.
'''+sl+'  left_slats = mirror('+' + '.join(f'slat_{i}' for i in range(k))+''', across: yz)
  // Pans below the openings, which close off the view into the body.
  sketch pan_plan on xy(566 mm) { right_pan = polygon([[80 mm, -1900 mm], [360 mm, -1810 mm], [445 mm, -1490 mm], [390 mm, -1425 mm], [115 mm, -1520 mm]])
    pans = right_pan + mirror(right_pan, across: y) }
  pans = extrude(pan_plan, 10 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
open(P+'grille.part.txt','w').write('''partdown 3
part "Honeycomb grilles" {
  material "Aluminum mesh" (density: 2700 kg/m3)
  color "#2b2f34"
  made by laser then coat
  or made by waterjet
  param cell = 30 mm in 24..44 mm "Honeycomb pitch"
  // One plate behind all three nose intakes, pierced with hexagons.
  sketch grille_plan on xz(2060 mm) { plate_area = rect(1560 mm, 240 mm, center: [0, 335 mm])
    cells = repeat(ngon(6, across: cell - 5 mm), at: spread(rect(1520 mm, 215 mm, center: [0, 335 mm]), step: cell, margin: cell / 2, stagger: true))
    outline = plate_area - cells }
  plate = extrude(grille_plan, 8 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
open(P+'mirror.part.txt','w').write('''partdown 3
part "Door mirrors" {
  material "Metallic gloss paint on carbon fiber" (density: 1600 kg/m3)
  color "#b80f0a"
  made by layup then coat
  or made by injection_mold, material "ABS"
  // A teardrop housing on a slim stalk. It is the same shape on both doors.
  sketch rear_face on xz(560 mm) { rear = polygon([[905 mm, 813 mm], [1085 mm, 825 mm], [1100 mm, 907 mm], [930 mm, 907 mm]], corner: 26 mm) }
  sketch middle on xz(650 mm) { mid = polygon([[915 mm, 821 mm], [1075 mm, 833 mm], [1086 mm, 895 mm], [935 mm, 895 mm]], corner: 26 mm) }
  sketch nose on xz(735 mm) { tip = polygon([[960 mm, 845 mm], [1040 mm, 850 mm], [1045 mm, 875 mm], [966 mm, 875 mm]], corner: 10 mm) }
  housing = loft([rear_face, middle, nose])
  sketch glass_plan on housing.start { glass_recess = polygon([[-918 mm, 823 mm], [-1078 mm, 834 mm], [-1090 mm, 898 mm], [-938 mm, 898 mm]], corner: 20 mm) }
  glass_recess = cut(glass_plan, depth: 8 mm)
  stalk = tube(along: [[985 mm, -625 mm, 850 mm], [905 mm, -630 mm, 770 mm], [800 mm, -640 mm, 690 mm]], d: 24 mm, bend: 40 mm)
  left_side = mirror(housing + glass_recess + stalk, across: yz)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
a=open(P+'aero.part.txt').read()
if 'canard' not in a:
    a=a.replace('  frame base','''  // Two dive planes on each front corner.
  sketch canard_plan on xy(330 mm) { canard = polygon([[700 mm, -2215 mm], [900 mm, -2190 mm], [1010 mm, -1960 mm], [1000 mm, -1880 mm], [880 mm, -1900 mm]], corner: 12 mm) }
  low_canard = extrude(canard_plan, 9 mm)
  sketch upper_canard_plan on xy(440 mm) { upper_canard = polygon([[780 mm, -2150 mm], [930 mm, -2110 mm], [1000 mm, -1930 mm], [990 mm, -1870 mm], [900 mm, -1890 mm]], corner: 12 mm) }
  upper_canard = extrude(upper_canard_plan, 9 mm)
  // Splitter end fences and stay rods.
  sketch fence_plan on yz(866 mm) { fence = polygon([[-2300 mm, 96 mm], [-2010 mm, 96 mm], [-2010 mm, 235 mm], [-2130 mm, 235 mm]], corner: 12 mm) }
  fence = extrude(fence_plan, 10 mm)
  stay = tube(along: [[300 mm, -2365 mm, 112 mm], [300 mm, -2180 mm, 330 mm]], d: 12 mm)
  // Blade that divides the side intake, and a lower skirt blade.
  sketch skirt_plan on yz(955 mm) { skirt = polygon([[-960 mm, 110 mm], [930 mm, 110 mm], [930 mm, 205 mm], [700 mm, 165 mm], [-900 mm, 150 mm]], corner: 10 mm) }
  skirt = extrude(skirt_plan, 16 mm)
  left_details = mirror(low_canard + upper_canard + fence + stay + skirt, across: yz)
  frame base''',1).replace('PA12"','PA12"',1)
    open(P+'aero.part.txt','w').write(a)
open(P+'wiper.part.txt','w').write('''partdown 3
part "Wiper" {
  material "304 stainless"
  color "#26292d"
  made by stamp then coat
  or made by machine
  // One long arm that rests along the base of the windscreen.
  arm = tube(along: spline(['''+', '.join(f'[{x} mm, {y} mm, {z:.0f} mm]' for x,y,z in [(-20,-905,float(CT(-905))+16),(170,-850,float(CT(-850))+16),(360,-770,float(CT(-770))-4),(480,-690,float(CT(-690))-24)])+''']), d: 13 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
m=open(P+'main.asm.txt').read()
if 'lamp_cover' not in m:
    m=m.replace('  use taillight','''  use lamp_cover = part("lamp_cover.part")
  use lamp_light = part("lamp_light.part")
  use cabin_frame = part("cabin_frame.part")
  use vents = part("vents.part")
  use grille = part("grille.part")
  use mirrors = part("mirror.part")
  use wiper = part("wiper.part")
  use taillight''',1)
    m=m.replace('}\n',''.join(f'  joint {n}_joint = fixed(body.base, {n}.base, same_way: true)\n' for n in('lamp_cover','lamp_light','cabin_frame','vents','grille','mirrors','wiper'))+'}\n')
    open(P+'main.asm.txt','w').write(m)
json.dump({"title":"Detail the front end","reason":""},open(P+'change.json','w'))

t=open(P+'taillight.part.txt').read().replace('material "Polycarbonate"','material "LED polycarbonate"');open(P+'taillight.part.txt','w').write(t)

def cells(x0,x1,y0,y1,p=92,g=7):
    nx=int((x1-x0)//p);ny=int((y1-y0)//p);cx=(x0+x1)/2;cy=(y0+y1)/2
    return f'repeat(rect({p-g} mm, {p-g} mm, corner: 14 mm), at: grid(center: [{cx} mm, {cy} mm], count: [{nx}, {ny}], step: [{p} mm, {p} mm]))'
MAT={}
def W_(name,txt):open(P+name+'.part.txt','w').write(txt)
B_='  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])\n}\n'
cs2=[y for y in cs if y>700]
W_('solar_deck','partdown 3\npart "Solar roof" {\n  material "Glazed silicon solar glass" (density: 2330 kg/m3)\n  color "#123a7a"\n  made by "cell lamination"\n  or made by "thin-film coating"\n  // Solar cells that follow the curve of the rear canopy.\n  skin_form = sew('+SEW([cabs(y,11) for y in cs2])+')\n  sketch cell_plan on xy { cells = '+cells(-435,435,900,1650,145,8)+' }\n  cells = cut(cell_plan, outside: true)\n  hollow = cut(sew: '+SEW([cabs(y,5) for y in cs2])+')\n  sketch low_plan on xy(840 mm) { all = rect(3000 mm, 4000 mm) }\n  upper_only = cut(low_plan, depth: 300 mm)\n'+B_)
yb=[y for y in ys if -1950<y<-900]
W_('solar_bonnet','partdown 3\npart "Solar bonnet" {\n  material "Glazed silicon solar glass" (density: 2330 kg/m3)\n  color "#123a7a"\n  made by "cell lamination"\n  or made by "thin-film coating"\n  // A strip of solar cells along the raised centre of the bonnet.\n  skin_form = sew('+SEW([body(y,-4) for y in yb])+')\n  sketch cell_plan on xy(1000 mm) { cells = '+cells(-120,120,-1420,-1010,118,8)+' + '+cells(-60,60,-1820,-1420,118,8)+' }\n  cells = cut(cell_plan, outside: true)\n  hollow = cut(sew: '+SEW([body(y,2) for y in yb])+')\n  sketch low_plan on xy(600 mm) { all = rect(3000 mm, 6000 mm) }\n  upper_only = cut(low_plan, depth: 550 mm)\n'+B_)
W_('fan_tray','partdown 3\npart "Lift fan tray" {\n  material "Carbon fiber" (density: 1600 kg/m3)\n  color "#1d2023"\n  made by layup then coat\n  or made by print(process: "SLS"), material "PA12"\n  param duct = 540 mm in 500..560 mm "Fan duct diameter"\n'
'''  // A flat tray with two ducts. It slides out of the sill for flight.
  sketch tray_plan on xy(-46 mm) { tray = rect(590 mm, 1840 mm, corner: 40 mm) - circle(d: duct, center: [0, -470 mm]) - circle(d: duct, center: [0, 470 mm]) - polygon([[-215 mm, -120 mm], [215 mm, -120 mm], [120 mm, 0], [215 mm, 120 mm], [-215 mm, 120 mm], [-120 mm, 0]], corner: 20 mm) }
  tray = extrude(tray_plan, 92 mm)
  // Rounded lips that lead air into each duct.
  lips = fillet(edges(tray.top, tray.sides, circular), 14 mm)
  // Vanes and motor pods in each duct.
  sketch vane_plan on xy(-40 mm) { vanes = spin(rect(duct / 2, 9 mm, center: [duct / 4, 0]), count: 5) + circle(d: 120 mm)
    pair = move(vanes, by: [0, -470 mm]) + move(vanes, by: [0, 470 mm]) }
  vanes = extrude(vane_plan, 26 mm)
  // The sill cover that closes the bay when the tray is home.
  sketch cover_plan on yz(295 mm) { cover = rect(1880 mm, 122 mm, corner: 10 mm) - slot(from: [-820 mm, 18 mm], to: [820 mm, 18 mm], width: 16 mm) }
  cover = extrude(cover_plan, 26 mm)
  frame slide = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 0, 1])
  frame hub_front = place(origin: [0, -470 mm, -12 mm], z: [0, 0, 1])
  frame hub_rear = place(origin: [0, 470 mm, -12 mm], z: [0, 0, 1])
}
''')
W_('sill_light','''partdown 3
part "Sill light" {
  material "LED polycarbonate" (density: 1200 kg/m3)
  color "#37d6ff"
  made by injection_mold
  or made by print(process: "SLA"), material "Resin" (density: 1150 kg/m3)
  // The light line in the sill cover.
  sketch line_plan on yz(300 mm) { line = slot(from: [-820 mm, 18 mm], to: [820 mm, 18 mm], width: 14 mm) }
  line = extrude(line_plan, 19 mm)
  frame slide = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 0, 1])
}
''')
W_('rotor','''partdown 3
part "Lift rotor" {
  material "Carbon fiber" (density: 1600 kg/m3)
  color "#c9d2da"
  made by layup then coat
  or made by injection_mold, material "PA12"
  param blades: count = 9 in 5..13 "Number of blades"
  // Hub with a domed spinner.
  sketch hub_plan on xy { hub = circle(d: 112 mm) }
  hub = extrude(hub_plan, 34 mm)
  dome = fillet(edges(hub.top), 22 mm)
  // One twisted blade, repeated round the hub.
  sketch root on yz(45 mm) { foil = turn(ellipse(74 mm, 9 mm), 32 deg) }
  sketch middle on yz(150 mm) { foil = turn(ellipse(66 mm, 7 mm), 20 deg) }
  sketch tip on yz(262 mm) { foil = turn(ellipse(48 mm, 5 mm), 11 deg) }
  first_blade = loft([root, middle, tip])
  raised = move(first_blade, by: [0, 0, 0])
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1])
}
'''.replace('  raised = move(first_blade, by: [0, 0, 0])\n','  more_blades = spin(first_blade, count: blades, about: z)\n'))
W_('thrusters','''partdown 3
part "Rear thrusters" {
  material "Polished titanium" (density: 4430 kg/m3)
  color "#8d949c"
  made by print(process: "SLM") then grind
  or made by spin then machine
  // The nozzle skin, a tapered ring.
  sketch skin_plan on xy(540 mm) { skin = polygon([[414 mm, 2000 mm], [438 mm, 2010 mm], [446 mm, 2290 mm], [424 mm, 2405 mm], [416 mm, 2405 mm], [436 mm, 2288 mm], [424 mm, 2030 mm]]) }
  nozzle = revolve(skin_plan, axis: y, at: 330 mm)
  // The centre cone.
  sketch cone_plan on xy(540 mm) { cone = polygon([[330 mm, 2040 mm], [372 mm, 2040 mm], [368 mm, 2200 mm], [330 mm, 2370 mm]]) }
  cone = revolve(cone_plan, axis: y, at: 330 mm)
  // Turbine vanes between the cone and the skin.
  sketch vane_plan on xz(-2250 mm) { vanes = move(spin(polygon([[34 mm, -3 mm], [106 mm, -9 mm], [106 mm, -3 mm], [34 mm, 3 mm]]), count: 16), by: [330 mm, 540 mm]) }
  vanes = extrude(vane_plan, 50 mm)
  // Notches that split the lip into petals.
  sketch petal_plan on xz(-2350 mm) { notches = move(spin(rect(30 mm, 4 mm, center: [92 mm, 0]), count: 18), by: [330 mm, 540 mm]) }
  petals = cut(petal_plan, depth: 80 mm)
  left_thruster = mirror(nozzle + cone + vanes + petals, across: yz)
'''+B_)
W_('thruster_glow','''partdown 3
part "Thruster glow" {
  material "LED polycarbonate" (density: 1200 kg/m3)
  color "#46b8ff"
  made by injection_mold
  or made by print(process: "SLA"), material "Resin" (density: 1150 kg/m3)
  // A bright ring deep inside each thruster.
  sketch ring_plan on xz(-2150 mm) { rings = circle(d: 196 mm, center: [330 mm, 540 mm]) - circle(d: 92 mm, center: [330 mm, 540 mm]) + (circle(d: 196 mm, center: [-330 mm, 540 mm]) - circle(d: 92 mm, center: [-330 mm, 540 mm])) }
  rings = extrude(ring_plan, 10 mm)
'''+B_)
W_('rear_trim','''partdown 3
part "Rear panel" {
  material "Carbon fiber" (density: 1600 kg/m3)
  color "#1d2023"
  made by layup then coat
  or made by print(process: "SLS"), material "PA12"
  // A dark honeycomb panel between the lights and the diffuser.
  sketch panel_plan on xz(-2128 mm) { panel_area = rect(1290 mm, 140 mm, center: [0, 545 mm], corner: 24 mm) - circle(d: 232 mm, center: [330 mm, 540 mm]) - circle(d: 232 mm, center: [-330 mm, 540 mm])
    cells = repeat(ngon(6, across: 20 mm), at: spread(rect(1250 mm, 116 mm, center: [0, 545 mm]), step: 25 mm, margin: 12 mm, stagger: true))
    panel = panel_area - cells }
  panel = extrude(panel_plan, 10 mm)
  // Mount for the badge.
  sketch mount_plan on xz(-2140 mm) { mount = rect(330 mm, 92 mm, center: [0, 545 mm], corner: 12 mm) }
  mount = extrude(mount_plan, 22 mm)
'''+B_)
W_('badge','''partdown 3
part "2040 badge" {
  material "Chrome plated ABS" (density: 1050 kg/m3)
  color "#e8edf2"
  made by injection_mold then coat
  or made by machine
  frame face_in = place(origin: [0, 2138 mm, 545 mm], z: [0, 1, 0], x: [-1, 0, 0])
  sketch letters on face_in { word = text("2040", height: 52 mm, font: bold, at: [0, -26 mm], align: center) }
  raised = extrude(letters, 9 mm)
'''+B_).__class__
W_('handles','''partdown 3
part "Door handles" {
  material "Polished aluminum" (density: 2700 kg/m3)
  color "#c9ced4"
  made by machine then grind
  or made by cast
  // A slim flush blade with a finger scoop, set into the door.
  sketch blade_plan on yz(866 mm) { blade = slot(from: [156 mm, 576 mm], to: [314 mm, 589 mm], width: 17 mm) }
  blade = extrude(blade_plan, HX mm)
  soft = fillet(edges(blade.end), 3 mm)
  sketch key_plan on blade.end { key = circle(d: 7 mm, center: [298 mm, 588 mm]) }
  key = cut(key_plan, depth: 3 mm)
  left_handle = mirror(blade + soft + key, across: yz)
'''.replace('HX',str(round(float(np.interp(582,[q[2] for q in body(235,0,False)[4:9]],[q[0] for q in body(235,0,False)[4:9]]))-866+3,1)))+B_)
W_('battery','''partdown 3
part "Battery and drive pack" {
  material "Anodized 6061-T6 aluminum" (density: 2700 kg/m3)
  color "#5a636d"
  made by machine then coat
  or made by cast
  // The flat pack under the floor, with cooling channels and a charging pad.
  sketch pack_plan on xy(70 mm) { pack = rect(1180 mm, 1840 mm, corner: 30 mm) }
  pack = extrude(pack_plan, 27 mm)
  sketch channel_plan on pack.bottom { channels = repeat(slot(from: [-520 mm, 0], to: [520 mm, 0], width: 16 mm), at: row(from: [0, 420 mm], to: [0, 860 mm], count: 9)) + repeat(slot(from: [-520 mm, 0], to: [520 mm, 0], width: 16 mm), at: row(from: [0, -860 mm], to: [0, -420 mm], count: 9)) + circle(d: 560 mm) - circle(d: 520 mm) + circle(d: 440 mm) - circle(d: 400 mm) }
  channels = cut(channel_plan, depth: 9 mm)
'''+B_)
# ---- cabin
W_('cabin_trim','''partdown 3
part "Dashboard and console" {
  material "Leather" (density: 900 kg/m3)
  color "#26282c"
  made by thermoform then sew
  or made by layup, material "Carbon fiber" (density: 1600 kg/m3)
  // One sweeping dashboard.
  sketch dash_plan on yz { dash = polygon([[-810 mm, 560 mm], [-810 mm, 742 mm], [-560 mm, 786 mm], [-440 mm, 768 mm], [-396 mm, 706 mm], [-440 mm, 650 mm], [-540 mm, 590 mm]], corner: 24 mm) }
  dash = extrude(dash_plan, 1070 mm, both: true)
  // The slot that the wide display sits in.
  sketch display_slot on xy(1000 mm) { slot_shape = stroke([-515 mm, -424 mm], arc([515 mm, -424 mm], through: [0, -474 mm]), width: 22 mm) }
  slot_cut = cut(display_slot, depth: 292 mm)
  // Air outlets below the display.
  sketch outlet_plan on yz { fins = polygon([[-452 mm, 632 mm], [-380 mm, 662 mm], [-380 mm, 684 mm], [-460 mm, 654 mm]]) }
  outlets = cut(outlet_plan, both: true, depth: 900 mm)
  // The centre console, rising into the dashboard.
  sketch console_plan on yz { console = polygon([[-520 mm, 296 mm], [-520 mm, 640 mm], [-400 mm, 640 mm], [-130 mm, 505 mm], [180 mm, 478 mm], [470 mm, 500 mm], [560 mm, 480 mm], [600 mm, 296 mm]], corner: 22 mm) }
  console = extrude(console_plan, 196 mm, both: true)
  console_edges = fillet(edges(console.start + console.end, console.sides), 9 mm)
  // Storage tray and phone pad in the console.
  sketch tray_plan on xy(700 mm) { tray = rect(120 mm, 190 mm, center: [0, 270 mm], corner: 20 mm) + circle(d: 82 mm, center: [0, 110 mm]) }
  console_tray = cut(tray_plan, depth: 246 mm)
'''+B_)
W_('door_cards','''partdown 3
part "Door cards" {
  material "Leather" (density: 900 kg/m3)
  color "#b5521f"
  made by thermoform then sew
  or made by print(process: "SLS"), material "PA12"
  // Trim on the inside of each door, with an armrest, a pull and a speaker grille.
  sketch card_plan on yz(628 mm) { card = polygon([[-330 mm, 330 mm], [560 mm, 330 mm], [560 mm, 640 mm], [-330 mm, 690 mm]], corner: 40 mm) - polygon([[-40 mm, 560 mm], [250 mm, 548 mm], [250 mm, 588 mm], [-40 mm, 602 mm]], corner: 14 mm) }
  card = extrude(card_plan, 46 mm)
  sketch rest_plan on yz(566 mm) { rest = polygon([[-120 mm, 500 mm], [470 mm, 484 mm], [470 mm, 528 mm], [-90 mm, 545 mm]], corner: 16 mm) }
  armrest = extrude(rest_plan, 70 mm)
  sketch speaker_plan on yz(650 mm) { speaker = repeat(circle(d: 6 mm), at: spread(circle(d: 150 mm, center: [-200 mm, 430 mm]), step: 11 mm, margin: 5 mm, stagger: true)) }
  speaker = cut(speaker_plan, depth: 40 mm)
  left_card = mirror(card + armrest + speaker, across: yz)
'''+B_)
W_('seat_shell','''partdown 3
part "Seat shell" {
  material "Carbon fiber" (density: 1600 kg/m3)
  color "#1d2023"
  made by layup then coat
  or made by print(process: "SLS"), material "PA12"
  // A bucket with high sides, cut out for the person.
  sketch side_plan on yz { side = polygon([[-205 mm, 310 mm], [-215 mm, 500 mm], [170 mm, 540 mm], [320 mm, 640 mm], [410 mm, 880 mm], [520 mm, 1052 mm], [640 mm, 1040 mm], [650 mm, 900 mm], [470 mm, 310 mm]], corner: 34 mm) }
  bucket = extrude(side_plan, 460 mm, both: true)
  sketch person_plan on yz { person = polygon([[-300 mm, 440 mm], [290 mm, 420 mm], [540 mm, 970 mm], [560 mm, 1200 mm], [-300 mm, 1200 mm]]) }
  person = cut(person_plan, both: true, depth: 350 mm)
  // The shoulders narrow toward the headrest.
  sketch taper_plan on xz(-300 mm) { right_taper = polygon([[232 mm, 860 mm], [240 mm, 1100 mm], [120 mm, 1100 mm], [150 mm, 1000 mm]]) 
    tapers = right_taper + mirror(right_taper, across: y) }
  taper = cut(taper_plan, depth: 500 mm)
  // Openings for the shoulder belts.
  sketch belt_plan on xz(-300 mm) { openings = slot(from: [55 mm, 905 mm], to: [105 mm, 905 mm], width: 26 mm) + slot(from: [-105 mm, 905 mm], to: [-55 mm, 905 mm], width: 26 mm) }
  belt_openings = cut(belt_plan, depth: 500 mm)
'''+B_)
W_('seat_pads','''partdown 3
part "Seat pads" {
  material "Leather" (density: 900 kg/m3)
  color "#c8602a"
  made by sew
  or made by cast, material "Polyurethane foam" (density: 80 kg/m3)
  // Cushion, backrest and headrest.
  sketch pad_plan on yz { pads = polygon([[-200 mm, 442 mm], [286 mm, 424 mm], [292 mm, 470 mm], [-150 mm, 494 mm], [-205 mm, 480 mm]], corner: 16 mm) + polygon([[300 mm, 440 mm], [508 mm, 898 mm], [458 mm, 918 mm], [250 mm, 474 mm]], corner: 16 mm) + polygon([[516 mm, 922 mm], [548 mm, 1000 mm], [540 mm, 1042 mm], [478 mm, 1030 mm], [462 mm, 940 mm]], corner: 14 mm) }
  pads = extrude(pad_plan, 326 mm, both: true)
  // Quilted channels across the leather.
  sketch quilt_plan on yz { quilts = repeat(circle(d: 9 mm), at: plot(t, from: 0, to: 1, count: 8, at: [-120 mm + 340 mm * t, 493 mm - 18 mm * t])) + repeat(circle(d: 9 mm), at: plot(t, from: 0, to: 1, count: 8, at: [282 mm + 160 mm * t, 545 mm + 342 mm * t])) }
  quilts = cut(quilt_plan, both: true, depth: 220 mm)
'''+B_)
W_('belts','''partdown 3
part "Harness" {
  material "Nylon webbing" (density: 1140 kg/m3)
  color "#c6ff3d"
  made by sew
  or made by cut
  // Two shoulder belts and a lap belt with a round buckle.
  sketch belt_side on yz { belt = polygon([[505 mm, 908 mm], [452 mm, 920 mm], [252 mm, 482 mm], [200 mm, 494 mm], [196 mm, 486 mm], [256 mm, 474 mm], [458 mm, 911 mm], [505 mm, 900 mm]]) }
  right_belt = extrude(belt_side, 44 mm, from: 58 mm)
  left_belt = mirror(right_belt, across: yz)
  sketch lap_side on yz { lap = polygon([[176 mm, 484 mm], [226 mm, 482 mm], [226 mm, 492 mm], [176 mm, 496 mm]]) }
  lap_belt = extrude(lap_side, 326 mm, both: true)
  sketch buckle_plan on xy(486 mm) { buckle = circle(d: 62 mm, center: [0, 200 mm]) }
  buckle = extrude(buckle_plan, 20 mm)
'''+B_)
W_('yoke','''partdown 3
part "Steering yoke" {
  material "Leather" (density: 900 kg/m3)
  color "#e9e4da"
  made by layup then sew
  or made by print(process: "SLS"), material "PA12"
  frame wheel = place(origin: [340 mm, -300 mm, 716 mm], z: [0, 0.94, 0.34], x: [-1, 0, 0])
  // Squared-off wheel with two grips.
  sketch rim_plan on wheel { rim = stroke([[-150 mm, 84 mm], [-172 mm, 10 mm], [-150 mm, -74 mm], [-90 mm, -100 mm], [90 mm, -100 mm], [150 mm, -74 mm], [172 mm, 10 mm], [150 mm, 84 mm]], width: 30 mm) }
  rim = extrude(rim_plan, 28 mm)
  rim_soft = fillet(edges(rim.start + rim.end, rim.sides), 7 mm)
  // The hub, its spokes and the shift paddles.
  sketch hub_plan on wheel { hub = rect(134 mm, 84 mm, corner: 18 mm) + rect(330 mm, 26 mm, center: [0, 2 mm]) + rect(26 mm, 100 mm, center: [0, -52 mm]) }
  hub = extrude(hub_plan, 18 mm)
  sketch paddle_plan on wheel { paddles = polygon([[72 mm, 22 mm], [148 mm, 62 mm], [140 mm, -20 mm], [72 mm, -12 mm]], corner: 8 mm) + polygon([[-72 mm, 22 mm], [-148 mm, 62 mm], [-140 mm, -20 mm], [-72 mm, -12 mm]], corner: 8 mm) }
  paddles = extrude(paddle_plan, 9 mm, down: true)
  // Steering column.
  sketch column_plan on wheel { column = circle(d: 56 mm) }
  column = extrude(column_plan, 200 mm, down: true)
'''+B_)
W_('controls','''partdown 3
part "Switches and pedals" {
  material "Polished aluminum" (density: 2700 kg/m3)
  color "#c9ced4"
  made by machine then grind
  or made by cast
  // Flight selector, rocker keys and trim rings on the console.
  sketch knob_plan on xy(486 mm) { knob = circle(d: 58 mm, center: [0, 110 mm]) }
  knob = extrude(knob_plan, 40 mm)
  knob_soft = fillet(edges(knob.top), 6 mm)
  sketch key_plan on xy(470 mm) { keys = repeat(rect(22 mm, 34 mm, corner: 5 mm), at: row(from: [-60 mm, 20 mm], to: [60 mm, 20 mm], count: 5)) }
  keys = extrude(key_plan, 34 mm)
  // Two drilled pedals in the driver's footwell.
  sketch pedal_plan on xz(700 mm) { pedal = rect(78 mm, 120 mm, center: [280 mm, 400 mm], corner: 12 mm) + rect(56 mm, 150 mm, center: [392 mm, 400 mm], corner: 12 mm) - repeat(circle(d: 12 mm), at: grid(center: [280 mm, 400 mm], count: [3, 4], step: [22 mm, 26 mm])) - repeat(circle(d: 12 mm), at: grid(center: [392 mm, 400 mm], count: [2, 5], step: [22 mm, 26 mm])) }
  pedals = extrude(pedal_plan, 10 mm, down: true)
  // Inner door pulls.
  right_pull = tube(along: [[632 mm, -20 mm, 576 mm], [604 mm, -10 mm, 578 mm], [604 mm, 220 mm, 566 mm], [632 mm, 230 mm, 564 mm]], d: 14 mm, bend: 12 mm)
  left_pull = mirror(right_pull, across: yz)
'''+B_)
W_('displays','''partdown 3
part "Displays and cabin light" {
  material "LED polycarbonate" (density: 1200 kg/m3)
  color "#0f5f86"
  made by "OLED printing"
  or made by injection_mold
  // One curved display across the dashboard.
  sketch wide_plan on xy(712 mm) { wide = stroke([-505 mm, -424 mm], arc([505 mm, -424 mm], through: [0, -474 mm]), width: 11 mm) }
  wide = extrude(wide_plan, 100 mm)
  // Console touch panel, laid on the slope.
  sketch touch_plan on yz { touch = polygon([[-372 mm, 629 mm], [-150 mm, 518 mm], [-145 mm, 526 mm], [-368 mm, 638 mm]]) }
  touch = extrude(touch_plan, 164 mm, both: true)
  // Yoke screen.
  frame wheel = place(origin: [340 mm, -300 mm, 716 mm], z: [0, 0.94, 0.34], x: [-1, 0, 0])
  sketch yoke_plan on wheel { yoke_screen = rect(112 mm, 60 mm, corner: 10 mm) }
  yoke_screen = extrude(yoke_plan, 4 mm, from: 17 mm)
'''+B_)
W_('graphics','''partdown 3
part "Display graphics" {
  material "LED polycarbonate" (density: 1200 kg/m3)
  color "#c8f6ff"
  made by "OLED printing"
  or made by engrave
  // What the driver reads: speed, height, charge and the route.
  frame driver = place(origin: [340 mm, -442 mm, 762 mm], z: [0, 1, 0], x: [-1, 0, 0])
  sketch speed_plan on driver { speed = text("186", height: 34 mm, font: bold, at: [0, -14 mm], align: center) + text("KM/H", height: 8 mm, font: bold, at: [0, -32 mm], align: center) + text("FLIGHT", height: 9 mm, font: bold, at: [96 mm, 16 mm], align: center) + text("120 M", height: 14 mm, font: bold, at: [96 mm, -8 mm], align: center) + rect(70 mm, 5 mm, center: [96 mm, -24 mm]) + repeat(rect(9 mm, 26 mm), at: row(from: [-130 mm, 0], to: [-70 mm, 0], count: 5)) }
  speed = extrude(speed_plan, 4 mm)
  frame middle = place(origin: [0, -464 mm, 762 mm], z: [0, 1, 0], x: [-1, 0, 0])
  sketch route_plan on middle { route = stroke([[-130 mm, -30 mm], [-70 mm, -6 mm], [-20 mm, -16 mm], [40 mm, 14 mm], [120 mm, 26 mm]], width: 5 mm) + circle(d: 16 mm, center: [120 mm, 26 mm]) + circle(d: 12 mm, center: [-130 mm, -30 mm]) + text("SKY LANE 4", height: 11 mm, font: bold, at: [-60 mm, 20 mm], align: center) }
  route = extrude(route_plan, 4 mm)
  // Light lines along the doors.
  right_line = tube(along: [[630 mm, -300 mm, 668 mm], [626 mm, 100 mm, 655 mm], [626 mm, 520 mm, 622 mm]], d: 10 mm, bend: 60 mm)
  left_line = mirror(right_line, across: yz)
'''+B_)
W_('roll_bar','''partdown 3
part "Roll bar" {
  material "Polished titanium" (density: 4430 kg/m3)
  color "#8d949c"
  made by bend then weld
  or made by print(process: "SLM")
  // A hoop behind the seats, with a harness bar.
  hoop = tube(along: [[-560 mm, 800 mm, 290 mm], [-520 mm, 800 mm, 850 mm], [-400 mm, 790 mm, 1040 mm], [400 mm, 790 mm, 1040 mm], [520 mm, 800 mm, 850 mm], [560 mm, 800 mm, 290 mm]], d: 44 mm, wall: 4 mm, bend: 90 mm)
  bar = tube(along: [[-535 mm, 798 mm, 800 mm], [535 mm, 798 mm, 800 mm]], d: 34 mm)
'''+B_)
# assembly
m=open(P+'main.asm.txt').read()
new=['solar_deck','solar_bonnet','thrusters','thruster_glow','rear_trim','badge','handles','battery','cabin_trim','door_cards','yoke','controls','displays','graphics','roll_bar']
if 'roll_bar' not in m:
    m=m.replace('  use taillight',''.join(f'  use {n} = part("{n}.part")\n' for n in new)+'''  use shells = part("seat_shell.part", copies: 2)
  use pads = part("seat_pads.part", copies: 2)
  use belts = part("belts.part", copies: 2)
  use tray_right = part("fan_tray.part")
  use tray_left = part("fan_tray.part")
  use sill_right = part("sill_light.part")
  use sill_left = part("sill_light.part")
  use rotor_a = part("rotor.part")
  use rotor_b = part("rotor.part")
  use rotor_c = part("rotor.part")
  use rotor_d = part("rotor.part")
'''+'  use taillight',1)
    J=''.join(f'  joint {n}_joint = fixed(body.base, {n}.base, same_way: true)\n' for n in new)
    J+='''  frame seat_right = place(origin: [340 mm, 40 mm, 0], z: [0, 0, 1])
  frame seat_left = place(origin: [-340 mm, 40 mm, 0], z: [0, 0, 1])
'''
    for n in('shells','pads','belts'):
        for i,sd in enumerate(('right','left')):J+=f'  joint {n}_{sd} = fixed(seat_{sd}, {n}[{i}].base, same_way: true)\n'
    J+='''  // Press-to-fly: both trays slide out of the sills together, and the rotors turn.
  joint fly = prismatic(body.right_bay_end, tray_right.slide, limit: 0..600 mm, at: 0 mm, same_way: true)
  joint fly_left = prismatic(body.left_bay_end, tray_left.slide, follows: fly, ratio: 1, at: 0 mm, same_way: true)
  joint sill_right_joint = fixed(tray_right.slide, sill_right.slide, same_way: true)
  joint sill_left_joint = fixed(tray_left.slide, sill_left.slide, same_way: true)
  joint spin = revolute(tray_right.hub_front, rotor_a.seat, same_way: true)
  joint spin_b = revolute(tray_right.hub_rear, rotor_b.seat, follows: spin, ratio: -1, same_way: true)
  joint spin_c = revolute(tray_left.hub_front, rotor_c.seat, follows: spin, ratio: 1, same_way: true)
  joint spin_d = revolute(tray_left.hub_rear, rotor_d.seat, follows: spin, ratio: -1, same_way: true)
  pose road = [fly: 0 mm]
  pose flight = [fly: 600 mm]
'''
    m=m.rstrip()[:-1]+J+'}\n'
    open(P+'main.asm.txt','w').write(m)
a=open(P+'aero.part.txt').read()
i=a.find('  sketch skirt_plan')
if i>0:
    k=a.index('  left_details',i);a=a[:i]+a[k:];a=a.replace('stay + skirt','stay').replace(', and a lower skirt blade','')
    a=a.replace('  // Blade that divides the side intake.\n','')
    open(P+'aero.part.txt','w').write(a)
json.dump({"title":"Build the 2040 cabin and flight","reason":""},open(P+'change.json','w'))
