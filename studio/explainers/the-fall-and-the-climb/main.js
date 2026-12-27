import * as T from 'three';
const W=1080,H=1920,S=.16;
const INK='#e8efe6',GREEN='#19e36b',GOLD='#f2b632',RED='#ff4b4b',DARK='#0B1426';
// Bitcoin: record high (Oct 6 2025), then CoinGecko prices Dec 28 2025 - Dec 5 2026 (every 3rd point), then the Dec 5 low. $ thousands
const P=[104,112,126.2,87.9,93.9,90.9,94.8,89.1,84.1,62.8,67.1,67.6,64.7,65.8,66.0,71.1,70.5,68.7,68.0,71.7,74.5,73.8,78.6,78.7,80.2,81.1,77.5,75.9,71.3,63.1,65.7,64.3,60.0,61.5,62.2,65.0,66.5,63.7,63.5,64.9,63.0,73.0,79.0,77.4,78.5,78.2,81.2,84.4,84.5,81.7,81.6,84.1,80.8,76.7,74.7,64.1,58.8,60.5,58.9,40.9];
const SPAN=17,PEAK=2; const px=i=>i<PEAK?-3+(i)*1.5:(i-PEAK)/(P.length-1-PEAK)*SPAN; const LOWX=SPAN,LOW=40.9*S,TOP=126.2*S;
const pts=P.map((v,i)=>[px(i),v*S]);
const lineY=x=>{if(x<=pts[0][0])return pts[0][1];if(x>=LOWX)return LOW;for(let i=1;i<pts.length;i++)if(x<=pts[i][0]){const a=pts[i-1],b=pts[i];return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])}return LOW};
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=x=>{x=clamp(x);return x*x*(3-2*x)},lerp=(a,b,k)=>a+(b-a)*k,seg=(t,a,b)=>clamp((t-a)/(b-a)),out=x=>1-Math.pow(1-clamp(x),3),back=x=>{x=clamp(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const uni={uB:{value:0}};
function mat(col,o={}){return new T.ShaderMaterial({uniforms:{uC:{value:new T.Color(col)},uB:uni.uB,uD:{value:o.dens||9},uDark:{value:o.dark??.16},uGlow:{value:o.glow||0}},side:o.side||T.FrontSide,
 vertexShader:`varying vec3 n;varying vec3 wp;varying float dz;void main(){n=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);wp=w.xyz;vec4 m=viewMatrix*w;dz=-m.z;gl_Position=projectionMatrix*m;}`,
 fragmentShader:`uniform vec3 uC;uniform float uB,uD,uDark,uGlow;varying vec3 n;varying vec3 wp;varying float dz;
 float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
 float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
 float ln(vec2 p,float a,float w){p+=vec2(ns(p*.018+uB),ns(p*.018+9.+uB))*7.;float d=dot(p,vec2(cos(a),sin(a)))/uD;return smoothstep(w+.14,w-.06,abs(fract(d)-.5)*2.);}
 void main(){vec3 N=normalize(n);float L=dot(N,normalize(vec3(.45,.8,.65)))*.5+.5;L=clamp(L+uGlow,0.,1.);vec2 p=gl_FragCoord.xy;
 float k=ln(p,.75,clamp(L*1.25-.12,.05,.98));if(L<.62)k*=.55+.45*ln(p,2.35,clamp(L*1.5,.1,.95));
 vec3 c=mix(uC*uDark,uC,k);float fog=smoothstep(58.,120.,dz);c=mix(c,vec3(.043,.078,.149),fog);gl_FragColor=vec4(c,1.);}`})}
const inkM=(w=.035,c=INK)=>new T.ShaderMaterial({side:T.BackSide,uniforms:{uB:uni.uB,uC:{value:new T.Color(c)}},vertexShader:`uniform float uB;varying float dz;void main(){vec4 m=modelViewMatrix*vec4(position,1.);dz=-m.z;vec3 nn=normalize(normalMatrix*normal);float j=1.+.35*sin(position.x*9.+position.y*7.+uB*5.);m.xyz+=nn*${w.toFixed(3)}*j*clamp(dz/11.,.35,2.6);gl_Position=projectionMatrix*m;}`,fragmentShader:`uniform vec3 uC;varying float dz;void main(){gl_FragColor=vec4(mix(uC,vec3(.043,.078,.149),smoothstep(60.,125.,dz)),1.);}`});
const scene=new T.Scene(),cam=new T.PerspectiveCamera(42,W/H,.1,300);
const gl=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});gl.setSize(W,H,false);gl.outputColorSpace=T.LinearSRGBColorSpace;T.ColorManagement.enabled=false;gl.setClearColor(0x000000,0);
const mesh=(g,m,ink=.035,par=scene)=>{const o=new T.Mesh(g,m);par.add(o);if(ink){const b=new T.Mesh(g,inkM(ink));o.add(b)}return o};
const box=(w,h,d)=>new T.BoxGeometry(w,h,d);
// ---- world A: the cliff
const A=new T.Group();scene.add(A);
const sh=new T.Shape();sh.moveTo(-14,-6);sh.lineTo(-14,pts[0][1]-1.2);sh.lineTo(-7,pts[0][1]-.6);pts.forEach(p=>sh.lineTo(p[0],p[1]));sh.lineTo(LOWX+22,LOW);sh.lineTo(LOWX+22,-6);
const cliff=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:5,bevelEnabled:false}),mat('#3c6a50',{dens:11,dark:.2}));cliff.position.z=-5;A.add(cliff);
// green track along the price line
const tr=[];{const all=[[-14,pts[0][1]-1.2],[-7,pts[0][1]-.6],...pts,[LOWX+22,LOW]];for(let i=1;i<all.length;i++){const a=all[i-1],b=all[i],dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy);const m=mesh(box(L+.08,.16,.34),mat(GREEN,{glow:.35}),.02,A);m.position.set((a[0]+b[0])/2,(a[1]+b[1])/2+.02,.05);m.rotation.z=Math.atan2(dy,dx);tr.push(m)}}
// old-high dashed line + ladder
const dash=new T.Group();A.add(dash);for(let i=0;i<34;i++){const m=mesh(box(.62,.09,.09),mat(GOLD,{glow:.5}),0,dash);m.position.set(1+i*1.05,TOP,.1)}
const LX=LOWX+3.2,rungs=[];const lad=new T.Group();A.add(lad);const railM=mat(GOLD,{glow:.25});const railG=box(.13,1,.13);railG.translate(0,.5,0);const rl=mesh(railG,railM,.02,lad),rr=mesh(railG,railM,.02,lad);rl.position.set(LX-.5,LOW,.0);rr.position.set(LX+.5,LOW,.0);
for(let i=0;i<34;i++){const m=mesh(box(1,.1,.1),railM,.015,lad);m.position.set(LX,LOW+.3+i*.41,0);rungs.push(m)}
const setLad=h=>{lad.visible=h>.05;rl.scale.y=rr.scale.y=Math.max(.01,h);rungs.forEach(r=>r.visible=r.position.y<LOW+h-.05)};
// measuring bars
const downB=mesh((g=>{g.translate(0,-.5,0);return g})(box(.42,1,.3)),mat(RED,{glow:.4}),.025,A),upB=mesh((g=>{g.translate(0,.5,0);return g})(box(.42,1,.3)),mat(GREEN,{glow:.4}),.025,A);
// ---- the man
const man=new T.Group();scene.add(man);const mg=mat(GOLD,{glow:.12,dens:7}),mc=mat('#f4f1e6',{glow:.2,dens:7});
const body=mesh(new T.CapsuleGeometry(.24,.36,6,16),mg,.028,man);body.position.y=.78;const head=mesh(new T.SphereGeometry(.23,20,16),mc,.028,man);head.position.y=1.38;
const eye=[-1,1].map(s=>{const e=new T.Mesh(new T.SphereGeometry(.034,8,8),new T.MeshBasicMaterial({color:0x0a0a0a}));head.add(e);e.position.set(s*.08,.03,.215);return e});
const limb=(x,y,l,m)=>{const g=new T.Group();g.position.set(x,y,0);const c=new T.CapsuleGeometry(.075,l,4,10);c.translate(0,-l/2-.03,0);mesh(c,m,.022,g);man.add(g);return g};
const aL=limb(-.27,1.0,.36,mc),aR=limb(.27,1.0,.36,mc),lL=limb(-.12,.5,.34,mg),lR=limb(.12,.5,.34,mg);
const pose=(arm,leg,rot=0,ry=0)=>{aL.rotation.z=-arm;aR.rotation.z=arm;lL.rotation.x=leg;lR.rotation.x=-leg;aL.rotation.x=-leg*.8;aR.rotation.x=leg*.8;man.rotation.set(0,ry,rot)};
// ---- world B: coin tower
const Bg=new T.Group();Bg.position.set(0,-200,0);scene.add(Bg);const coins=[];const cg=new T.CylinderGeometry(1.25,1.25,.07,30),cm=mat(GOLD,{glow:.18,dens:8}),cg2=mat(GREEN,{glow:.25,dens:8});
for(let i=0;i<100;i++){const m=mesh(cg,cm,.012,Bg);m.position.y=i*.1;coins.push(m)}
const floorB=mesh(box(60,.3,16),mat('#3c6a50',{dens:11}),.03,Bg);floorB.position.set(0,-.21,-2);
const ringB=new T.Group();Bg.add(ringB);for(let i=0;i<26;i++){const m=mesh(box(.2,.05,.05),mat(GOLD,{glow:.6}),0,ringB);const a=i/26*6.283;m.position.set(Math.cos(a)*1.5,10,Math.sin(a)*1.5);m.rotation.y=-a+1.57}
// ---- world C: three holes
const Cg=new T.Group();Cg.position.set(0,-500,0);scene.add(Cg);const flC=mesh(box(60,.3,8),mat('#3c6a50',{dens:11}),.03,Cg);flC.position.y=-.15;
const bars=[[10,11],[50,100],[90,900]].map(([d,u],i)=>{const x=(i-1)*3.1;const a=mesh((g=>{g.translate(0,.5,0);return g})(box(.95,1,.9)),mat(RED,{glow:.25}),.03,Cg),b=mesh((g=>{g.translate(0,.5,0);return g})(box(.95,1,.9)),mat(GREEN,{glow:.25}),.03,Cg);a.position.set(x-.55,0,0);b.position.set(x+.55,0,0);return{a,b,d,u,x}});
// ---- 2D layer
const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');let words=[],face;
window.setup=async w=>{words=w;const f=[new FontFace('Anton','url(anton.woff2)'),new FontFace('InterX','url(inter.woff2)')];for(const x of f){await x.load();document.fonts.add(x)}face=new Image();face.src='roland.jpg';await face.decode();
 chunks=[];let cur=[];words.forEach((x,i)=>{cur.push(i);const e=/[.?]$/.test(x[1])||/[,:]$/.test(x[1])&&cur.length>1;if(e||cur.length>=5||cur.length>=4&&!/[.?,:]$/.test((words[i+1]||[0,''])[1])){chunks.push(cur);cur=[]}});if(cur.length)chunks.push(cur)};let chunks=[];
