const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');const fs=require('fs');
GlobalFonts.registerFromPath(__dirname+'/anton.ttf','Anton');GlobalFonts.registerFromPath(__dirname+'/inter.ttf','Inter');
const W=1080,H=1920,INK='#1b2033',LIME='#C6FF3D';
const V=JSON.parse(fs.readFileSync('vo.json')),WD=JSON.parse(fs.readFileSync('words.json'));
let c;const S=Math.sin,C=Math.cos,PI=Math.PI,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t;
const io=t=>{t=cl(t);return t*t*(3-2*t)},ou=t=>1-Math.pow(1-cl(t),3),bk=t=>{t=cl(t);const s=1.9;return 1+(s+1)*Math.pow(t-1,3)+s*Math.pow(t-1,2)},R=(t,a,b)=>cl((t-a)/(b-a));
const rnd=i=>{const x=S(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const col=(h,k)=>{const n=parseInt(h.slice(1),16),f=v=>Math.round(k<0?v*(1+k):v+(255-v)*k);return `rgb(${f(n>>16)},${f(n>>8&255)},${f(n&255)})`};
const lerpc=(a,b,t)=>{const p=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),A=p(a),B=p(b);return '#'+A.map((v,i)=>Math.round(mix(v,B[i],cl(t))).toString(16).padStart(2,'0')).join('')};
// ---- primitives
function P(pts,close=true){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));if(close)c.closePath()}
function fs_(f,lw=5,s=INK){if(f){c.fillStyle=f;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=s;c.lineJoin='round';c.lineCap='round';c.stroke()}}
function box(x,y,w,h,f,r=0,lw=5){c.beginPath();r?c.roundRect(x,y,w,h,r):c.rect(x,y,w,h);fs_(f,lw)}
function sbox(x,y,w,h,f,r=0,lw=5){box(x,y,w,h,f,r,0);c.save();c.beginPath();r?c.roundRect(x,y,w,h,r):c.rect(x,y,w,h);c.clip();c.fillStyle='rgba(20,20,50,.16)';c.fillRect(x+w*.8,y,w*.2,h);c.fillStyle='rgba(255,255,255,.22)';c.fillRect(x,y,w,Math.min(10,h*.12));c.restore();box(x,y,w,h,null,r,lw)}
function el(x,y,rx,ry,f,lw=5,rot=0){c.beginPath();c.ellipse(x,y,Math.max(.1,rx),Math.max(.1,ry),rot,0,7);fs_(f,lw)}
function ln(pts,s,w){P(pts,false);c.lineWidth=w;c.strokeStyle=s;c.lineCap='round';c.lineJoin='round';c.stroke()}
function pipe(pts,w,f,r=40){const d=()=>{c.beginPath();c.moveTo(...pts[0]);for(let i=1;i<pts.length-1;i++)c.arcTo(...pts[i],...pts[i+1],r);c.lineTo(...pts[pts.length-1])};c.lineJoin='round';c.lineCap='butt';d();c.strokeStyle=INK;c.lineWidth=w+10;c.stroke();d();c.strokeStyle=f;c.lineWidth=w;c.stroke();c.save();c.translate(-w*.2,-w*.2);d();c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=w*.16;c.stroke();c.restore();return d}
function flow(pts,w,s,t,r=40,sp=240,gap=70){c.save();c.beginPath();c.moveTo(...pts[0]);for(let i=1;i<pts.length-1;i++)c.arcTo(...pts[i],...pts[i+1],r);c.lineTo(...pts[pts.length-1]);c.setLineDash([gap*.45,gap*.55]);c.lineDashOffset=-t*sp;c.strokeStyle=s;c.lineWidth=w;c.lineCap='round';c.stroke();c.restore()}
function chev(x,y,a,s,f,al=1){c.save();c.globalAlpha*=al;c.translate(x,y);c.rotate(a);P([[-s*.5,-s*.55],[0,-s*.55],[s*.5,0],[0,s*.55],[-s*.5,s*.55],[0,0]]);fs_(f,s*.07);c.restore()}
function heat(x,y,h,t,s,w=7,i=0){c.beginPath();for(let k=0;k<=12;k++){const u=k/12,X=x+S(u*9+t*6+i)*12*(.3+u),Y=y-u*h;k?c.lineTo(X,Y):c.moveTo(X,Y)}c.lineWidth=w;c.strokeStyle=s;c.lineCap='round';c.stroke()}
function flame(x,y,s,t,i=0){if(s<=.02)return;const f=(k,cl_)=>{c.beginPath();c.moveTo(x-50*s*k,y);const w=S(t*11+i)*10*s;c.bezierCurveTo(x-75*s*k,y-60*s*k,x-20*s*k+w,y-90*s*k,x+w*1.5,y-180*s*k*(1+.1*S(t*17+i)));c.bezierCurveTo(x+30*s*k+w,y-90*s*k,x+75*s*k,y-60*s*k,x+50*s*k,y);c.closePath();fs_(cl_,k==1?5*Math.min(1,s+.3):0)};f(1,'#ff5a1f');f(.7,'#ff9a1f');f(.42,'#ffe14a')}
function puff(x,y,r,f,al=1){c.save();c.globalAlpha*=al;c.beginPath();for(const[a,b,q]of[[-.7,.1,.6],[0,-.35,.75],[.7,.05,.6],[.1,.3,.6]]){c.moveTo(x+a*r+q*r,y+b*r);c.arc(x+a*r,y+b*r,q*r,0,7)}c.fillStyle=f;c.fill();c.restore()}
function cloud(x,y,s,f='#fff'){c.save();c.translate(x,y);c.scale(s,s);c.beginPath();c.moveTo(-120,40);c.arc(-100,10,45,PI*.6,PI*1.5);c.arc(-30,-30,65,PI*1.1,PI*1.9);c.arc(60,-10,55,PI*1.3,PI*2.1);c.arc(110,20,30,PI*1.5,PI*.5);c.closePath();fs_(f,0);c.restore()}
function txt(s,x,y,sz,f='#fff',font='Anton',st=0,al='center'){c.font=`${font=='Inter'?'800 ':''}${sz}px ${font}`;c.textAlign=al;c.textBaseline='middle';if(st){c.lineWidth=st;c.strokeStyle=INK;c.lineJoin='round';c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)}
// ---- people: feet at x,y
function person(x,y,s,o,t){const {shirt='#ff8a3d',pants='#2f3f73',skin='#8d5636',hair='#241a18',style=0,arm=[.3,.3],arm2=[-.2,.2],leg=0,look=0,hat,brow=0,mouth=0,sit=0,flip=1}=o;c.save();c.translate(x,y);c.scale(s*flip,s);const br=S(t*2.4+x)*2;
 const limb=(x0,y0,a,b,l1,l2,w,f,end)=>{const x1=x0+S(a)*l1,y1=y0+C(a)*l1,x2=x1+S(a+b)*l2,y2=y1+C(a+b)*l2;ln([[x0,y0],[x1,y1],[x2,y2]],INK,w+9);ln([[x0,y0],[x1,y1],[x2,y2]],f,w);if(end)el(x2,y2,w*.62,w*.62,end,4);return[x2,y2]};
 const hy=sit?-78:-150;const sw=S(leg)*.55;
 if(sit){limb(14,hy,1.45,-1.45,78,78,28,pants);limb(-10,hy,1.35,-1.35,78,78,28,pants);sbox(62,-12,46,18,'#fff',8,4)}
 else{const f1=limb(-13,hy,sw,-Math.max(0,-sw)*1.1-.02,72,72,28,pants),f2=limb(13,hy,-sw,-Math.max(0,sw)*1.1-.02,72,72,28,pants);for(const f of[f1,f2])box(f[0]-14,f[1]-8,42,18,'#fff',8,4)}
 c.save();c.translate(0,br);limb(-26,hy-108,arm2[0],arm2[1],56,52,22,col(shirt,-.12),skin);
 c.beginPath();c.moveTo(-34,hy+6);c.lineTo(-38,hy-96);c.quadraticCurveTo(-34,hy-126,0,hy-126);c.quadraticCurveTo(34,hy-126,38,hy-96);c.lineTo(34,hy+6);c.closePath();fs_(shirt,5);
 box(-11,hy-146,22,28,skin,4,4);
 c.save();c.translate(0,hy-178);c.rotate(look*.12);if(style==1){el(0,-6,56,58,hair,5);for(const q of[-44,44])el(q,34,20,30,hair,5)}if(style==3)el(0,-52,26,22,hair,5);
 el(0,0,42,46,skin,5);el(-40,4,9,12,skin,4);
 if(style!=1){c.beginPath();c.moveTo(-43,-4);c.quadraticCurveTo(-48,-56,0,-56);c.quadraticCurveTo(48,-54,42,-8);c.quadraticCurveTo(20,-34,-20,-28);c.closePath();fs_(hair,5)}else{c.beginPath();c.moveTo(-42,-2);c.quadraticCurveTo(-40,-52,0,-52);c.quadraticCurveTo(42,-50,42,-2);c.quadraticCurveTo(24,-34,0,-34);c.quadraticCurveTo(-24,-32,-42,-2);c.closePath();fs_(hair,4)}
 if(hat){c.beginPath();c.arc(0,-22,46,PI,0);c.closePath();fs_(hat,5);box(-52,-28,112,13,hat,6,5)}
 const bl=(t*.31+x*.013)%1<.035;for(const q of[6,28]){if(bl)ln([[q-7,-4],[q+7,-4]],INK,5);else{el(q,-4,8,10,'#fff',3.5);el(q+2+look*2,-3,3.6,4.6,INK,0)}ln([[q-9,-20-brow*4],[q+8,-20+brow*5]],hair,5)}
 ln([[36,4],[44,12],[35,15]],INK,4);if(mouth>0){c.beginPath();c.ellipse(20,25,12,3+mouth*8,0,0,7);fs_('#7a2030',4)}else ln([[10,24],[20,mouth<0?20:28],[30,23]],INK,4.5);
 c.restore();const h=limb(26,hy-106,arm[0],arm[1],56,52,22,shirt,skin);c.restore();if(o.hold)o.hold(h[0],h[1]+br);c.restore()}
