import numpy as np
from scipy.interpolate import PchipInterpolator as I, CubicSpline as CS
P='/mnt/user-data/outputs/artifacts/e43537c6-8cc8-42d6-8c48-908def7133ab/project/'
Y=[-2320,-2230,-2050,-1800,-1420,-1000,-500,0,500,1000,1380,1750,2050,2220,2300]
W=I(Y,[560,760,890,955,985,945,905,900,925,985,1012,1000,965,915,870])
B=I(Y,[300,215,165,135,125,120,120,120,120,122,135,190,280,360,420])
S=I(Y,[455,545,640,735,800,765,715,700,730,820,875,880,860,835,800])
T=I(Y,[480,560,628,680,712,745,790,812,818,822,835,838,832,815,790])
def fmt(sec): return '['+', '.join('['+', '.join(f'{v:.1f} mm' if abs(v)>.05 else '0' for v in p)+']' for p in sec)+']'
def body(y):
    w,b,s,t=W(y),B(y),S(y),T(y);h=s-b
    r=[(0,b),(.45*w,b),(.80*w,b+2),(.93*w,b+.07*h),(.975*w,b+.24*h),(.955*w,b+.42*h),(.965*w,b+.60*h),(1.0*w,b+.77*h),(.985*w,b+.90*h),(.90*w,s),(.78*w,s-.10*(s-t)-6),(.60*w,t+.18*(s-t)),(.36*w,t+3),(.16*w,t+9)]
    return [(x,y,z) for x,z in r]+[(0,y,t+11)]+[(-x,y,z) for x,z in r[:0:-1]]+[(0,y,b)]
ys=np.unique(np.concatenate([np.linspace(-2320,-2050,7),np.linspace(-2050,2050,24),np.linspace(2050,2300,6)]))
cy=[-960,-820,-620,-380,-100,200,520,860,1200,1500,1700]
CW=I(cy,[300,560,668,715,735,738,725,680,600,480,330]);CT=I(cy,[770,835,935,1040,1118,1150,1140,1088,1008,925,868])
def cab(y):
    w,t=CW(y),CT(y);b=700;h=t-b
    r=[(0,b),(.6*w,b),(w,b),(1.0*w,b+.30*h),(.955*w,b+.52*h),(.87*w,b+.72*h),(.74*w,b+.88*h),(.54*w,b+.965*h),(.28*w,b+.995*h)]
    return [(x,y,z) for x,z in r]+[(0,y,t)]+[(-x,y,z) for x,z in r[:0:-1]]+[(0,y,b)]
