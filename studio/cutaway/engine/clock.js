const K=require('./world.js');const {W,H,INK,LIME,S,C,PI,cl,mix,io,ou,bk,R,rnd,col,lerpc,P,fs_,box,sbox,el,ln,cloud,puff,txt,person,createCanvas}=K;
const fs=require('fs'),{spawn}=require('child_process'),geo=require('d3-geo'),tj=require('topojson-client');
const cv=createCanvas(W,H),c=cv.getContext('2d');K.setc(c);const D=29.2;
const WD=JSON.parse(fs.readFileSync('/home/claude/ny/w.json'));
const LAND=tj.feature(JSON.parse(fs.readFileSync('node_modules/world-atlas/land-110m.json')),'land');
const CO=['#ff5a4a','#ffd23f','#5dff8f','#7ff0ff','#ff8fd0','#C6FF3D'];
// cities: hour at Sydney's midnight, and how many hours until their own
const CT=[{n:'SYDNEY',h:24,k:0},{n:'TOKYO',h:22,k:2},{n:'LAGOS',h:14,k:10},{n:'NEW YORK',h:8,k:16}];
const T={wide:2.36,syd:4.62,tok:6.68,lag:8.74,ny:11.08,globe:13.42,buy:15.36,all:16.84,breathe:18.86,late:21.58,ff:22.55,yours:24.02,end:25.7};
const strike=[-.0,22.98,23.5,24.06];
function hrs(t){if(t<T.ff)return 0;const k=[[T.ff,0],[strike[1],2],[strike[2],10],[strike[3],16]];for(let i=0;i<3;i++)if(t<k[i+1][0]){return mix(k[i][1],k[i+1][1],io(R(t,k[i][0],k[i+1][0])))}return 16}
const isNew=(i,t)=>i==0||t>=strike[i];
const SKY=[[0,'#0b0d30','#2a2468','#6a3f8e'],[5.5,'#1a1c50','#4a3a80','#8a5a90'],[7.5,'#5a6fd0','#ff9f8f','#ffd98a'],[10,'#3f9fe8','#8fd8ff','#e8f8ff'],[14,'#2f9af0','#7fd4ff','#fff2c0'],[17.5,'#4a6fd0','#ff9a6a','#ffd070'],[19.5,'#2a2a70','#8a4a90','#ff7f6a'],[21,'#10123c','#2f2a70','#5a3a80'],[24,'#0b0d30','#2a2468','#6a3f8e']];
function skyc(h){h=(h%24+24)%24;let i=0;while(i<SKY.length-2&&h>=SKY[i+1][0])i++;const a=SKY[i],b=SKY[i+1],u=R(h,a[0],b[0]);return[1,2,3].map(j=>lerpc(a[j],b[j],u))}
const nightf=h=>{h=(h%24+24)%24;return h<6?1:h<8?1-R(h,6,8):h<17.5?0:h<20?R(h,17.5,20):1};
function burst(x,y,r,u,cl_,seed,n=22){if(u<=0||u>=1)return;const q=ou(u),a=1-Math.pow(u,2.2);c.save();c.globalCompositeOperation='lighter';c.lineCap='round';for(let i=0;i<n;i++){const an=i/n*PI*2+seed,l=r*(.8+.3*rnd(i+seed*9)),x1=x+C(an)*l*q,y1=y+S(an)*l*q+130*u*u,x0=x+C(an)*l*q*.72,y0=y+S(an)*l*q*.72+100*u*u;c.globalAlpha=a;c.strokeStyle=cl_;c.lineWidth=9*(1-u)+3;c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.fillStyle='#fff';c.beginPath();c.arc(x1,y1,6*(1-u)+2,0,7);c.fill()}c.globalAlpha=a*.35*(1-u);const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,cl_);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
function works(t0,t,seed,dense=1){const e=t-t0;if(e<0)return;for(let i=0;i<40;i++){const b=i<4?i*.10-.28:.25+(i-4)*.27/dense,u=(e-b)/1.25;if(u>0&&u<1)burst(120+rnd(i*3+seed)*840,250+rnd(i*7+seed)*620,230+rnd(i+seed)*170,u,CO[(i+seed)%6],i+seed)}}
function confetti(t0,t,seed){const e=t-t0;if(e<0)return;for(let i=0;i<46;i++){const x=rnd(i*5+seed)*1080+S(e*2+i)*40,y=((rnd(i*9+seed)*1700+e*(260+rnd(i)*260))%1800)-60;if(e<1.2&&y>e*1500)continue;c.save();c.translate(x,y);c.rotate(e*4+i);c.scale(1,C(e*6+i));box(-11,-17,22,34,CO[i%6],3,3);c.restore()}}
function clock(x,y,r,h,sec,nw,pulse){c.save();c.translate(x,y);c.scale(pulse,pulse);c.save();c.shadowColor=nw?LIME:'rgba(255,255,255,.7)';c.shadowBlur=nw?70:26;el(0,0,r+22,r+22,nw?LIME:'#20244a',10);c.restore();el(0,0,r,r,'#fffdf2',8);for(let i=0;i<60;i++){const a=i*PI/30,b=i%5==0;ln([[S(a)*r*(b?.80:.90),-C(a)*r*(b?.80:.90)],[S(a)*r*.95,-C(a)*r*.95]],INK,b?11:4)}
 const m=(h%1)*60;const hd=(a,l,w,f,back=.12)=>{ln([[-S(a)*l*back,C(a)*l*back],[S(a)*l,-C(a)*l]],f,w)};hd((h%12)/12*2*PI,r*.52,24,INK);hd(m/60*2*PI,r*.76,16,INK);const k=Math.floor(sec),u=sec-k,tk=k-1+Math.min(1,bk(u/.16));hd(tk/60*2*PI,r*.84,7,'#ff3b30',.2);el(0,0,17,17,'#ff3b30',5);c.restore()}