// ---- machines
const HP=(t,o)=>o; // helper slot
function rack(x,y,w,h,t,o){const {hot=0,on=1,rows=10,plates=0,seed=1}=o;c.fillStyle='rgba(20,20,50,.22)';c.fillRect(x+12,y+12,w,h);box(x,y,w,h,lerpc('#2b3150','#5a2436',hot*.5),10,7);const m=16,rh=(h-m*2)/rows;for(let i=0;i<rows;i++){const yy=y+m+i*rh;box(x+m,yy+3,w-m*2,rh-7,lerpc('#4a5480','#a83a34',hot),5,3.5);const n=4,cw=(w-m*2-24)/n;for(let j=0;j<n;j++){const q=on*(rnd(i*7+j+seed+Math.floor(t*(4+3*rnd(i+j))))>.35?1:.3);const X=x+m+12+j*cw+cw*.12,Y=yy+rh*.24,S_=Math.min(cw*.72,rh*.5);box(X,Y,cw*.72,rh*.46,on?lerpc(lerpc('#1f2740','#38e0ff',q),lerpc('#7a1a10','#ffb02e',q),hot):'#1a1e30',4,2.5)}}
 if(hot>.5&&on){c.save();c.globalCompositeOperation='lighter';c.globalAlpha=(hot-.5)*.35*(1+.25*S(t*8));c.fillStyle='#ff5a1f';c.fillRect(x,y,w,h);c.restore()}}