cs=np.linspace(-960,1700,22)
open(P+'body.part.txt','w').write('''partdown 3
part "Body shell" {
  material "Carbon fiber" (density: 1600 kg/m3)
  color "#c8200f"
  made by layup
  or made by "clay milling" as "Clay model"
  param arch_front = 392 mm in 380..410 mm "Front wheel arch radius"
  param arch_rear = 402 mm in 390..420 mm "Rear wheel arch radius"
  // The flowing shell, from cross sections along the length.
  shell_form = sew([[
    '''+',\n    '.join(fmt(body(y)) for y in ys)+'''
  ]])
  // rough: a solid styling model, not a hollow shell with a cabin inside.
  // Wheel arches, open at the sides.
  sketch arch_plan on yz { arches = circle(r: arch_front, center: [-1420 mm, 345 mm]) + circle(r: arch_rear, center: [1380 mm, 355 mm]) }
  right_arches = cut(arch_plan, depth: 400 mm, from: -1050 mm)
  left_arches = mirror(right_arches, across: yz)
  // Air intakes in the nose.
  sketch nose_plan on xz(2400 mm) { intakes = polygon([[330 mm, 250 mm], [690 mm, 265 mm], [650 mm, 440 mm], [400 mm, 400 mm]], corner: 25 mm) + polygon([[-330 mm, 250 mm], [-690 mm, 265 mm], [-650 mm, 440 mm], [-400 mm, 400 mm]], corner: 25 mm) + polygon([[-250 mm, 250 mm], [250 mm, 250 mm], [200 mm, 360 mm], [-200 mm, 360 mm]], corner: 25 mm) }
  nose_intakes = cut(nose_plan, depth: 420 mm)
  // Side intakes that feed the engine, ahead of the rear wheels.
  sketch scoop_plan on yz(1100 mm) { scoop = polygon([[430 mm, 400 mm], [900 mm, 300 mm], [930 mm, 640 mm], [780 mm, 690 mm]], corner: 30 mm) }
  right_scoop = cut(scoop_plan, depth: 330 mm)
  left_scoop = mirror(right_scoop, across: yz)
  // Door shut lines.
  sketch door_plan on yz(1100 mm) { door = stroke([[-780 mm, 760 mm], [-800 mm, 420 mm], [-720 mm, 210 mm], [280 mm, 210 mm], [400 mm, 420 mm], [470 mm, 760 mm]], width: 9 mm) }
  right_door = cut(door_plan, depth: 240 mm)
  left_door = mirror(right_door, across: yz)
  // Vents over the front wheels and slats on the engine deck.
  sketch vent_plan on xy(1000 mm) { vents = repeat(rect(250 mm, 26 mm, corner: 8 mm), at: [[640 mm, -1340 mm], [640 mm, -1280 mm], [640 mm, -1220 mm], [-640 mm, -1340 mm], [-640 mm, -1280 mm], [-640 mm, -1220 mm]]) }
  vents = cut(vent_plan, depth: 330 mm)
  // The recess that the tail light sits in.
  sketch tail_plan on xz(-2115 mm) { recess = rect(1560 mm, 74 mm, center: [0, 700 mm], corner: 30 mm) + rect(1300 mm, 150 mm, center: [0, 545 mm], corner: 30 mm) }
  tail_recess = cut(tail_plan, depth: 300 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
open(P+'canopy.part.txt','w').write('''partdown 3
part "Glass canopy" {
  material "Polycarbonate" (density: 1200 kg/m3)
  color "#10161d"
  made by thermoform
  or made by mold
  // One wraparound screen, from the cowl to the engine deck.
  canopy = sew([[
    '''+',\n    '.join(fmt(cab(y)) for y in cs)+'''
  ]])
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
def wheel(name,r,w,rim):
    return f'''partdown 3
part "{name} wheel" {{
  material "Rubber" (density: 1150 kg/m3)
  color "#17181a"
  made by mold
  or made by print, material "TPU"
  param radius = {r} mm in {r-15}..{r+15} mm "Tyre radius"
  param width = {w} mm in {w-30}..{w+30} mm "Tyre width"
  let hw = width / 2
  // Tyre section with rounded shoulders.
  sketch section on xy {{ tyre = polygon([[-hw + 12 mm, {rim} mm], [-hw, {rim+30} mm], [-hw + 4 mm, radius - 24 mm], [-hw + 26 mm, radius - 3 mm], [hw - 26 mm, radius - 3 mm], [hw - 4 mm, radius - 24 mm], [hw, {rim+30} mm], [hw - 12 mm, {rim} mm]], corner: [4 mm, 12 mm, 14 mm, 16 mm, 16 mm, 14 mm, 12 mm, 4 mm]) }}
  tyre = revolve(section, axis: x)
  // Rain grooves round the tread.
  sketch groove_section on xy {{ grooves = repeat(rect(11 mm, 16 mm), at: [[-hw * 0.5, radius - 4 mm], [-hw * 0.17, radius - 4 mm], [hw * 0.17, radius - 4 mm], [hw * 0.5, radius - 4 mm]]) }}
  rain_grooves = cut(groove_section, axis: x)
  frame hub = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 0, 1])
}}
'''
def rimp(name,rim,w):
    hw=w/2
    return f'''partdown 3
part "{name} rim" {{
  material "6061-T6"
  color "#b9bec6"
  made by forge then machine
  or made by cast
  // Barrel and outer lip. The outside face looks along +X.
  sketch barrel_section on xy {{ barrel = polygon([[{-hw+16} mm, {rim-14} mm], [{-hw+16} mm, {rim+4} mm], [{hw-10} mm, {rim+4} mm], [{hw-6} mm, {rim+10} mm], [{hw+2} mm, {rim+10} mm], [{hw+2} mm, {rim-12} mm], [{hw-24} mm, {rim-14} mm]]) }}
  barrel = revolve(barrel_section, axis: x)
  // Five pairs of slim spokes.
  sketch spoke_plan on yz({hw-46} mm) {{
    left_spoke = polygon([[8 mm, 40 mm], [26 mm, 36 mm], [66 mm, {rim-6} mm], [46 mm, {rim-2} mm]])
    pair_of_spokes = left_spoke + mirror(left_spoke, across: y)
    spokes = spin(pair_of_spokes, count: 5)
  }}
  spokes = extrude(spoke_plan, 36 mm)
  // Hub and centre lock.
  sketch hub_plan on yz({hw-70} mm) {{ hub = circle(d: 128 mm) }}
  hub = extrude(hub_plan, 58 mm)
  sketch nut_plan on hub.end {{ nut = ngon(6, across: 62 mm) }}
  nut = extrude(nut_plan, 20 mm)
  nut_edge = chamfer(edges(nut.end), 5 mm)
  frame hub_seat = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 0, 1])
}}
'''
for n,r,w,m in(('front',345,265,255),('rear',355,325,262)):
    open(P+f'tyre_{n}.part.txt','w').write(wheel(n.title(),r,w,m)); open(P+f'rim_{n}.part.txt','w').write(rimp(n.title(),m,w))
open(P+'brake.part.txt','w').write('''partdown 3
part "Brake" {
  material "304 stainless"
  color "#7d8188"
  made by cast then machine
  or made by machine
  sketch disc_plan on yz(20 mm) { disc = circle(d: 390 mm) - circle(d: 150 mm) - spin(circle(d: 9 mm, center: [0, 130 mm]), count: 24) - spin(circle(d: 9 mm, center: [22 mm, 165 mm]), count: 24) }
  disc = extrude(disc_plan, 32 mm)
  sketch bell_plan on yz(0 mm) { bell = circle(d: 170 mm) }
  bell = extrude(bell_plan, 40 mm)
  frame hub_seat = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 0, 1])
}
''')
open(P+'aero.part.txt','w').write('''partdown 3
part "Aero kit" {
  material "Carbon fiber" (density: 1600 kg/m3)
  color "#24272b"
  made by layup
  or made by print(process: "SLS"), material "PA12"
  // Floor that ties the splitter, skirts and diffuser together.
  sketch floor_plan on xy(96 mm) { floor = polygon([[-880 mm, -2290 mm], [-560 mm, -2400 mm], [560 mm, -2400 mm], [880 mm, -2290 mm], [930 mm, -1850 mm], [700 mm, -1830 mm], [700 mm, -1010 mm], [965 mm, -990 mm], [975 mm, 950 mm], [700 mm, 970 mm], [700 mm, 1800 mm], [860 mm, 1810 mm], [860 mm, 2230 mm], [-860 mm, 2230 mm], [-860 mm, 1810 mm], [-700 mm, 1800 mm], [-700 mm, 970 mm], [-975 mm, 950 mm], [-965 mm, -990 mm], [-700 mm, -1010 mm], [-700 mm, -1830 mm], [-930 mm, -1850 mm], [-880 mm, -2290 mm]]) }
  floor = extrude(floor_plan, 22 mm)
  // Dark block behind the diffuser, with fins below the tail.
  sketch tail_block_plan on xy(110 mm) { block = rect(1500 mm, 420 mm, center: [0, 2030 mm]) }
  tail_block = extrude(tail_block_plan, 220 mm)
  sketch fin_plan on yz { fin = polygon([[1800 mm, 100 mm], [2330 mm, 130 mm], [2350 mm, 330 mm], [2050 mm, 330 mm]], corner: 10 mm) }
  first_fin = extrude(fin_plan, 14 mm, from: -620 mm)
  fins = repeat(first_fin, count: 7, by: [205 mm, 0, 0])
  // Rear wing on two swan-neck posts.
  sketch foil_plan on yz { foil = spline([[2060 mm, 1108 mm], [2150 mm, 1085 mm], [2300 mm, 1102 mm], [2430 mm, 1160 mm], [2434 mm, 1168 mm], [2300 mm, 1135 mm], [2140 mm, 1128 mm]]) }
  wing = extrude(foil_plan, 1760 mm, both: true)
  sketch plate_plan on yz { plate = polygon([[2030 mm, 1040 mm], [2440 mm, 1070 mm], [2460 mm, 1200 mm], [2050 mm, 1150 mm]], corner: 20 mm) }
  right_plate = extrude(plate_plan, 12 mm, from: 876 mm)
  left_plate = mirror(right_plate, across: yz)
  sketch post_plan on yz { post = polygon([[1880 mm, 760 mm], [2010 mm, 760 mm], [2190 mm, 1110 mm], [2110 mm, 1110 mm]]) }
  right_post = extrude(post_plan, 20 mm, from: 480 mm)
  left_post = mirror(right_post, across: yz)
  sketch spine_plan on xz(-1850 mm) { spine = rect(1000 mm, 30 mm, center: [0, 790 mm]) }
  spine = extrude(spine_plan, 60 mm, down: true)
  sketch brace_plan on xz(-1900 mm) { brace = rect(40 mm, 500 mm, center: [0, 540 mm]) }
  brace = extrude(brace_plan, 60 mm, both: true)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
open(P+'headlight.part.txt','w').write('''partdown 3
part "Headlights" {
  material "Polycarbonate" (density: 1200 kg/m3)
  color "#eaf6ff"
  made by injection_mold
  or made by print(process: "SLA"), material "Resin" (density: 1150 kg/m3)
  // Two slim blades that wrap into the front wings.
  sketch blade_plan on xz(2210 mm) { blades = polygon([[430 mm, 500 mm], [800 mm, 575 mm], [812 mm, 598 mm], [430 mm, 522 mm]]) + polygon([[-430 mm, 500 mm], [-800 mm, 575 mm], [-812 mm, 598 mm], [-430 mm, 522 mm]]) }
  blades = extrude(blade_plan, 260 mm, down: true)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
open(P+'taillight.part.txt','w').write('''partdown 3
part "Tail light" {
  material "Polycarbonate" (density: 1200 kg/m3)
  color "#ff2a1c"
  made by injection_mold
  or made by print(process: "SLA"), material "Resin" (density: 1150 kg/m3)
  // One bar across the whole tail.
  sketch bar_plan on xz(-2120 mm) { bar = rect(1530 mm, 26 mm, center: [0, 700 mm], corner: 12 mm) }
  bar = extrude(bar_plan, 135 mm, down: true)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1])
}
''')
pl=lambda n,x,y,z,s:f'  frame {n} = place(origin: [{x} mm, {y} mm, {z} mm], z: [{s}, 0, 0], x: [0, 0, 1])\n'
A='''partdown 3
assembly "Night courier hero car" {
  use body = part("body.part")
  use canopy = part("canopy.part")
  use aero = part("aero.part")
  use headlights = part("headlight.part")
  use taillight = part("taillight.part")
'''
F='';J=''.join(f'  joint {n}_joint = fixed(body.base, {n}.base, same_way: true)\n' for n in('canopy','aero','headlights','taillight'))
for a,x,y,z in(('front',850,-1420,345),('rear',835,1380,355)):
    for s,sn in((1,'right'),(-1,'left')):
        k=f'{a}_{sn}';F+=pl(k,s*x,y,z,s)
        for t,p,fr in(('tyre',f'tyre_{a}','hub'),('rim',f'rim_{a}','hub_seat'),('brake','brake','hub_seat')):
            A+=f'  use {t}_{k} = part("{p}.part")\n';J+=f'  joint {t}_{k}_joint = fixed({k}, {t}_{k}.{fr}, same_way: true)\n'
open(P+'main.asm.txt','w').write(A+F+J+'}\n')
import json
json.dump({"v":1,"createdOnFiles":{"v":1,"at":"2026-12-28T09:05:00Z"},"title":"Night courier hero car","units":"metric","couldInjure":True,"risks":[],"suggest":[{"title":"Try it","about":"Spin the wheels in the rain at night"},{"title":"Compare colours","about":"See the car in other paints"}]},open(P+'design.json','w'))