function windows(x,y,w,h,n,seed,t,cw=24,ch=30){for(let a=x+16;a<x+w-cw-6;a+=cw+18)for(let b=y+22;b<y+h-ch;b+=ch+24){const q=rnd(a*3+b*7+seed);c.fillStyle=n>.3&&q>.42?`rgba(255,222,120,${.95*n})`:'rgba(20,24,60,.28)';c.fillRect(a,b,cw,ch)}}
function bld(x,w,h,f,n,s,t,g=1420){box(x,g-h,w,h+10,f,0,7);windows(x,g-h,w,h,n,s,t)}
function panel(i,t){const ct=CT[i],G=hrs(t),nw=isNew(i,t),h=nw?24:ct.h+G,hh=h,n=nightf(hh),[a,b,d]=skyc(hh);
 const st=i==0?-.05:strike[i];
 const g=c.createLinearGradient(0,0,0,1450);g.addColorStop(0,a);g.addColorStop(.6,b);g.addColorStop(1,d);c.fillStyle=g;c.fillRect(0,0,W,H);
 if(n>0)for(let j=0;j<46;j++){c.globalAlpha=n*(.35+.5*Math.abs(S(t*2+j*3)));el(rnd(j+i*50)*W,rnd(j*3+i*9)*1000,3.4,3.4,'#fff',0)}c.globalAlpha=1;
 if(n<1){const u=R(hh%24,6,18.5);c.globalAlpha=1-n;const sx=mix(60,1020,u),sy=1000-S(u*PI)*760;const q=c.createRadialGradient(sx,sy,0,sx,sy,330);q.addColorStop(0,'rgba(255,240,170,.9)');q.addColorStop(1,'rgba(255,240,170,0)');c.fillStyle=q;c.fillRect(0,0,W,1450);el(sx,sy,74,74,'#ffe066',7);for(let j=0;j<4;j++)cloud(((j*360+t*22+i*170)%1500)-200,300+j*210,.95,'rgba(255,255,255,.82)');c.globalAlpha=1}
 works(st,t,i*7+1,i==0?1:1.3);
 const dk=q=>lerpc(q,'#1c1a4a',n*.62);
 if(i==0){ // harbour: arch bridge and shells
  c.save();for(let j=0;j<8;j++)bld(560+j*74,66,180+rnd(j+3)*330,dk('#7f8fc4'),n,j,t);c.restore();
  c.beginPath();c.moveTo(-40,1330);c.quadraticCurveTo(230,860,560,1330);c.lineWidth=34;c.strokeStyle=INK;c.stroke();c.lineWidth=20;c.strokeStyle='#8a93b8';c.stroke();for(let j=1;j<11;j++){const u=j/11,x=mix(-40,560,u),y=1330*(1-u)*(1-u)+2*860*u*(1-u)+1330*u*u;ln([[x,y],[x,1330]],'#8a93b8',7)}box(-60,1322,680,26,'#6a7398',0,7);
  box(610,1356,480,70,'#c9b8a4',6,8);for(const[x,s]of[[680,1],[790,1.35],[920,1.1],[1010,.8]]){c.beginPath();c.moveTo(x-70*s,1360);c.quadraticCurveTo(x-40*s,1360-210*s,x+70*s,1360-190*s);c.quadraticCurveTo(x+26*s,1360-90*s,x+44*s,1360);c.closePath();fs_('#fff6e6',8)}
 }
 if(i==1){for(let j=0;j<11;j++)bld(-20+j*102,98,230+rnd(j*2+5)*330,dk(['#7a6fc0','#5f86c8','#9a6fb0'][j%3]),n,j+40,t);
  const x=800;P([[x-120,1420],[x-22,960],[x-12,820],[x+12,820],[x+22,960],[x+120,1420],[x+70,1420],[x,1180],[x-70,1420]]);fs_('#ff4a3a',9);for(let j=0;j<5;j++)ln([[x-100+j*17,1390-j*90],[x+100-j*17,1390-j*90]],'#fff',9);box(x-46,1120,92,36,'#fff',6,7);
  for(let j=0;j<6;j++){const lx=60+j*110,ly=1090+S(j/5*PI)*46+S(t*2+j)*6;ln([[lx-55,ly-60],[lx+55,ly-60]],INK,5);el(lx,ly,30,38,j%2?'#ff5a4a':'#ffb52e',6);box(lx-14,ly-46,28,10,INK,2,0);if(n>0){c.save();c.globalCompositeOperation='lighter';c.globalAlpha=.25*n;el(lx,ly,62,70,'#ff9a3a',0);c.restore()}}}
 if(i==2){for(let j=0;j<9;j++)bld(-30+j*126,120,150+rnd(j*4+2)*250,dk(['#ffb27a','#ffd58a','#8fd0c0','#f49a8a'][j%4]),n,j+80,t);
  for(const x of[90,985]){ln([[x,1420],[x+14,1240],[x+4,1090]],INK,34);ln([[x,1420],[x+14,1240],[x+4,1090]],'#8a5a34',22);for(let k=0;k<7;k++){const an=-PI*.98+k*PI*.16+S(t*1.4+k)*.04;c.beginPath();c.moveTo(x+4,1090);c.quadraticCurveTo(x+4+C(an)*90,1090+S(an)*110-30,x+4+C(an)*170,1090+S(an)*100+36);c.quadraticCurveTo(x+4+C(an)*70,1090+S(an)*70+10,x+4,1090);fs_(dk('#2fae5a'),6)}}
  }
 if(i==3){for(let j=0;j<9;j++){const w=122,x=-30+j*124,h0=300+rnd(j*6+1)*330;bld(x,w,h0,dk(['#8f97b8','#b98a7a','#7f8aa8'][j%3]),n,j+120,t);if(j%3==1){box(x+20,1420-h0-46,82,50,dk('#a08a80'),0,7);box(x+44,1420-h0-120,34,78,dk('#a08a80'),0,7);ln([[x+61,1420-h0-120],[x+61,1420-h0-190]],INK,8)}else if(j%3==2){box(x+36,1420-h0-60,50,46,dk('#8a5a3a'),4,6);P([[x+30,1420-h0-60],[x+61,1420-h0-90],[x+92,1420-h0-60]]);fs_(dk('#6a4a3a'),6)}}}
 // ground / foreground
 const gr=[['#2f5fb8','#1d3f8c'],['#5a5f86','#3c4068'],['#d9a05a','#b97e3e'],['#dfe8f8','#b9c8e4']][i];box(-20,1420,W+40,540,dk(gr[0]),0,9);c.fillStyle=dk(gr[1]);c.fillRect(-20,1500,W+40,460);
 if(i==0){for(let j=0;j<16;j++){const y=1450+j*28,x=rnd(j)*1000;ln([[x+S(t*2+j)*20,y],[x+110+S(t*2+j)*20,y]],j%3?'rgba(255,255,255,.35)':CO[j%6],7)}box(170,1412,740,44,'#8a5a3a',8,8)}
 if(i==3)for(let j=0;j<30;j++){const v=(rnd(j)+t*(.10+rnd(j*3)*.1))%1;el(rnd(j*7)*1080+S(t+j)*20,v*1420,6,6,'rgba(255,255,255,.9)',0)}
 const hop=nw&&i>0?1:i==0?1:0,ch=q=>({arm:[2.7+S(t*9+q)*.2,.1],arm2:[-2.7-S(t*9+q)*.2,-.1],mouth:.9,brow:.6});
 const man=(x,s,o,q=0,nohop)=>{const y=1424-(hop&&!nohop?Math.abs(S(t*7+q))*46:0);c.fillStyle='rgba(20,20,50,.25)';c.beginPath();c.ellipse(x,1428,70*s,12*s,0,0,7);c.fill();s*=.86;person(x,y,s,{...o,...(hop?ch(q):{})},t+q)};
 if(i==0){man(300,1.3,{shirt:'#ffd23f',skin:'#f0b98d',hair:'#7a4a20'},1);man(540,1.5,{shirt:'#ff5a8a',skin:'#c98a5b',hair:'#241a18',style:1},0);man(785,1.3,{shirt:'#5dd0ff',skin:'#f3c9a5',hair:'#d99a3a',flip:-1},2)}
 if(i==1){man(330,1.45,{shirt:'#5dff8f',skin:'#f0c39a',hair:'#1a1620',arm:[.75,1.5],look:.8,mouth:.15},0);if(!hop){box(386,1236,86,46,'#e2453c',10,7);for(let q=0;q<3;q++){c.globalAlpha=.6;puff(428+S(t*3+q)*8,1206-((t*50+q*34)%100),16,'#fff',.6);c.globalAlpha=1}}man(600,1.35,{shirt:'#ff8a3d',skin:'#f3cfa8',hair:'#241a18',style:1,flip:-1,arm:[.9+S(t*3)*.2,1],mouth:.4+.3*S(t*8)},2)}
 if(i==2){ // yellow minibus and one person waiting
  const bx=hop?690:640+S(t*1.5)*3;c.save();c.translate(bx,1424+(hop?0:S(t*22)*1.5));box(-10,-250,400,210,'#ffd21f',34,9);c.fillStyle=INK;c.fillRect(-6,-150,392,14);c.fillRect(-6,-122,392,14);for(let q=0;q<3;q++)box(24+q*112,-230,92,66,'#9fe0ff',10,7);el(80,-36,44,44,'#222744',9);el(80,-36,16,16,'#dfe6f5',5);el(300,-36,44,44,'#222744',9);el(300,-36,16,16,'#dfe6f5',5);c.restore();
  const br=t>T.breathe&&t<T.ff;man(420,1.55,{shirt:'#C6FF3D',pants:'#2f3f73',skin:'#6d3f26',hair:'#120d0c',arm:br&&t<T.late-.6?[.75,1.55]:[.25,.2],look:br?(t<T.late-.6?1.1:-.5):.3,mouth:br&&t>T.late-.2?.25:0,brow:br&&t<T.late-.6?-1:.3},0);
  if(br&&t<T.late-.6){c.save();c.translate(494,1216);c.rotate(-.18);c.scale(.85,.85);box(-26,-46,52,92,'#20263c',9,6);c.restore();const k=bk(R(t,T.breathe+.15,T.breathe+.5))*(1-R(t,T.late-.95,T.late-.65));if(k>.02){c.save();c.translate(790,1010);c.scale(k,k);box(-180,-150,360,280,'#0b0d30',30,10);c.save();c.beginPath();c.roundRect(-174,-144,348,268,26);c.clip();for(let q=0;q<7;q++){const u=((t*.9+q*.21)%1);burst(-120+rnd(q)*240,-90+rnd(q*3)*150,90,u,CO[q%6],q,12)}c.restore();txt('SYDNEY',0,92,52,'#fff','Anton',10);c.restore()}}}
 if(i==3){box(470,1290,240,18,'#8a5a3a',6,8);box(576,1304,28,124,'#8a5a3a',0,7);box(520,1246,64,48,'#fff',8,7);for(let q=0;q<3;q++)puff(552+S(t*3+q)*8,1216-((t*46+q*34)%100),15,'#fff',.6);for(let q=0;q<3;q++)el(650,1284-q*14,46,11,'#e8a850',5);man(360,1.5,{shirt:'#ff5a4a',skin:'#e8b48a',hair:'#4a2a1a',hat:'#3a6fd8',arm:[1.2+S(t*3)*.12,.6],mouth:Math.max(0,S(t*6))*.5},0,!hop);man(860,1.35,{shirt:'#7f6fe0',skin:'#5a3422',hair:'#161010',style:1,flip:-1,arm:[1.1,.9+S(t*2.6)*.2],mouth:.3},2,!hop)}
 if(nw)confetti(st,t,i*13);
 // clock block
 const e=t-st,pu=nw?1+.16*Math.exp(-Math.max(0,e)*3)*C(e*14):1+.012*Math.max(0,1-((t%1)/.2));const sec=nw?Math.max(0,t-st):t;clock(540,508,176,nw?0:hh,t<T.ff?t:sec,nw,pu);
 txt(ct.n,540,258,112,'#fff','Anton',22);
 const mm=Math.floor((hh%1)*60),dg=nw?'2027':`${String(Math.floor(hh)%24).padStart(2,'0')}:${String(t<T.ff?0:mm).padStart(2,'0')}`;const k2=nw?1+.25*Math.exp(-Math.max(0,e)*4):1;c.save();c.translate(540,770);c.scale(k2,k2);box(-170,-66,340,132,nw?LIME:'#171433',30,9);txt(dg,0,5,106,nw?INK:'#fff');c.restore();
}
// ---- camera over the 2x2 wall of cities
const PO=[[0,0],[1,0],[0,1],[1,1]];
const CAM=[[0,0],[T.wide,-1],[T.syd,0],[T.tok,1],[T.lag,2],[T.ny,3],[T.breathe,2],[T.ff-.12,-1]];
function rc(k){return k<0?[W,H,.5]:[PO[k][0]*W+W/2,PO[k][1]*H+H/2,1]}
function cam(t){let i=0;while(i<CAM.length-1&&t>=CAM[i+1][0])i++;const b=rc(CAM[i][1]);let[x,y,z]=b;if(i&&CAM[i][0]!=T.breathe){const a=rc(CAM[i-1][1]),u=io(R(t,CAM[i][0]-.0,CAM[i][0]+.42));x=mix(a[0],b[0],u);y=mix(a[1],b[1],u);z=Math.exp(mix(Math.log(a[2]),Math.log(b[2]),u));if(a[2]==1&&b[2]==1)z*=1-.22*S(u*PI)}if(b[2]==1)z*=1+.05*R(t,CAM[i][0],CAM[i][0]+3);
 // whip back into Sydney for the loop
 const L=io(R(t,D-.38,D-.02));if(L>0){const a=[x,y,z],b=rc(0);x=mix(a[0],b[0],L);y=mix(a[1],b[1],L);z=Math.exp(mix(Math.log(a[2]),0,L))}
 for(const q of[0,...strike.slice(1)]){const e=t-q;if(e>=0&&e<.5){x+=S(e*80)*16*(1-e/.5)/z;y+=C(e*70)*12*(1-e/.5)/z}}return{x,y,z}}