function fanTop(x,y,w,h,t,sp,o={}){c.beginPath();c.moveTo(x-w*.5,y);c.lineTo(x-w*.42,y-h*.62);c.lineTo(x+w*.42,y-h*.62);c.lineTo(x+w*.5,y);c.closePath();fs_('#7fa6c9',7);for(let i=1;i<6;i++){const u=i/6;ln([[x-w*mix(.5,.42,u)+8,y-h*.62*u],[x+w*mix(.5,.42,u)-8,y-h*.62*u]],'#5d84a8',7)}box(x-w*.46,y-h*.76,w*.92,h*.16,'#4d6f92',8,7);
 c.save();c.beginPath();c.moveTo(x-w*.34,y-h*.76);c.lineTo(x-w*.38,y-h);c.lineTo(x+w*.38,y-h);c.lineTo(x+w*.34,y-h*.76);c.closePath();fs_('#dfe9f2',7);c.clip();for(let k=0;k<4;k++){const a=t*sp+k*PI/2,ww=w*.33*C(a);c.beginPath();c.ellipse(x+ww*.5,y-h*.88,Math.abs(ww)*.5+2,h*.05,0,0,7);fs_(C(a)>0?'#ffb52e':'#e08a12',4)}c.restore();el(x,y-h*.88,w*.05,h*.055,'#26304f',5)}
