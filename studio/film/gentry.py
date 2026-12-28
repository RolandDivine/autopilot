import json,random
P='/mnt/user-data/outputs/artifacts/e43537c6-8cc8-42d6-8c48-908def7133ab/project/'
r=random.Random(4);mm=lambda v:f'{v:.0f} mm' if abs(v)>.5 else 0
NE=['#ff2f7d','#20c4ff','#ff7a1a','#8a4dff','#2dffa0'];WN=['#ffd9a0','#bfe0ff','#ffe9c8','#8fc4ff']
props={}
i=0
for sx in(1,-1):
    y=38000
    while y>-120000:
        w=r.uniform(15000,22000);h=r.uniform(22000,64000);d=16000;x=sx*(13500+d/2);yc=y-w/2;sh=[{"box":[mm(d),mm(w-900),mm(h)],"at":[0,0,mm(h/2)],"color":r.choice(['#141a26','#1a1c24','#10161f','#1c1a26'])}]
        f=-sx*(d/2+60);wc=r.choice(WN);nf=int(min(h,40000)//4200);cols=int(w//3600)
        for a in range(1,nf):
            run=None
            for b in range(cols):
                if r.random()<.55:
                    sh.append({"box":["80 mm",mm(2300),mm(1900)],"at":[mm(f),mm(-w/2+1900+b*3500),mm(a*4200+1500)],"color":wc if r.random()<.8 else r.choice(WN),"finish":"glow"})
        sh=sh[:80]
        c=r.choice(NE);sh.append({"box":["120 mm",mm(w*.72),mm(2600)],"at":[mm(f),0,mm(1900)],"color":c,"finish":"glow"})
        c=r.choice(NE);sh.append({"box":[mm(1800),"260 mm",mm(r.uniform(4500,8500))],"at":[mm(f-sx*900),mm(r.uniform(-w/3,w/3)),mm(r.uniform(9000,15000))],"color":c,"finish":"glow"})
        props[f'tower_{i}']={"fixed":True,"at":[mm(x),mm(yc),0],"shapes":sh};i+=1;y-=w+500
lamps=[]
for y in range(24000,-110000,-22000):
    for sx in(1,-1):lamps.append({"at":[mm(sx*9300),mm(y),0],"turn":[0,0,"0 deg" if sx>0 else "180 deg"]})
props['lamps']={"fixed":True,"shapes":[{"cylinder":["140 mm","7000 mm"],"at":[0,0,"3500 mm"],"color":"#22262c"},{"box":["2600 mm","120 mm","120 mm"],"at":["-1200 mm",0,"6950 mm"],"color":"#22262c"},{"box":["900 mm","320 mm","80 mm"],"at":["-2200 mm",0,"6870 mm"],"color":"#ffd08a","finish":"glow"}],"copies":lamps}
props['lane_lines']={"fixed":True,"shapes":[{"box":["150 mm","3000 mm","4 mm"],"color":"#d8dad6","ghost":True}],"copies":[{"at":[mm(x),mm(y),"3 mm"]} for y in range(30000,-110000,-8000) for x in(-3300,3300)]}
props['walks']={"fixed":True,"shapes":[{"box":["3600 mm","165000 mm","150 mm"],"color":"#3a3e46","material":"concrete"}],"copies":[{"at":[mm(sx*11700),"-41000 mm","75 mm"]} for sx in(1,-1)]}
props['traffic_a']={"model":"car","fixed":True,"at":["-5400 mm","-16000 mm",0],"turn":[0,0,"-90 deg"],"color":"#c9ced6"}
props['traffic_b']={"model":"van","fixed":True,"at":["5400 mm","-34000 mm",0],"turn":[0,0,"-90 deg"],"color":"#2d4f7a"}
props['traffic_c']={"model":"car","fixed":True,"at":["-5400 mm","-52000 mm",0],"turn":[0,0,"-90 deg"],"color":"#e0a020"}
cam={"from":["-38 deg","9 deg"],"at":[0,"-300 mm","900 mm"],"span":"9.5 m"}
fly=[{"t":"0.6 s","for":"1.6 s","drive":"fly","to":"600 mm","hand":False,"most":"60000 N","hold":"999 s","button":"Fly it"},
 {"t":"1.6 s","for":"11 s","drive":"spin","to":"9000 deg","hand":False,"most":"4000 N·m"},
 {"t":"2.4 s","for":"2.2 s","change":"design","shift":[0,0,"3200 mm"]},
 {"t":"2.4 s","for":"2.2 s","camera":{"from":["-30 deg","4 deg"],"at":[0,"-300 mm","4000 mm"],"span":"10 m"}},
 {"t":"4.8 s","for":"5 s","change":"design","shift":[0,"-46000 mm","9000 mm"]},
 {"t":"4.8 s","for":"5 s","camera":{"from":["28 deg","6 deg"],"at":[0,"-46000 mm","9800 mm"],"span":"13 m"}},
 {"t":"12 s","for":"3 s","change":"design","shift":[0,0,"3200 mm"],"button":"Bring it home"},
 {"t":"12 s","for":"3 s","camera":{"from":["-30 deg","5 deg"],"at":[0,"-300 mm","4000 mm"],"span":"10 m"}},
 {"t":"15 s","for":"1.6 s","change":"design","shift":[0,0,0]},
 {"t":"15 s","for":"2 s","camera":cam},
 {"t":"16.8 s","for":"1.4 s","drive":"fly","to":"0 mm","hand":False,"most":"60000 N","hold":"999 s"}]
tab={"title":"Try it","show":"world","format":"4.160","physics":8,"result":"illustrated","scaleProp":False,
 "place":{"sky":"night","land":[{"material":"asphalt"}]},
 "design":{"fixed":True,"flexible":["all"],"standIns":{}},"props":props,"camera":cam,
 "scenes":[
 {"title":"Night flight","duration":"19 s","expect":[],"steps":fly},
 {"title":"Inside","duration":"9 s","expect":[],"camera":{"from":["150 deg","30 deg"],"at":["design","150 mm","-100 mm","700 mm"],"span":"2.4 m"},
  "steps":[{"t":0,"for":"0.2 s","change":"canopy","opacity":0.06},{"t":0,"for":"0.2 s","change":"cabin_frame","opacity":0.12},{"t":0,"for":"0.2 s","change":"solar_deck","opacity":0.12},{"t":0,"for":"0.2 s","change":"roll_bar","opacity":0.25},
   {"t":"0.8 s","for":"3 s","camera":{"from":["172 deg","24 deg"],"at":["design","340 mm","-330 mm","730 mm"],"span":"1.2 m"},"button":"Driver's seat"},
   {"t":"5 s","for":"3 s","camera":{"from":["35 deg","32 deg"],"at":["design",0,"150 mm","650 mm"],"span":"2.2 m"},"button":"Show the seats"}]}]}
d=json.load(open(P+'design.json'));d['suggest']=[{'title':'Try it','about':'Fly it over the city at night'},{'title':'Compare colours','about':'See the car in other paints'},{'title':'Explain flight','about':'Estimate the power needed to hover'}];d['title']='Night courier 2040';json.dump(d,open(P+'design.json','w'))
json.dump(tab,open(P+'try_it.tab.txt','w'),separators=(',',':'))
import os;print(os.path.getsize(P+'try_it.tab.txt'),i)
