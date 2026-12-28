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
    door = stroke([[-760 mm, 780 mm], [-790 mm, 440 mm], [-715 mm, 215 mm], [280 mm, 215 mm], [395 mm, 420 mm], [470 mm, 780 mm]], width: gap)
    handle = slot(from: [150 mm, 575 mm], to: [320 mm, 590 mm], width: 26 mm) }
  right_side = cut(side_plan, depth: 230 mm)
  left_side = mirror(right_side, across: yz)
  // The recess that the tail light sits in.
  sketch tail_plan on xz(-2115 mm) { recess = rect(1560 mm, 74 mm, center: [0, 700 mm], corner: 30 mm) + rect(1300 mm, 150 mm, center: [0, 545 mm], corner: 30 mm) }
  tail_recess = cut(tail_plan, depth: 300 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
open(P+'canopy.part.txt','w').write('''partdown 3
part "Glass canopy" {
  material "Tinted polycarbonate" (density: 1200 kg/m3)
  color "#1b2a38"
  made by thermoform then coat
  or made by mold
  // One wraparound screen, from the cowl to the engine deck.
  canopy = sew('''+SEW([cabs(y) for y in cs])+''')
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
    roof = polygon([[-150 mm, 330 mm], [150 mm, 330 mm], [105 mm, 1720 mm], [-105 mm, 1720 mm]], corner: 20 mm) + rect(980 mm, 40 mm, center: [0, 330 mm]) + rect(760 mm, 18 mm, center: [0, 620 mm]) + rect(700 mm, 18 mm, center: [0, 760 mm]) + rect(640 mm, 18 mm, center: [0, 900 mm]) + rect(580 mm, 18 mm, center: [0, 1040 mm]) + rect(500 mm, 18 mm, center: [0, 1180 mm])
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