function gen(x,y,t,on,o={}){const j=on*S(t*70+x)*2.5;c.fillStyle='rgba(20,20,50,.25)';c.fillRect(x-10,y-14,560,16);sbox(x+20,y-34,500,24,'#39405f',4,6);c.save();c.translate(j,j*.6);sbox(x,y-300,540,268,'#f2a31b',14,7);for(let i=0;i<7;i++)box(x+34+i*30,y-240,16,140,'#8a5a0c',4,3);box(x+280,y-250,220,170,'#2b3150',10,6);el(x+350,y-165,58,58,'#5a6488',6);for(let k=0;k<6;k++){const a=t*on*16+k*PI/3;P([[x+350,y-165],[x+350+C(a)*50,y-165+S(a)*50],[x+350+C(a+.45)*50,y-165+S(a+.45)*50]]);fs_('#c7d0ea',3)}for(let i=0;i<3;i++)box(x+430,y-225+i*46,50,28,on?(rnd(Math.floor(t*6)+i)>.3?'#5dff8f':'#1f7a44'):'#3a2230',5,4);
 box(x+70,y-380,46,84,'#4a5072',4,6);c.save();c.translate(x+70,y-382);c.rotate(-on*(.5+.25*S(t*22)));box(0,-10,50,12,'#2b3150',4,5);c.restore();c.restore();if(on>.3)for(let i=0;i<7;i++){const u=(t*.9+i/7)%1;puff(x+95+u*50+S(i*9)*18,y-400-u*230,18+u*46,'#6b6f86',(1-u)*.65*on)}}
function battery(x,y,w,h,lv,t,on){sbox(x,y,w,h,'#e9eef6',12,6);box(x+w*.35,y-16,w*.3,18,'#9aa5bd',4,5);const n=5;for(let i=0;i<n;i++){const f=(n-i)/n<=lv+.02;box(x+14,y+16+i*(h-28)/n,w-28,(h-28)/n-8,f?(lv<.3?'#ff5a4a':'#3ddc84'):'#c3ccdc',5,3.5)}if(on){c.save();c.globalCompositeOperation='lighter';c.globalAlpha=.16+.1*S(t*6+x);c.fillStyle='#4dffa0';c.fillRect(x-8,y-8,w+16,h+16);c.restore()}}
module.exports={W,H,INK,LIME,V,WD,S,C,PI,cl,mix,io,ou,bk,R,rnd,col,lerpc,P,fs_,box,sbox,el,ln,pipe,flow,chev,heat,flame,puff,cloud,txt,person,rack,fanTop,gen,battery,setc:x=>{c=x},createCanvas};