function wall(t){const k=cam(t);c.save();c.translate(W/2,H/2);c.scale(k.z,k.z);c.translate(-k.x,-k.y);for(let i=0;i<4;i++){const x=PO[i][0]*W,y=PO[i][1]*H;if(Math.abs(x+W/2-k.x)*k.z>W/2+W/2*k.z||Math.abs(y+H/2-k.y)*k.z>H/2+H/2*k.z)continue;c.save();c.translate(x,y);c.beginPath();c.rect(0,0,W,H);c.clip();panel(i,t);c.restore();}
 c.lineWidth=16;c.strokeStyle='#0b0d2a';ln([[W,0],[W,H*2]],'#0b0d2a',20);ln([[0,H],[W*2,H]],'#0b0d2a',20);c.restore();return k}
// ---- globe: Midnight walks on top of the world
const PIN=[[151.2,-33.9],[139.7,35.7],[3.4,6.5],[-74,40.7],[72.9,19],[0,51.5],[-99,19.4],[31,30],[-46,-23.5],[-118,34]];
function globe(t){const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#070922');g.addColorStop(1,'#2a1f66');c.fillStyle=g;c.fillRect(0,0,W,H);for(let j=0;j<90;j++){c.globalAlpha=.3+.6*Math.abs(S(t*1.7+j));el(rnd(j)*W,rnd(j*3)*H,2+rnd(j*5)*3,2+rnd(j*5)*3,'#fff',0)}c.globalAlpha=1;
 const stop=t>T.buy&&t<T.all;const lon=t<T.buy?mix(158,95,R(t,T.globe,T.buy)):t<T.all?95:mix(95,-128,io(R(t,T.all,T.breathe)));
 const cx=540,cy=1310,r=460;c.save();c.shadowColor='#5fb0ff';c.shadowBlur=90;el(cx,cy,r,r,'#1f6fd0',0);c.restore();const gg=c.createRadialGradient(cx-150,cy-200,60,cx,cy,r);gg.addColorStop(0,'#4fb0ff');gg.addColorStop(1,'#1550a8');el(cx,cy,r,r,gg,0);
 const pr=geo.geoOrthographic().rotate([-lon,-14]).translate([cx,cy]).scale(r).clipAngle(90),pa=geo.geoPath(pr,c);c.beginPath();pa(LAND);c.fillStyle='#57c46a';c.fill();c.lineWidth=5;c.strokeStyle=INK;c.stroke();
 // the side midnight has not reached yet is still in light; behind it 2027 is lit up
 c.save();c.beginPath();c.arc(cx,cy,r,0,7);c.clip();c.fillStyle='rgba(8,8,44,.52)';c.fillRect(cx-r,cy-r,r,2*r);c.fillStyle='rgba(255,200,60,.20)';c.fillRect(cx,cy-r,r,2*r);c.restore();txt('2026',cx-215,cy-190,120,'rgba(255,255,255,.92)','Anton',18);txt('2027',cx+215,cy-190,120,LIME,'Anton',18);el(cx,cy,r,r,null,10);
 ln([[cx,cy-r],[cx,cy+r]],LIME,9);
 PIN.forEach((p,i)=>{if(geo.geoDistance(p,[lon,14])>PI/2-.12)return;const q=pr(p),ps=q[0]>cx-4;const near=Math.abs(q[0]-cx)/60,k=ps?1+.6*Math.max(0,1-near):1;if(ps){c.save();c.globalCompositeOperation='lighter';c.globalAlpha=.5;const G=c.createRadialGradient(q[0],q[1],0,q[0],q[1],70);G.addColorStop(0,'#ffe066');G.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=G;c.fillRect(q[0]-70,q[1]-70,140,140);c.restore()}el(q[0],q[1],16*k,16*k,ps?LIME:'#fff',6);if(ps&&t>T.all)burst(q[0],q[1]-20,110,cl((q[0]-cx)/190),CO[i%6],i,12)});
 const wk=stop?0:1,y=cy-r+4;const mv=t*8;c.save();c.shadowColor=LIME;c.shadowBlur=40;c.restore();
 person(cx,y-Math.abs(S(mv))*7*wk,1.25,{shirt:'#2a2468',pants:'#171433',skin:'#8d5636',hair:'#0b0d30',hat:LIME,flip:-1,leg:wk*S(mv)*.95,arm:stop?[1.7,.0]:[S(mv)*-.8,.4],arm2:stop?[-.9,-1.1]:[S(mv)*.8,.4],look:.2,mouth:stop?-1:.3,brow:stop?-.6:.3},t);
 el(cx,y-1.25*205,30,30,'#fffdf2',6);ln([[cx,y-256],[cx,y-276]],INK,6);ln([[cx,y-256],[cx+10,y-250]],INK,6);
 if(t<T.buy+.1){const k=bk(R(t,T.globe+.3,T.globe+.65))*(1-R(t,T.buy-.15,T.buy+.05));c.save();c.translate(cx,y-545);c.scale(k,k);txt('MIDNIGHT',0,0,140,LIME,'Anton',26);c.restore()}
 const m=R(t,T.buy-.1,T.buy+.3),o=1-R(t,T.all-.05,T.all+.25);if(m>0&&o>0){const x=mix(-240,238,bk(m))-(1-o)*500;person(x,y+66,1.2,{shirt:'#c9a227',pants:'#3a2a1a',skin:'#f0b98d',hair:'#5a5a66',hat:'#222',arm:[1.5+S(t*12)*.12,.05],mouth:.6,brow:.7,hold:(a,b)=>{for(let q=0;q<3;q++){box(a-10,b-26-q*22,110,30,'#7fd08a',5,5);txt('$',a+45,b-10-q*22,26,INK)}}},t);const k=bk(R(t,T.buy+.55,T.buy+.85))*o;if(k>.02){c.save();c.translate(cx,y-585);c.rotate(-.05);c.scale(k,k);box(-390,-88,780,176,'#ff3b30',26,12);txt('NOT FOR SALE',0,6,132,'#fff','Anton',14);c.restore()}}
 if(t>T.all+.3){const k=bk(R(t,T.all+.35,T.all+.7));c.save();c.translate(cx,y-625);c.scale(k,k);txt('EVERYBODY',0,-10,150,'#fff','Anton',26);txt('GETS A TURN',0,112,96,LIME,'Anton',24);c.restore()}}
