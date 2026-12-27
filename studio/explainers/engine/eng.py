s=open('/home/claude/giants/v2/index.html').read()
i=s.index("// image shots");j=s.index("let IM={}")
s=s[:i]+s[j:]
s=s.replace("<!doctype html><meta charset=utf-8>","<!doctype html><meta charset=utf-8><script src='cfg.js'></script>").replace("'use strict'","")
s=s.replace("window.setup=async w=>{words=w;","const {S,END,PILL,SRC,SEND,Q:QU}=CFG,CT=S[S.length-1][0];window.setup=async w=>{words=w;")
a=s.index("const ld=async");b=s.index("let cur=[]",a)
s=s[:a]+"const ld=async s=>{const i=new Image();i.src=s;await i.decode();return i};for(const n of CFG.im)IM[n]=await ld(n+'.jpg');for(const n of CFG.fg)IM[n+'f']=await ld(n+'f.webp');face=await ld('roland.jpg');\n "+s[b:]
s=s.replace("t-S[13][0]>q&&t-S[13][0]<q+.06","t-t0>q&&t-t0<q+.06").replace("function fx(k,t,u,acc)","function fx(k,t,u,acc,t0)").replace("fx(k,t,u,acc);","fx(typeof k=='string'?k:'',t,u,acc,t0);")
s=s.replace("cl(t/51.8*N-j)","cl(t/CT*N-j)").replace("n=='593'","typeof k=='object'&&k.low").replace("n=='8a7'&&!clean","false")
s=s.replace("py=typeof k=='object'&&k.low?y+h:y+h*.55","py=y+h*.62").replace("k=='n38'?LIME:'#fff',28","k.big&&k.dark?LIME:'#fff',28")
a=s.index(" if(k=='size')");b=s.index(" if(n=='end')")
s=s[:a]+""" if(k.big){const q=back(sg(t,t0+.05,t0+.42)),cc=k.dark?'#0b1406':'#fff';let v=k.big;if(k.n){v=k.big.replace('#',Math.round(k.n*out(sg(t,t0,t0+.45))).toLocaleString('en-US'))}g.save();g.translate(W/2,840);g.scale(.5+.5*q,.5+.5*q);T(v,0,0,k.sz||560,cc,1,960,!k.dark);g.restore();T(k.a,W/2,1200,120,k.dark?cc:acc,1,940,!k.dark);if(k.b)T(k.b,W/2,1320,46,cc,0,920,!k.dark)}
 if(k.list){T(k.h,W/2,330,150,'#fff',1,940);k.list.forEach(([at,x],j)=>{const q=back(sg(t,at,at+.32));if(q<=0)return;const y=560+j*(k.list.length>3?205:240);g.save();g.translate(W/2,y);g.scale(.7+.3*q,.7+.3*q);g.fillStyle='rgba(255,255,255,.95)';g.beginPath();g.roundRect(-465,-88,930,176,44);g.fill();g.fillStyle=[PINK,'#FF9A3D','#12c46a','#5B4BFF'][j%4];g.beginPath();g.arc(-372,0,58,0,7);g.fill();T(String(j+1),-372,4,70,'#fff',1,90,0);g.font=F(58,1);const w=g.measureText(x).width,z=Math.min(1,700/w);g.textAlign='left';g.fillStyle='#160a2c';g.save();g.translate(-290,3);g.scale(z,z);g.fillText(x,0,0);g.restore();g.restore()});const q=back(sg(t,k.save,k.save+.35));if(q>0){g.save();g.translate(W/2,1410);const z=(.7+.3*q)*(1+.04*Math.sin(t*8));g.scale(z,z);g.fillStyle=LIME;g.beginPath();g.roundRect(-250,-62,500,124,62);g.fill();g.fillStyle='#0b1406';g.beginPath();g.moveTo(-190,-34);g.lineTo(-146,-34);g.lineTo(-146,36);g.lineTo(-168,16);g.lineTo(-190,36);g.fill();T('SAVE THIS',40,4,82,'#0b1406',1,380,0);g.restore()}}
"""+s[b:]
s=s.replace("p(52.15,","p(CFG.at[0],").replace("p(53.7,","p(CFG.at[1],").replace("'SEND THIS TO ONE FRIEND'","SEND[0]").replace("'WHO THINKS 500 = SAFE'","SEND[1]").replace("'Ten giants or the small ones: who do you trust?'","QU")
s=s.replace("acc=='#0b1406'?LIME:acc","acc").replace("k=='n38'?'#23350a'","k.dark?'#23350a'").replace("k!='n38'","!k.dark")
a=s.index(" const src=");b=s.index("if(src)",a);s=s[:a]+" const src=(SRC.find(([x,y])=>t>=x&&t<y)||[])[2];"+s[b:]
open('e/index.html','w').write(s)
c=r'''
const LIMEc='#C6FF3D',PK='#FF4FA3',C='#3DE7FF',Y='#FFD93D',O='#FF9A3D',V='#C9A2FF';
const PUR=['#7B2BFF','#FF2E9A','#1a0633'],LM=['#D2FF3D','#6BE80C','#A8F523'],RD=['#FF7A18','#FF1E4E','#5a0820'],BL=['#1FA2FF','#12E0C0','#0a2a6b'],OP=['#FF7A18','#FF2E6E','#5B1BD6'];
const K=location.hash.slice(1)||'3';
const ALL={
3:{PILL:'DISCIPLINE · STORY 3',END:44.6,at:[39.35,40.95],SEND:['SEND THIS TO THE PERSON',"YOU START 2027 WITH"],Q:'Big start or small daily steps: which one are you?',im:['3a','3b','3c','3d','3e','3f','3g','3h'],fg:['3a','3c','3g','3h'],
SRC:[[4.1,8.65,"Quitter's Day: Strava, 2018 and later (8 or 12 January in 2027)"],[14.5,28.95,'Lally et al., UCL, European Journal of Social Psychology, 2010 (96 people)']],
S:[[0,'3a',[.5,.8,1.55],[.5,.52,1.04],.03,['YOU WILL QUIT','IN JANUARY'],LIMEc,'#FF2E88','spark'],
[2.72,'3a',[.5,.9,2.0],[.5,.86,1.75],.02,["NOT BECAUSE","YOU'RE LAZY"],Y,'#FF2E88','spark'],
[4.1,'3b',[.5,.7,1.5],[.5,.5,1.05],0,['SO COMMON','IT HAS A NAME'],Y,'#0FA3A3','rays'],
[7.45,'card',PUR,0,0,["QUITTER'S",'DAY'],LIMEc,'#12c46a',''],
[8.65,'3c',[.62,.62,1.6],[.6,.66,1.3],.05,['YOU CLIMB','FOR A WEEK'],Y,'#FF2E88','confetti'],
[11.12,'3d',[.4,.5,1.5],[.45,.48,1.12],0,['YOU MISS','ONE STEP'],LIMEc,'#7B3FE4','spark'],
[12.45,'3a',[.5,.92,1.7],[.5,.96,2.3],0,['"IT\'S','OVER"'],PK,'#FF2E88',''],
[14.5,'3e',[.5,.7,1.4],[.5,.55,1.08],0,['SCIENTISTS','CHECKED'],O,'#0FA3A3','spark'],
[18.25,'3e',[.6,.45,1.5],[.62,.41,2.3],0,['ONE MISSED DAY?','ALMOST NOTHING'],Y,'#0FA3A3','spark'],
[21.05,'3f',[.5,.75,1.9],[.5,.55,1.08],0,['HOW LONG','FOR A HABIT?'],Y,'#12a150','spark'],
[23.38,'card',OP,0,0,['NOT','21 DAYS'],Y,'#7B2BFF',''],
[25.02,'card',LM,0,0,[],'#0b1406','#0b1406',{big:'#',n:66,dark:1,sz:640,a:'DAYS ON AVERAGE',b:'for some, more than 200'}],
[28.95,'3g',[.55,.55,1.5],[.55,.5,1.1],.04,["YOU DIDN'T FAIL",'YOU WERE EARLY'],Y,'#FF4FA3','rays'],
[31.22,'3h',[.36,.28,1.7],[.4,.36,1.4],.03,[],Y,'#E8323C',{low:1}],
[34.02,'3c',[.6,.72,1.35],[.62,.6,1.6],.05,['BACK ON THE','STAIRS TOMORROW'],LIMEc,'#FF2E88','confetti'],
[36.65,'card',BL,0,0,[],LIMEc,'#5B1BD6',{h:'OPEN ON 8 JANUARY',list:[[36.7,'ONE MISSED DAY IS NORMAL'],[37.2,'66 DAYS IS THE AVERAGE'],[37.7,'GO BACK TOMORROW']],save:37.0}],
[39.18,'end',PUR,0,0,[],LIMEc,'#12c46a','']]},
4:{PILL:'AI · STORY 4',END:44.8,at:[38.55,40.1],SEND:['SEND THIS TO ONE PERSON','WHO BELIEVES EVERYTHING AI SAYS'],Q:'AI: helpful friend or confident liar?',im:['4a','4b','4c','4d','4e','4f','4g','4h'].filter(x=>x!='4b'),fg:['4a','4f','4g'],
SRC:[[7.05,20.5,'Mata v. Avianca, US District Court, New York, June 2023 (Reuters, Bloomberg Law)']],
S:[[0,'4a',[.45,.45,1.02],[.42,.42,1.16],.05,['YOU ASKED HIM','TODAY'],LIMEc,'#1f6bff',{low:1}],
[2.03,'4a',[.42,.36,1.55],[.42,.35,1.95],0,['HE','SMILED'],Y,'#1f6bff',{low:1}],
[3.15,'4g',[.5,.42,1.6],[.5,.45,1.08],.04,['HE MAY HAVE','MADE IT UP'],Y,'#7B3FE4',{low:1}],
[5.3,'card',PUR,0,0,['HIS NAME','IS AI'],LIMEc,'#12c46a',''],
[7.05,'4c',[.5,.3,1.5],[.5,.5,1.05],0,['2 LAWYERS','ASKED CHATGPT'],Y,'#12a150',{low:1}],
[12.03,'4c',[.5,.6,1.5],[.5,.6,2.0],0,['6 CASES','JUDGES + QUOTES'],LIMEc,'#12a150','spark'],
[15.45,'4d',[.5,.7,1.4],[.5,.5,1.08],0,['NONE OF THEM','EXISTED'],PK,'#7B3FE4','fog'],
[16.9,'4e',[.5,.42,1.7],[.5,.5,1.05],0,['THEY TOOK THEM','TO A REAL JUDGE'],Y,'#E8323C',{low:0}],
[18.75,'card',RD,0,0,[],Y,'#5a0820',{big:'$#',n:5000,sz:420,a:'FINE',b:'for two lawyers and their firm'}],
[20.5,'4f',[.35,.5,1.9],[.35,.55,1.6],.03,['WHY DOES','HE DO IT?'],Y,'#1f6bff',''],
[21.8,'4f',[.45,.62,1.45],[.5,.6,1.2],.04,['HE GUESSES','THE NEXT WORD'],Y,'#1f6bff','spark'],
[25.3,'4a',[.42,.38,1.25],[.42,.36,1.6],.03,['WRONG SOUNDS','JUST AS SURE'],LIMEc,'#1f6bff',{low:1}],
[28.5,'4h',[.6,.6,1.3],[.62,.55,1.12],0,['SO ASK HIM','3 THINGS'],'#fff','#FF5E3D',''],
[30.18,'card',BL,0,0,[],LIMEc,'#5B1BD6',{h:'ASK AI THIS',list:[[30.24,'WHERE DID YOU GET THIS?'],[31.5,'GIVE ME THE LINK'],[32.86,'WHAT ARE YOU NOT SURE ABOUT?'],[34.7,'NOW OPEN THE LINK YOURSELF']],save:36.5}],
[38.42,'end',PUR,0,0,[],LIMEc,'#12c46a','']]},
5:{PILL:'CRYPTO · STORY 5',END:44.2,at:[38.9,40.3],SEND:['SEND THIS TO ONE FRIEND','WHO HOLDS STABLECOINS'],Q:'Cash or stablecoins: which would you trust in a storm?',im:['5a','5b','5c','5d','5e','5f','5g','5h'],fg:['5b','5c','5g'],
SRC:[[9.8,30.05,'USDC, 10 to 13 March 2023. Sources: Federal Reserve note (Dec 2025), Decrypt, TechCrunch']],
S:[[0,'5a',[.5,.26,1.95],[.5,.27,1.84],0,['YOUR MONEY IS','IN A STORM'],Y,'#7B3FE4','storm'],
[1.95,'5a',[.4,.2,2.6],[.45,.24,2.1],0,['EVERY COIN','IS FALLING'],PK,'#7B3FE4','storm'],
[3.6,'5b',[.5,.52,1.6],[.5,.5,1.2],.03,['ONE ISN\'T','MOVING'],C,'#0FA3A3','spark'],
[4.85,'5b',[.5,.5,1.18],[.5,.5,1.04],.05,['A STABLECOIN','1 COIN = $1'],LIMEc,'#0FA3A3','spark'],
[8.52,'5h',[.6,.45,1.4],[.62,.42,1.7],0,['SO IS IT','SAFE?'],Y,'#7B3FE4','fog'],
[9.8,'5c',[.5,.5,1.05],[.52,.42,1.5],.04,['MARCH 2023','ONE CRACKED'],Y,'#E8323C','spark'],
[12.68,'card',RD,0,0,[],Y,'#5a0820',{big:'#¢',n:87,sz:620,a:'IN ONE WEEKEND',b:'it was meant to be 100¢'}],
[15.38,'5d',[.5,.82,1.7],[.5,.8,1.45],0,["IT'S A CLOAKROOM",'TICKET'],Y,'#C81E3A','spark'],
[18.42,'5e',[.4,.5,1.45],[.5,.46,1.1],0,['ONLY AS GOOD','AS THE COAT'],Y,'#0FA3A3',''],
[21.1,'5f',[.5,.72,1.7],[.5,.55,1.06],0,['PART WAS LOCKED','IN A FAILED BANK'],Y,'#1f6bff','spark'],
[25.36,'card',OP,0,0,[],Y,'#7B2BFF',{big:'$3.3B',sz:470,a:'STUCK INSIDE',b:'about 8% of the money behind it'}],
[27.6,'5g',[.5,.6,1.4],[.5,.56,1.12],.04,['MONEY BACK','DOLLAR BACK'],'#fff','#1f6bff','rays'],
[30.08,'5h',[.7,.4,1.7],[.55,.5,1.12],0,['BEFORE YOU HOLD','ASK 3 THINGS'],LIMEc,'#7B3FE4','spark'],
[32.65,'card',BL,0,0,[],LIMEc,'#5B1BD6',{h:'STABLECOIN CHECK',list:[[32.7,"WHAT'S BEHIND IT?"],[33.7,'WHO CHECKS IT?'],[34.62,'CAN I SWAP IT BACK TODAY?']],save:36.15}],
[38.76,'end',PUR,0,0,[],LIMEc,'#12c46a','']]}};
const CFG=ALL[K];
'''
open('e/cfg.js','w').write(c)
