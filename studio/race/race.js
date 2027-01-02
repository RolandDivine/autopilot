// ranking race: node race.js still 0,5 | go    data: {code:{year:value}}
const {createCanvas,GlobalFonts}=require('../node_modules/@napi-rs/canvas');const fs=require('fs'),{spawn}=require('child_process');
GlobalFonts.registerFromPath('../anton.ttf','Anton');GlobalFonts.registerFromPath('../inter.ttf','Inter');GlobalFonts.registerFromPath('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf','Emoji');
const W=1080,H=1920,Y0=2000,Y1=2025,N=7,LIME='#C6FF3D',D=JSON.parse(fs.readFileSync('af.json'));
const NM={NG:'Nigeria',ZA:'South Africa',EG:'Egypt',DZ:'Algeria',MA:'Morocco',KE:'Kenya',ET:'Ethiopia',GH:'Ghana',CI:"Côte d'Ivoire",TZ:'Tanzania',AO:'Angola',LY:'Libya',SD:'Sudan',TN:'Tunisia',CD:'DR Congo',UG:'Uganda',CM:'Cameroon',ZW:'Zimbabwe',SN:'Senegal',ZM:'Zambia',GA:'Gabon',BW:'Botswana',MZ:'Mozambique'};
const COL={NG:'#1fbf6b',ZA:'#ffb52e',EG:'#e2453c',DZ:'#38b6a5',MA:'#c0394a',KE:'#8d5636',ET:'#d9c52b',GH:'#7a8cff',CI:'#ff8a3d',AO:'#c25a9e',LY:'#5a8bff',SD:'#9a8cff',TN:'#ff7a8a',CD:'#4fb0ff'};
const flag=k=>[...k].map(c=>String.fromCodePoint(0x1F1E6+c.charCodeAt(0)-65)).join('');
// pace: seconds per year, slower where it matters
const pace=y=>y>=2022?1.9:y>=2018?1.15:y<2006?.72:.88;const T=[0];for(let y=Y0;y<Y1;y++)T.push(T[T.length-1]+pace(y));const LEAD=.3,RUN=T[T.length-1],DUR=LEAD+RUN+4.2;
const yr=t=>{t-=LEAD;if(t<=0)return Y0;if(t>=RUN)return Y1;let i=0;while(T[i+1]<t)i++;return Y0+i+(t-T[i])/(T[i+1]-T[i])};
const val=(k,y)=>{const a=Math.floor(y),b=Math.min(Y1,a+1),u=y-a,g=D[k];return (g[a]||0)*(1-u)+(g[b]||0)*u};
const ks=Object.keys(D);const P={};let F0=-1;
const cv=createCanvas(W,H),c=cv.getContext('2d');
const txt=(s,x,y,z,f,font='Anton',al='left',o=0)=>{c.font=`${font=='Inter'?'800 ':''}${z}px ${font}`;c.textAlign=al;c.textBaseline='middle';if(o){c.lineJoin='round';c.lineWidth=o;c.strokeStyle='#0b1020';c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)};
const rr=(x,y,w,h,r,f)=>{c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=f;c.fill()};
const NOTE=[[2000,2005.2,'WATCH THE GREEN BAR'],[2014,2016,'NIGERIA PULLS AHEAD'],[2019.2,2021.4,'NIGERIA: NUMBER 1'],[2023.1,2024,'THE NAIRA FALLS'],[2024.02,2025,'FIRST TO FOURTH']];
function step(t){const y=yr(t);const o=ks.map(k=>[k,val(k,y)]).sort((a,b)=>b[1]-a[1]);o.forEach(([k,v],i)=>{const q=P[k]=P[k]||{p:i};const s=i;q.p+=(s-q.p)*(F0<0?1:.14);q.v=v;q.r=i});F0++}
function draw(t){const y=yr(t),Yi=Math.min(Y1,Math.round(y));const G=c.createLinearGradient(0,0,0,H);G.addColorStop(0,'#141a3c');G.addColorStop(1,'#0b1020');c.fillStyle=G;c.fillRect(0,0,W,H);
 txt("AFRICA'S BIGGEST ECONOMIES",W/2,250,84,'#fff','Anton','center');txt('2000 TO 2025',W/2,346,72,LIME,'Anton','center');
 const mx=Math.max(...ks.map(k=>P[k].v)),X=70,BW=W-140,top=450,h=118,g=20;
 for(const k of ks.filter(k=>P[k].p<N+.6).sort((a,b)=>P[b].p-P[a].p)){const q=P[k],yy=top+q.p*(h+g),al=Math.max(0,Math.min(1,(N-.35-q.p)*3));c.globalAlpha=al;const w=Math.max(190,(BW-215)*q.v/mx);rr(X,yy,w,h,18,COL[k]||'#7f8db4');if(k=='NG'){c.lineWidth=7;c.strokeStyle='#eaffd0';c.stroke()}
  c.font='74px Emoji';c.textAlign='left';c.textBaseline='middle';c.fillText(flag(k),X+18,yy+h/2+4);const nm=NM[k];c.font='800 46px Inter';const nw=c.measureText(nm).width,ins=w>nw+150;
  const vs='$'+Math.round(q.v)+'B';if(ins){txt(nm,X+122,yy+h/2,46,'#fff','Inter','left',9);txt(vs,X+w+18,yy+h/2,60,'#fff','Anton')}else{txt(nm,X+w+18,yy+h/2-22,40,'#fff','Inter');txt(vs,X+w+18,yy+h/2+28,44,'#dfe6ff','Anton')}c.globalAlpha=1}
 txt(String(Yi),W-70,1590,190,'rgba(255,255,255,.92)','Anton','right');
 const n=NOTE.find(q=>y>=q[0]&&y<q[1]);const end=t>LEAD+RUN+.5;if(n&&!end&&t>.0){c.font='62px Anton';const w=c.measureText(n[2]).width+70;rr(70,1535,w,110,24,LIME);txt(n[2],105,1592,62,'#0b1020')}
 if(end){const u=Math.min(1,(t-LEAD-RUN-.5)/.3);c.globalAlpha=u;rr(70,1490,540,170,28,LIME);txt("WHO'S NUMBER 1",340,1540,62,'#0b1020','Anton','center');txt('IN 2030?',340,1612,62,'#0b1020','Anton','center');c.globalAlpha=1}
 txt('GDP in US dollars. Source: World Bank, December 2026.',70,1715,31,'#b9c2e6','Inter');txt("Nigeria's figures were recalculated from 2019.  @RolandDivine2",70,1760,31,'#b9c2e6','Inter')}
const m=process.argv[2],fps=30;module.exports={};
if(m=='info')console.log(JSON.stringify({DUR,marks:NOTE.map(n=>{let i=n[0]-Y0;const a=Math.floor(i);return LEAD+T[a]+(i-a)*pace(Y0+a)}),end:LEAD+RUN+.5}));
else if(m=='still'){const want=process.argv[3].split(',').map(x=>Math.round(x*fps));const mxf=Math.max(...want);for(let i=0;i<=mxf;i++){step(i/fps);if(want.includes(i)){draw(i/fps);fs.writeFileSync(`st_${i}.jpg`,cv.toBuffer('image/jpeg',88))}}}
else(async()=>{const nf=Math.floor(DUR*fps);const ff=spawn('ffmpeg',['-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','v.mp4'],{stdio:['pipe','inherit','inherit']});for(let i=0;i<nf;i++){step(i/fps);draw(i/fps);const d=Buffer.from(c.getImageData(0,0,W,H).data.buffer);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r))})();
