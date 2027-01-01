// 1.5-2 s openings (1 Jan 2027): strangest picture first. cutH.js draws them, hook.py joins them to the finished video.
const LIME='#C6FF3D';const X=module.exports={};
const A={skin:'#8d5636',hair:'#241a18'},Bk={skin:'#5f3a26',hair:'#17100e'},E={skin:'#e8b58c',hair:'#2a1c16'},Wh={skin:'#f0c39c',hair:'#8a4b20'};
const B={cols:1,solo:1,send:'X'};
X['the-friend-who-always-agrees']={...B,d:1.5,from:20.93,hook:['SHE WAS "RIGHT"','IT COST A FRIEND'],shell:'theatre',shellc:'#5a63c9',sky:'dusk',cast:{her:{...Wh,shirt:'#c25a9e',style:3}},
rooms:[{items:[['mirror',640,{h:740,w:430}],['p',640,'her','cheer',{s:1,y:835}],['p',230,'her','sad',{s:1.05}]],wall:'#fff0b8',fx:[['confetti',0,null]]}],shots:[[0,0,1.18,480,320]]};
X['the-card-that-smiled']={...B,d:2.0,from:18.93,hook:['$3,000','TAKES 15 YEARS?'],shell:'card',shellc:'#5a63c9',sky:'red',cast:{him:{...A,shirt:'#ffb52e'}},
rooms:[{items:[['coins',90,{n:14}],['treadmill',500,{s:1.45,v:620}],['p',450,'him','run',{y:782,s:1.1}],['coins',930,{n:20}]],wall:'#ffd3d3',fx:[['notes',0,null]]}],shots:[[0,0,.86,500,270]]};
X['five-thousand-failures']={...B,d:2.45,from:30.58,hook:['5,126 TIMES','WRONG'],shell:'shop',sign:'WORKSHOP',shellc:'#8a5230',sky:'day',cast:{j:{...Wh,shirt:'#5a8bff',hair:'#8d8f99'}},
rooms:[{items:[...Array.from({length:21},(_,i)=>['machine',70+(i%7)*143,{y:860-Math.floor(i/7)*270,s:.98,i,x:1}]),['p',500,'j','scared',{s:1.25}]],wall:'#d9d2f7'}],shots:[[0,0,1.05,500,330]],shake:[.02]};
X['the-photo-that-lied']={...B,d:2.0,from:11.82,hook:['NOBODY HERE','WAS EVER BORN'],shell:'box',shellc:'#ffb52e',sky:'day',cast:{kid:{...A,shirt:'#ffd23f',s:.75}},
rooms:[{items:[['house',560,{s:.85}],['p',500,'kid','cry'],['filmcam',170,{s:1.1}],['robot',835,{d:'work',s:1.15}]],out:'storm',floor:'#4f7fa8',fx:[['rain',0,null]]}],shots:[[0,0,1.12,500,340]]};
X['the-student-in-the-glass']={...B,d:1.95,from:9.45,hook:["HE CAN'T REMEMBER",'WRITING IT'],shell:'head',shellc:'#8d5636',sky:'teal',cast:{boy:{...A,shirt:'#5a8bff'}},
rooms:[{items:[['brain',500,{y:800,s:2.5,off:.15}],['paper',880,{y:840,s:.95,t:'A+',z2:110,f:'#2fae5a'}]],wall:'#b9bfe0',dark:[.35,null]}],shots:[[0,0,.72,520,130]]};
X['the-man-who-sold-at-the-bottom']={...B,d:1.55,from:12.5,hook:['HE SOLD.','THEN IT WENT UP'],shell:'tower',shellc:'#6d7fae',sky:'storm',ground:'#3b4b46',cast:{man:{...E,shirt:'#38b6a5'}},
rooms:[{items:[['cabin',500,{y:470,s:1.25,t:'SAVINGS',to:[500,880,0.02,1.4]}],['p',500,'man','scared',{y:470,s:1.0,to:[500,870,0.02,1.4],mv:'scared'}]],wall:'#8f9bbf',nolamp:1,fx:[['notes',0,null]]}],shots:[[0,0,1.1,500,310]],shake:[.02,.9]};