function txt(s,x,y,sz,col,o={}){g.font=`${o.f==='A'?'':'800 '}${sz}px ${o.f==='A'?'Anton':'InterX'}`;const mw=o.mw||960;let w=g.measureText(s).width;if(w>mw){sz*=mw/w;g.font=`${o.f==='A'?'':'800 '}${sz}px ${o.f==='A'?'Anton':'InterX'}`}g.textAlign=o.al||'center';g.textBaseline='middle';g.lineJoin='round';g.strokeStyle='rgba(5,9,7,.92)';g.lineWidth=sz*.2;g.strokeText(s,x,y);g.fillStyle=col;g.fillText(s,x,y);return sz}
function pop(t,a,b,fn){if(t<a||t>b)return;const k=back((t-a)/.3),o=1-seg(t,b-.15,b);g.save();g.globalAlpha=clamp((t-a)/.12)*o;fn(k);g.restore()}
const H1=(t,a,b,s,col=INK,y=330,sz=104,f)=>pop(t,a,b,k=>{g.translate(W/2,y);g.scale(.8+.2*k,.8+.2*k);txt(s,0,0,sz,col,{f})});
function v3(x,y,z){return new T.Vector3(x,y,z)}function proj(x,y,z){const p=v3(x,y,z).project(cam);return[(p.x+1)/2*W,(1-p.y)/2*H]}
const tag=(t,a,b,x,y,z,s,col,sz=54,dx=0,dy=0)=>pop(t,a,b,k=>{const p=proj(x,y,z);g.translate(p[0]+dx,p[1]+dy);g.scale(k,k);txt(s,0,0,sz,col,{mw:700})});
// camera keys: t, pos, target
const K=[[0,[-3.2,TOP+3,8.6],[.35,TOP+1.0,0]],[.45,[-2.6,TOP+2.6,8.4],[.6,TOP+.9,0]],[2.45,[LOWX+1.5,LOW+3.4,9.5],[LOWX+.2,LOW+1.2,0]],[3.3,[LOWX+3,LOW+1.4,8],[LOWX+.3,LOW+1.5,0]],[5.5,[LOWX+6.5,LOW+.9,17],[LOWX-1.6,LOW+5.6,-.5]],
[7.2,[8.6,14.5,56],[8.6,11.6,0]],[13.4,[8,14,53],[8.4,11.6,0]],[17.1,[9.2,12.8,50],[9,11.4,0]],[18.4,[LOWX+1.8,LOW+5,19],[LOWX+1.8,LOW+4.2,0]],[20.8,[LOWX+1.9,LOW+4.6,17],[LOWX+2.6,LOW+4,0]],[23.1,[LOWX+2.6,LOW+4.6,11],[LX,LOW+5.2,0]],[24.2,[LOWX-1.5,LOW+10,35],[LOWX+1,LOW+9.9,0]],[25.2,[LOWX-1.6,LOW+10,33.5],[LOWX+1,LOW+9.9,0]],
[25.21,[5,-189.5,24],[0,-192.6,0]],[27.8,[3,-190.5,27],[0,-192.6,0]],[31,[-3,-191.5,25],[0,-193.4,0]],[35.9,[-1.5,-192,23],[0,-194.2,0]],
[35.91,[LOWX-2,13,43],[LOWX-2,12.4,0]],[39.6,[LOWX-2,12.8,39.5],[LOWX-1.8,12.2,0]],[39.61,[-3.1,-497,12.5],[-3.1,-498.2,0]],[41.5,[-3.1,-497,12],[-3.1,-498.2,0]],[42.1,[0,-496.6,13],[0,-498,0]],[43.4,[0,-496.4,13],[0,-498,0]],[43.9,[2.9,-496.4,15],[2.6,-497.8,0]],[45,[.8,-491.5,43],[.4,-493.2,0]],[45.8,[.8,-491.3,44],[.4,-493,0]],
[45.81,[LOWX+6.5,LOW+3,10],[LOWX+3.6,LOW+1.5,0]],[49.5,[LOWX+5.6,LOW+2.6,8.8],[LOWX+3.8,LOW+1.5,0]],[49.51,[4.6,TOP+4.6,9.5],[.6,TOP+.9,0]],[53.2,[-3.2,TOP+3,8.6],[.35,TOP+1.0,0]],[60,[-3.2,TOP+3,8.6],[.35,TOP+1.0,0]]];
function camAt(t){let i=1;while(i<K.length-1&&t>K[i][0])i++;const a=K[i-1],b=K[i],k=ss(seg(t,a[0],b[0]));cam.position.set(...a[1].map((v,j)=>lerp(v,b[1][j],k)));let q=a[2].map((v,j)=>lerp(v,b[2][j],k));if(t>.42&&t<2.95){const u=seg(t,.42,2.45),x=LOWX*Math.pow(u,1.25),y=lineY(x),e=ss(seg(t,.42,.75))*(1-ss(seg(t,2.4,2.95)));const sm=[-.35,-.15,0,.15,.35].reduce((m,d)=>m+lineY(x+d),0)/5;q=q.map((v,j)=>lerp(v,[x+.3,sm-.1,0][j],e));cam.position.lerp(v3(x+2.5,sm+3.2,10.5),e)}cam.lookAt(...q)}
window.END=59.4;
window.draw=t=>{uni.uB.value=Math.floor(t*8)*1.7;const ta=Math.floor(t*12)/12;camAt(t);
 dash.visible=t>8.1&&t<45||t>46;setLad(t<17.3?0:t<23.15?4.45*out(seg(t,17.6,19.6)):t<25.2?lerp(4.45,TOP-LOW,out(seg(t,23.15,24.0))):t<45.8?TOP-LOW:0);downB.visible=t>35.9&&t<39.6;upB.visible=t>37.5&&t<39.6;
 lad.visible=lad.visible&&!(t>35.9);
 downB.position.set(LOWX-6.2,TOP,1);downB.scale.y=Math.max(.01,(TOP-LOW)*out(seg(t,36.0,37.0)));upB.position.set(LOWX+1.2,LOW,1);upB.scale.y=Math.max(.01,(TOP-LOW)*out(seg(t,37.7,38.8)));
 // man
 man.visible=true;man.scale.setScalar(1);eye.forEach(e=>e.scale.setScalar(1));
 if(t<.42){man.position.set(.0,TOP+.1,.05);pose(2.2+.5*Math.sin(ta*26),.1,-.12*Math.sin(ta*20),.5)}
 else if(t<2.45){const k=seg(t,.42,2.45),x=LOWX*Math.pow(k,1.25);const hop=Math.abs(Math.sin(k*15))*.55*(1-k);man.position.set(x,lineY(x)+.12+hop,.1);pose(2.7+.4*Math.sin(ta*30),.9*Math.sin(ta*24),-k*18.85,.5)}
 else if(t<5.65){man.position.set(LOWX+.5,LOW+.08,.1);const up=seg(t,2.45,3.1);pose(.25+.1*Math.sin(ta*5),0,-1.45*(1-back(up)),t<3.6?.3:-1.1);head.rotation.x=-.5*seg(t,3.5,4.2)}
 else if(t<17.25){man.position.set(LOWX+.6,LOW+.08,.1);man.scale.setScalar(1.9);pose(.3,0,0,0)}
 else if(t<25.2){const h=t<23.2?4.1*ss(seg(t,18,20.2)):4.1;man.position.set(LX,LOW+.05+h,.28);const mv=t<20.2&&t>18?1:0;pose(2.6+.35*mv*Math.sin(ta*18),.5*mv*Math.sin(ta*18),0,t>20.4&&t<23.2?0:Math.PI*(t<20.4?1:.0))}
 else if(t<35.9){const n=count(t);man.position.set(0,-200+n*.1-.02+.12*Math.abs(Math.sin(ta*9))*(t>28&&t<29.4||t>30.9&&t<33?1:0),0);pose(t>28&&t<29.4?2.7:.35,0,0,.2)}
 else if(t<39.6){man.position.set(LOWX+3,LOW+.08,.1);man.scale.setScalar(1.7);pose(.4,0,0,-.2)}
 else if(t<45.8)man.visible=false;
 else if(t<49.5){const x=LOWX+2.2+1.6*seg(t,46.8,49.5);man.position.set(x,LOW+.08,.1);pose(.3,.55*Math.sin(ta*8)*(t>46.8?1:0),0,1.1)}
 else{man.position.set(.0,TOP+.1,.05);pose(.35+(t>51.4?1.6*back(seg(t,51.5,52)):0),.0,t>51.5?-.1*Math.sin(ta*10):0,.5)}
 if(t>5.65)head.rotation.x=t>51&&t<53?.5:0;
 // coins
 const n=count(t);coins.forEach((m,i)=>{const dead=t>=27.95&&i>=32&&i<100;m.children[0].visible=m.visible=true;if(t<27.4){m.visible=i<100*out(seg(t,25.25,26.9));m.position.set(0,i*.1,0);m.rotation.set(0,0,0);m.material=cm}
  else if(i<32){m.position.set(0,i*.1,0);m.rotation.set(0,0,0);m.material=cm}
  else if(t<30.8){const u=t-28.05-(99-i)*.006;if(u>0){const a=i*2.4;m.position.set(Math.cos(a)*u*7,i*.1+3*u-9*u*u,Math.sin(a)*u*5);m.rotation.set(u*5,0,u*7);m.visible=m.position.y>-.3}else{m.position.set(0,i*.1,0)}}
  else{m.rotation.set(0,0,0);m.position.set(0,i*.1,0);m.material=cg2;m.visible=i<n}});ringB.visible=t>30.4;
 bars.forEach((b,i)=>{const t0=[39.7,41.7,43.6][i],u0=[40.75,42.55,44.55][i],q=.0165;b.a.scale.y=Math.max(.01,b.d*q*out(seg(t,t0,t0+.4)));b.b.scale.y=Math.max(.01,b.u*q*out(seg(t,u0,u0+(i==2?.8:.4))));b.a.visible=t>t0;b.b.visible=t>u0});
 gl.render(scene,cam);g.globalAlpha=1;{const b=g.createLinearGradient(0,0,0,H);b.addColorStop(0,'#080e1e');b.addColorStop(.42,'#12264a');b.addColorStop(.72,'#0f3a3a');b.addColorStop(1,'#080e1e');g.fillStyle=b;g.fillRect(0,0,W,H);const q=g.createRadialGradient(W*.72,H*.3,40,W*.72,H*.3,900);q.addColorStop(0,'rgba(60,120,220,.34)');q.addColorStop(1,'rgba(60,120,220,0)');g.fillStyle=q;g.fillRect(0,0,W,H);g.strokeStyle='rgba(255,255,255,.045)';g.lineWidth=1;g.beginPath();for(let x=0;x<W;x+=60){g.moveTo(x+.5,0);g.lineTo(x+.5,H)}for(let y=0;y<H;y+=60){g.moveTo(0,y+.5);g.lineTo(W,y+.5)}g.stroke()}
 g.drawImage(gl.domElement,0,0);
 if(window.CLEAN)return;
 // vignette + ruled paper hint
 const vg=g.createRadialGradient(W/2,H*.46,500,W/2,H*.46,1250);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(4,8,18,.5)');g.fillStyle=vg;g.fillRect(0,0,W,H);
 // headlines
 if(t<2.9){const pc=Math.round(68*seg(t,.42,2.3));pop(t,0,2.95,k=>{g.translate(W/2,360);txt(t<.42?'WATCH HIM FALL':'−'+pc+'%',0,0,t<.42?130:250,t<.42?INK:RED,{f:'A'})})}
 H1(t,3.0,5.6,'NOW CLIMB BACK.',GREEN,340,130,'A');
 H1(t,5.9,8.2,'THIS CLIFF IS REAL.',INK,330,112,'A');
 pop(t,7.3,17.1,k=>{g.translate(W/2,t<8.2?505:310);txt('BITCOIN',0,0,150*k,GOLD,{f:'A'})});
 tag(t,10.8,17.1,1,TOP,0,'$126,000',GREEN,76,70,-120);tag(t,8.4,17.1,1,TOP,0,'Oct 2025',INK,42,70,-55);
 tag(t,15.4,17.1,LOWX,LOW,0,'$41,000',RED,76,-70,170);tag(t,13.8,17.1,LOWX,LOW,0,'Dec 2026',INK,42,-70,100);
 if(t>10.8&&t<17.1)txt('Record $126,200 (6 Oct 2025). Low $40,876 (5 Dec 2026). Prices: CoinGecko, FA-mag',W/2,1735,25,'#9db3a6');
 H1(t,17.4,20.8,'+68% SHOULD DO IT?',INK,330,120,'A');tag(t,20.0,23.1,LX,LOW+4.45,0,'+68%',GOLD,72,190,-10);tag(t,20.3,23.1,LX,TOP,0,'old high',GOLD,40,-150,-34);
 H1(t,20.95,23.1,'TAKE A GUESS.',GREEN,330,150,'A');
 pop(t,23.6,25.2,k=>{g.translate(W/2,400);g.scale(k,k);txt('+209%',0,0,330,GREEN,{f:'A'})});if(t>23.6&&t<25.2)txt('$40,876 → $126,200',W/2,600,46,INK);
 pop(t,25.4,30.7,k=>{g.translate(W/2,310);txt(String(Math.round(n)),0,0,250,t>28?RED:GOLD,{f:'A'});txt('COINS',0,155,50,INK)});
 pop(t,30.75,35.8,k=>{g.translate(W/2,310);txt(String(Math.round(n)),0,0,250,GREEN,{f:'A'});txt(t<33?'+68%':'NOT 100',0,155,54,t<33?GREEN:INK)});
 tag(t,33.2,35.8,1.5,-190,0,'100',GOLD,60,90,0);
 H1(t,36.0,37.6,'FALL: FROM THE TOP',RED,320,112,'A');H1(t,37.6,39.55,'CLIMB: FROM THE BOTTOM',GREEN,320,112,'A');
 tag(t,36.9,39.55,LOWX-6.2,(TOP+LOW)/2,1,'−68%',RED,74,-130,0);tag(t,38.6,39.55,LOWX+1.2,(TOP+LOW)/2,1,'+209%',GREEN,74,160,0);
 bars.forEach((b,i)=>{const t0=[39.7,41.7,43.6][i],u0=[40.75,42.55,44.55][i],s=t>43.5?.8:1;tag(t,t0,44.5,b.x-.55,-500,.6,'−'+b.d+'%',RED,50*s,-14,60);tag(t,u0,45.75,b.x+.55,-500+b.b.scale.y,.6,'+'+b.u+'%',GREEN,(i==2?80:54)*s,14,-50)});
 H1(t,39.7,45.75,'DEEPER HOLE, LONGER LADDER',INK,300,92,'A');
 H1(t,46.0,49.45,'HONEST PART',GOLD,320,130,'A');[0,1,2].forEach(i=>tag(t,47+i*.35,49.45,LOWX+3.5+i*.75,LOW+2.3+i*.4,0,'?',INK,120-i*18));
 H1(t,49.7,53.25,t<51.5?'NOT “HOW HIGH?”':'“HOW FAR CAN I FALL?”',t<51.5?INK:RED,330,128,'A');
 // closing frame
 if(t>53.15){const k=ss(seg(t,53.15,53.45));g.globalAlpha=k*.93;g.fillStyle=DARK;g.fillRect(0,0,W,H);g.globalAlpha=k;const r=230*(.9+.1*back(seg(t,53.2,53.6)));g.save();g.beginPath();g.arc(W/2,520,r,0,7);g.clip();g.drawImage(face,W/2-r,520-r,2*r,2*r);g.restore();g.lineWidth=10;g.strokeStyle=GREEN;g.beginPath();g.arc(W/2,520,r+8,0,7);g.stroke();
  txt('ROLAND DIVINE | GEN 12',W/2,825,48,GOLD);
  pop(t,53.55,99,q=>{g.translate(W/2,965);const u=(1+.03*Math.sin(t*6))*(.8+.2*q);g.scale(u,u);g.fillStyle=GREEN;g.beginPath();g.roundRect(-430,-85,860,170,85);g.fill();g.font='70px Anton';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#06130c';g.fillText('FOLLOW FOR THE NEXT STORY',0,4)});
  pop(t,55.2,99,q=>{g.translate(W/2,1165);g.scale(.8+.2*q,.8+.2*q);txt('SEND THIS TO ONE PERSON',0,0,88,INK,{f:'A'});txt('WAITING TO GET BACK',0,104,88,GOLD,{f:'A'})});
  txt('Crypto or stocks: which fell harder on you?',W/2,1395,40,INK);txt('Education, not financial advice · AI-generated visuals and voice',W/2,1690,27,'#9db3a6');g.globalAlpha=1}
 else txt('Education, not financial advice · AI-made animation',W/2,1690,25,'#9db3a6');
 // captions
 const ch=chunks.find((q,i)=>t>=words[q[0]][0]-.04&&(i==chunks.length-1||t<words[chunks[i+1][0]][0]-.04));
 if(ch&&(t<53.25||t>53.55&&t<58.6)){const sz=66;g.font=`800 ${sz}px InterX`;const sp=20,ws=ch.map(i=>g.measureText(words[i][1]).width),tw=ws.reduce((a,b)=>a+b,0)+sp*(ch.length-1),k=Math.min(1,900/tw);g.save();g.translate(W/2,1545);g.scale(k,k);let x=-tw/2;g.fillStyle='rgba(5,9,7,.72)';g.beginPath();g.roundRect(-tw/2-34,-62,tw+68,124,26);g.fill();ch.forEach((i,j)=>{const on=t>=words[i][0]-.03;txt(words[i][1],x+ws[j]/2,0,sz,on&&(j==ch.length-1||t<words[ch[j+1]][0]-.03)?GREEN:INK,{mw:2000});x+=ws[j]+sp});g.restore()}
};
function count(t){return t<27.4?100*out(seg(t,25.25,26.9)):t<30.8?lerp(100,32,out(seg(t,28.05,29.1))):lerp(32,54,ss(seg(t,31.0,32.9)))}
window.grab=t=>{draw(t);return c.toDataURL('image/jpeg',.93)};