// ---- words
const GR=[];{let q=[];const push=()=>{if(q.length)GR.push(q);q=[]};for(const w of WD){if(q.length&&(w[0]-q[q.length-1][1]>.4||(q.map(x=>x[2]).join(' ')+w[2]).length>18))push();q.push(w);if(/[.,?!]$/.test(w[2]))push()}push()}
function caps(t,y){const q=GR.filter(x=>t>=x[0][0]-.04).pop();if(!q||t>q[q.length-1][1]+.5)return;c.font='800 78px Inter';const ws=q.map(x=>x[2]),sp=20,w=ws.map(x=>c.measureText(x).width),tot=w.reduce((a,b)=>a+b,0)+sp*(ws.length-1),k=Math.min(1,960/tot)*(.92+.08*bk(R(t,q[0][0]-.04,q[0][0]+.12)));c.save();c.translate(W/2,y);if(y<1200)box(-tot*k/2-40,-66,tot*k+80,132,'rgba(11,13,42,.88)',34,0);c.scale(k,k);let x=-tot/2;ws.forEach((s,i)=>{const act=t>=q[i][0]-.03&&(i==ws.length-1||t<q[i+1][0]-.03);txt(s,x,0,78,act?LIME:'#fff','Inter',22,'left');x+=w[i]+sp});c.restore()}
function frame(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;const G=t>=T.globe&&t<T.breathe;let wide=false;if(G)globe(t);else{const k=wall(t);wide=k.z<.8}
 // hard-cut flashes in and out of the globe
 for(const q of[T.globe,T.breathe]){const u=1-R(t,q,q+.16);if(t>=q&&u>0){c.fillStyle=`rgba(255,255,255,${.75*u})`;c.fillRect(0,0,W,H)}}
 if(!G&&!wide){const g2=c.createLinearGradient(0,1430,0,1920);g2.addColorStop(0,'rgba(14,10,44,0)');g2.addColorStop(1,'rgba(14,10,44,.7)');c.fillStyle=g2;c.fillRect(0,1430,W,490)}
 const L=(s,s2,a,b,y=1170)=>{const k=bk(R(t,a,a+.28))*(1-R(t,b-.18,b));if(k<.02)return;c.save();c.translate(W/2,y);c.scale(k,k);c.rotate(-.02);txt(s,0,0,150,LIME,'Anton',30);if(s2)txt(s2,0,140,86,'#fff','Anton',22);c.restore()};
 if(t>T.breathe+2.05&&t<T.late){const u=R(t,T.breathe+2.05,T.late);c.save();c.lineWidth=16;c.strokeStyle=LIME;for(let j=0;j<3;j++){const v=cl(u*1.25-j*.18);c.globalAlpha=(1-v)*.9;c.beginPath();c.arc(540,508,205+v*420,0,7);if(v>0)c.stroke()}c.restore()}
 L("YOU'RE NOT LATE",null,T.late,T.ff-.1,1590);
 if(t<T.end-.1&&(t<T.late-.05||t>T.ff-.05))caps(t,wide?960:1560);
 const e=bk(R(t,T.end,T.end+.35))*(1-R(t,D-.4,D-.22));if(e>.02){c.save();c.translate(W/2,960);c.scale(e,e);box(-470,-250,940,470,LIME,46,12);txt('WHAT TIME IS IT',0,-168,96,INK);txt('WHERE YOU ARE?',0,-60,124,INK);txt('Your city + one word for 2027',0,52,50,INK,'Inter');box(-400,108,800,82,INK,41,0);txt('FOLLOW @defi_ring_master',0,151,48,LIME,'Anton');c.restore()}
}
const m=process.argv[2];
if(m=='still')for(const x of process.argv[3].split(',')){frame(+x);fs.writeFileSync(`/home/claude/ny/s_${x}.jpg`,cv.toBuffer('image/jpeg',85))}
else if(m=='sheet'){const L=process.argv[3].split(',').map(Number),k=6,rw=Math.ceil(L.length/k),o=createCanvas(k*300,rw*534),q=o.getContext('2d');L.forEach((x,i)=>{frame(x);q.drawImage(cv,(i%k)*300,Math.floor(i/k)*534,300,533)});fs.writeFileSync('/home/claude/ny/sheet.jpg',o.toBuffer('image/jpeg',88))}
else if(m=='story'){const i=+process.argv[3],w=CT[i].n,nx=process.argv[4];c.setTransform(1,0,0,1,0,0);panel(i,strike[i]+(i?.95:1.1));const g2=c.createLinearGradient(0,1380,0,1700);g2.addColorStop(0,'rgba(14,10,44,0)');g2.addColorStop(1,'rgba(14,10,44,.75)');c.fillStyle=g2;c.fillRect(0,1380,W,540);txt('HAPPY NEW YEAR,',W/2,1510,110,'#fff','Anton',24);txt(w,W/2,1640,140,LIME,'Anton',28);txt(nx,W/2,1762,44,'#fff','Inter',14);fs.writeFileSync('/home/claude/ny/story_'+i+'.jpg',cv.toBuffer('image/jpeg',92))}
else if(m=='cover'){frame(1.4);c.setTransform(1,0,0,1,0,0);wall(3.6);const g=c.createLinearGradient(0,560,0,1360);g.addColorStop(0,'rgba(11,13,42,0)');g.addColorStop(.2,'rgba(11,13,42,.95)');g.addColorStop(.82,'rgba(11,13,42,.95)');g.addColorStop(1,'rgba(11,13,42,0)');c.fillStyle=g;c.fillRect(0,560,W,800);txt('SOMEBODY IS',W/2,775,150,'#fff','Anton',26);txt('ALREADY IN',W/2,925,150,'#fff','Anton',26);txt('2027',W/2,1125,215,LIME,'Anton',34);box(W/2-300,1740,600,84,LIME,42,7);txt('ROLAND DIVINE  |  GEN 12',W/2,1784,44,INK);fs.writeFileSync('/home/claude/ny/cover.jpg',cv.toBuffer('image/jpeg',92))}
else if(m=='go'){(async()=>{const fps=30,nf=Math.round(D*fps),k=+process.argv[3],M=+process.argv[4],a=Math.floor(nf*k/M),b=Math.floor(nf*(k+1)/M);const ff=spawn('ffmpeg',['-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',`/home/claude/ny/p_${k}.mp4`],{stdio:['pipe','inherit','inherit']});for(let i=a;i<b;i++){frame(i/fps);if(!ff.stdin.write(Buffer.from(c.getImageData(0,0,W,H).data.buffer)))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r))})()}
