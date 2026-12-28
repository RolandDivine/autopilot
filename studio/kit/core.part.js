import * as T from 'three';import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const W=1080,H=1920;const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sg=(t,a,b)=>cl((t-a)/(b-a)),ss=x=>{x=cl(x);return x*x*(3-2*x)},lp=(a,b,k)=>a+(b-a)*k,out=x=>1-Math.pow(1-cl(x),3),bk=x=>{x=cl(x);const k=1.9;return 1+(k+1)*Math.pow(x-1,3)+k*Math.pow(x-1,2)},rnd=i=>{const x=Math.sin(i*127.1)*43758.5453;return x-Math.floor(x)};
T.ColorManagement.enabled=false;const gl=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});gl.setSize(W,H,false);gl.outputColorSpace=T.LinearSRGBColorSpace;gl.setClearColor(0,0);
const U={uG:{value:0},uF:{value:new T.Color('#88ccff')},uN:{value:40},uX:{value:120}};
const INS='mat4 I=mat4(1.);\n#ifdef USE_INSTANCING\nI=instanceMatrix;\n#endif\n';
const mat=(c,o={})=>new T.ShaderMaterial({transparent:!!o.tr,side:o.side||T.FrontSide,uniforms:{...U,uC:{value:new T.Color(c)},uS:{value:o.spec??.5},uE:{value:o.glow||0}},vertexShader:`varying vec3 n,v,c;varying float dz;void main(){${INS}
#ifdef USE_INSTANCING_COLOR
c=instanceColor;
#else
c=vec3(1.);
#endif
n=normalize(mat3(modelMatrix)*mat3(I)*normal);vec4 w=modelMatrix*I*vec4(position,1.);v=normalize(cameraPosition-w.xyz);vec4 m=viewMatrix*w;dz=-m.z;gl_Position=projectionMatrix*m;}`,
fragmentShader:`uniform vec3 uC,uF;uniform float uG,uN,uX,uS,uE;varying vec3 n,v,c;varying float dz;void main(){vec3 N=normalize(n),L=normalize(vec3(.35,.85,.75));vec3 b=uC*c;float d=dot(N,L);float k=smoothstep(-.12,.02,d)*.5+smoothstep(.42,.56,d)*.5;vec3 sh=b*b*.55+b*.22+vec3(.05,.0,.10);vec3 r=mix(sh,b*1.04+.02,k);r+=pow(max(0.,dot(N,normalize(L+v))),46.)*uS;r+=pow(1.-max(0.,dot(N,v)),3.)*.38*(uF*.6+.4)*(.4+.6*k);r=mix(r,b*1.15,uE);r=mix(r,uF,smoothstep(uN,uX,dz)*.92);float g=dot(r,vec3(.3,.59,.11));r=mix(r,vec3(g)*vec3(.82,.86,1.),uG);gl_FragColor=vec4(r,1.);}`});
const inkM=w=>new T.ShaderMaterial({side:T.BackSide,uniforms:U,vertexShader:`varying float dz;void main(){${INS}vec4 m=modelViewMatrix*I*vec4(position,1.);dz=-m.z;m.xyz+=normalize(normalMatrix*mat3(I)*normal)*${w.toFixed(3)}*clamp(dz/10.,.4,3.);gl_Position=projectionMatrix*m;}`,fragmentShader:`uniform vec3 uF;uniform float uN,uX;varying float dz;void main(){gl_FragColor=vec4(mix(vec3(.10,.04,.20),uF,smoothstep(uN,uX,dz)*.92),1.);}`});
const INK=inkM(.022);const scene=new T.Scene(),cam=new T.PerspectiveCamera(42,W/H,.1,500);
const mesh=(g,m,par=scene,ink=1)=>{const o=new T.Mesh(g,m);par.add(o);if(ink)o.add(new T.Mesh(g,INK));return o};
const box=(a,b,c)=>new T.BoxGeometry(a,b,c),sph=r=>new T.SphereGeometry(r,20,14),cap=(r,l)=>new T.CapsuleGeometry(r,l,6,14);
